"""So JSON build lại với snapshot live cũ (bỏ qua id element, id template, chữ ký)."""
import json, re, sys
OLD = json.load(open('../scratch/sp2026/post2/template_mapping_old_deleted.json'))
NEW = json.load(open('plans/template_mapping.json'))
TID = {str(OLD[k]['template_id']): str(NEW[k]['template_id']) for k in NEW if isinstance(NEW[k], dict) and 'template_id' in NEW[k]}
IGN = {'signature', 'time', 'user_id'}
def canon(els):
    order = {e['id']: f'E{i}' for i, e in enumerate(els)}
    out = []
    for e in els:
        s = json.dumps({k: v for k, v in e.items() if k not in ('id',)}, ensure_ascii=False, sort_keys=True)
        for o, n in TID.items(): s = s.replace(o, n)
        s = re.sub(r'\b[a-z0-9]{6}\b', lambda m: order.get(m.group(0), m.group(0)), s)
        d = json.loads(s)
        def strip(x):
            if isinstance(x, dict): return {k: strip(v) for k, v in x.items() if k not in IGN}
            if isinstance(x, list): return [strip(v) for v in x]
            return x
        out.append(strip(d))
    return out
def cmp(name, live, built):
    a, b = canon(live), canon(built)
    print(f'== {name}: live {len(a)} / build {len(b)}')
    n = 0
    for i, (x, y) in enumerate(zip(a, b)):
        if x != y:
            for k in sorted(set(x) | set(y)):
                if x.get(k) != y.get(k):
                    if k == 'settings':
                        for sk in sorted(set(x[k] or {}) | set(y[k] or {})):
                            if (x[k] or {}).get(sk) != (y[k] or {}).get(sk):
                                print(f'  E{i} {x.get("name")} settings.{sk}: live={str((x[k] or {}).get(sk))[:150]!r} | build={str((y[k] or {}).get(sk))[:150]!r}'); n += 1
                    else:
                        print(f'  E{i} {k}: live={str(x.get(k))[:120]!r} | build={str(y.get(k))[:120]!r}'); n += 1
    print('  diffs:', n)
if __name__ == '__main__':
    name, livef, builtf = sys.argv[1:4]
    live = json.load(open(livef)); live = live['elements'] if isinstance(live, dict) else live
    cmp(name, live, json.load(open(builtf)))
