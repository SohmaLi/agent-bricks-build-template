"""Ký queryEditor cho stag (bricks_generate_code_signature) — chỉ qua template của phiên (494684).
Đọc danh sách code từ build_body.QCODES, ghi sig-stag.json theo md5(code). Chạy từ todo/."""
import sys, json, hashlib
sys.path.insert(0, 'scripts'); sys.path.insert(0, '../scratch/sp2026')
import bx
from playwright.sync_api import sync_playwright
import os, sp26site; F = sp26site.SIGF
SIG = json.load(open(F)) if os.path.exists(F) else {}
codes = json.load(open('../scratch/sp2026/qcodes.json'))
todo = [c for c in codes if hashlib.md5(c.encode()).hexdigest() not in SIG]
if todo:
    with sync_playwright() as p:
        br = p.chromium.launch(); TID = bx.MAP['body']['template_id']; pg = bx.builder_page(br, TID)
        for c in todo:
            el = {'id': 'sigtmp', 'name': 'block', 'parent': 0, 'children': [],
                  'settings': {'hasLoop': True, 'query': {'objectType': 'user', 'useQueryEditor': True, 'queryEditor': c}}}
            q = bx.sign_element(pg, TID, el)['settings']['query']
            SIG[hashlib.md5(c.encode()).hexdigest()] = {k: q[k] for k in ('signature', 'user_id', 'time')}
        pg.context.close(); br.close()
    json.dump(SIG, open(F, 'w'), indent=1)
print('signed', len(todo), 'total', len(SIG))
