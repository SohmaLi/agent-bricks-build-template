#!/usr/bin/env python3
"""
build_log.py — Nhật ký thực thi dùng chung cho mọi phiên/thread (todo/state/build_log.jsonl).

Mỗi dòng = một sự kiện JSON: thời gian, phiên/thread, template, hành động, kết quả, ID, đường backup.
Bị làm rỗng ở bước Cleanup (CLEANUP.md) để không đè dữ liệu job sau. Không ghi bí mật vào đây.

Usage (chạy từ thư mục nào cũng được):
  python3 todo/scripts/build_log.py add --who "thread-X" --job case-study --key csb-1-khung \
      --action gate --gate G1 --result PASS [--template-id 492700] [--backup scratch/backup/x.json] [--note "..."]
  python3 todo/scripts/build_log.py show [--job case-study] [--last 20]
  python3 todo/scripts/build_log.py status            # mỗi template: sự kiện gần nhất + trạng thái trong mapping
Actions gợi ý: claim | backup | upload | gate | trash | note.  Result: PASS | FAIL | OK | INFO.
"""
import argparse, json, sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

STATE = Path(__file__).resolve().parents[1] / 'state'
LOG = STATE / 'build_log.jsonl'
MAPPING = STATE / 'template_mapping.json'


def read_events():
    if not LOG.exists():
        return []
    out = []
    for ln in LOG.read_text(encoding='utf-8').splitlines():
        if ln.strip():
            try:
                out.append(json.loads(ln))
            except json.JSONDecodeError:
                pass
    return out


def cmd_add(a):
    STATE.mkdir(exist_ok=True)
    ev = {'ts': datetime.now(timezone(timedelta(hours=7))).isoformat(timespec='seconds'),
          'who': a.who, 'job': a.job, 'key': a.key, 'action': a.action}
    for k in ('gate', 'result', 'template_id', 'backup', 'note'):
        v = getattr(a, k)
        if v is not None:
            ev[k] = v
    with LOG.open('a', encoding='utf-8') as f:
        f.write(json.dumps(ev, ensure_ascii=False) + '\n')
    print('✅ đã ghi:', json.dumps(ev, ensure_ascii=False))


def cmd_show(a):
    evs = [e for e in read_events() if not a.job or e.get('job') == a.job]
    for e in evs[-a.last:]:
        print(f"{e['ts']}  {e.get('who','?'):<18} {e.get('key','-'):<22} {e.get('action',''):<8} "
              f"{e.get('gate','') or ''} {e.get('result','') or ''} {('#'+str(e['template_id'])) if 'template_id' in e else ''} {e.get('note','')}")
    if not evs:
        print('(chưa có sự kiện)')


def cmd_status(a):
    mapping = json.loads(MAPPING.read_text(encoding='utf-8')) if MAPPING.exists() else {}
    last = {}
    for e in read_events():
        last[e.get('key')] = e
    keys = sorted(set(k for k in mapping if not k.startswith('_')) | set(k for k in last if k))
    print(f"{'key':<24}{'status':<10}{'id':<9}{'last event':<26}{'who'}")
    for k in keys:
        m = mapping.get(k, {}) if isinstance(mapping.get(k), dict) else {}
        e = last.get(k, {})
        ev = f"{e.get('action','')} {e.get('gate','') or ''} {e.get('result','') or ''}".strip()
        print(f"{k:<24}{m.get('status','?'):<10}{str(m.get('template_id', e.get('template_id','-'))):<9}{ev:<26}{e.get('who','')}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('add')
    p.add_argument('--who', required=True); p.add_argument('--job', required=True); p.add_argument('--key', required=True)
    p.add_argument('--action', required=True)
    for k in ('gate', 'result', 'template_id', 'backup', 'note'):
        p.add_argument('--' + k.replace('_', '-'), dest=k)
    p.set_defaults(fn=cmd_add)
    p = sub.add_parser('show'); p.add_argument('--job'); p.add_argument('--last', type=int, default=20); p.set_defaults(fn=cmd_show)
    p = sub.add_parser('status'); p.set_defaults(fn=cmd_status)
    a = ap.parse_args(); a.fn(a)


if __name__ == '__main__':
    main()
