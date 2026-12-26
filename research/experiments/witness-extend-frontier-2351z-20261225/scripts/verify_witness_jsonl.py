import json, sys
sys.path.insert(0, '/home/user/work/kyouen-witness/scripts')
from verify_rowcase import safe_maximal
fn = sys.argv[1]
allpass = True; n = 0
for line in open(fn):
    line = line.strip()
    if not line: continue
    d = json.loads(line)
    if 'witness' in d: d = d['witness']
    if 'stones' not in d: continue
    w, m, q, stones = d['w'], d['m'], d['q'], [tuple(s) for s in d['stones']]
    cap = w * (q - 1) - 1
    ok, reason, info = safe_maximal(w, m, q, stones)
    size_ok = len(stones) <= cap
    tag = f"w={w} m={m} q={q} size={len(stones)}"
    print(f"{'PASS' if ok and size_ok else 'FAIL'} {tag} cap={cap} {reason} {info}")
    if not (ok and size_ok): allpass = False
    n += 1
print(f"{n} entries, " + ("ALL-PASS" if allpass else "FAIL"))
