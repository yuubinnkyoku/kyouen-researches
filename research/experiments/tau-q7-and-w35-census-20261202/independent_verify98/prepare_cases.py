"""Check cap lemma / W29 data, and prepare search cases (fixed spread + extras)."""
import json, os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
BOARD = os.path.abspath(os.path.join(HERE, '..', '..', 'w35-close-k1-tau-20261201', 'independent_tau', 'board.txt'))
with open(os.path.join(HERE, 'structural.json')) as f:
    S = json.load(f)

def parse_board(path):
    with open(path) as f:
        rows = [list(map(int, l.split())) for l in f if l.strip()]
    n, m = rows[0]
    return n, m, [tuple(sorted(r)) for r in rows[1:]]
N, M, BL = parse_board(BOARD)

W29 = [1,7,14,19,20,24,35,39,44,47,49,57,62,67,69,72,73,85,90,95,99,103,108,112,113,123,125,131,141]
assert len(W29) == 29 and len(set(W29)) == 29
W = set(W29)

# blocking check
for li, L in enumerate(BL):
    assert W & set(L), ('not blocking', li, L)
hist = Counter(len(W & set(L)) for L in BL)
print('W29 blocking: yes; size', len(W), '; line intersection histogram', dict(sorted(hist.items())))
assert sum(hist.values()) == 156

# cap lemma on every spread: sum (|C cap L|-1) = |C|-26, each >=0, each <= |C|-26
maxdev = 0
for sp in S['spreads']:
    tot = 0
    for li in sp:
        c = len(W & set(BL[li]))
        assert c >= 1
        tot += c - 1
        maxdev = max(maxdev, c)
    assert tot == len(W) - 26 == 3, (sp, tot)
print('cap lemma: over all', len(S['spreads']), 'spreads sum(|W29 cap L|-1)=3=|W29|-26; max line intersection', maxdev, '<=4')

# fixed spread
SP = S['first_spread']
SP_LINES = [BL[li] for li in SP]
# partition and classes
cls_of = {}
for ci, L in enumerate(SP_LINES):
    for p in L:
        assert p not in cls_of
        cls_of[p] = ci
assert len(cls_of) == 156
# W29 decomposition relative to fixed spread
cnt = Counter(cls_of[p] for p in W29)
print('W29 per-class counts histogram:', dict(sorted(Counter(cnt.values()).items())))
extras = []
for ci in range(26):
    pts = sorted(p for p in SP_LINES[ci] if p in W)
    need = len(pts) - 1
    assert need in (0, 1, 2), (ci, pts)
    if need:
        extras.extend(pts[:need])
print('W29 extra classes/points:', [(ci, sorted(p for p in SP_LINES[ci] if p in W)) for ci in range(26) if len([p for p in SP_LINES[ci] if p in W]) > 1])
print('chosen extras E29:', sorted(extras))
assert len(set(extras)) == 3
E29 = sorted(extras)

# every non-spread line is covered by exactly its 6 classes
nonspread = [li for li in range(M) if li not in set(SP)]
assert len(nonspread) == 130
for li in nonspread:
    cs = [cls_of[p] for p in BL[li]]
    assert len(set(cs)) == 6, (li, cs)

names = []
lines_out = []
lines_out.append(' '.join(map(str, SP)))
for rep in ([0,1],[0,6],[0,7],[0,9],[0,31],[0,36],[0,51]):
    names.append('rep_%d_%d' % tuple(rep))
    lines_out.append('%s 2 %d %d' % (names[-1], rep[0], rep[1]))
names.append('w29_3')
lines_out.append('w29_3 3 ' + ' '.join(map(str, E29)))
names.append('zero_0')
lines_out.append('zero_0 0')
with open(os.path.join(HERE, 'cases.txt'), 'w') as f:
    f.write('\n'.join(lines_out) + '\n')
print('wrote cases.txt with', len(names), 'cases')

data = {'W29': W29, 'line_histogram': dict(hist), 'extras_w29': E29,
        'extra_classes': [e for e in extras], 'spread_line_ids': SP,
        'spread_lines': [list(L) for L in SP_LINES]}
with open(os.path.join(HERE, 'w29_checks.json'), 'w') as f:
    json.dump(data, f)
print('wrote w29_checks.json')
