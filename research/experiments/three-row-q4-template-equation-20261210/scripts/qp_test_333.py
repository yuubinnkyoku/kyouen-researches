#!/usr/bin/env python3
# qp_test_333.py: quasi-polynomial structure tests for the (3,3,3) family.
# Uses exact rational arithmetic (fractions.Fraction).
# Data sources:
#  - comp3(3,3,3)(m) counter values m=4..13 (published counter333_calculus runs)
#  - B3(s) per-span table s=2..13 (counter333_perspan m=12/13 + counter333_stream
#    m=13/14 runs, mIndepViol=0; B3(13) also = delta identity from comps)
#  - comp3(14..16) = 1295592/2042454/3123552 (counter333_stream m=14/15/16,
#    famTot = PUB all)
#  - B3(14) = 241086, B3(15) = 334236 (counter333_stream m=15/16 SPANB;
#    staircase cross-check in clsall_closed.js STAIR15/16)
#  - walk comp3(3,3,3)(m) m=33..37 (published q4_delta3_fast64 logs)
#  - walk-pinned B3(34..36) via Lemma DELTA
import sys
from fractions import Fraction

CTR = {4: 96, 5: 744, 6: 3216, 7: 10302, 8: 27504, 9: 63468, 10: 132864,
       11: 255306, 12: 461916, 13: 789816, 14: 1295592, 15: 2042454,
       16: 3123552, 17: 4638000}
WALK = {33: 317380956, 34: 382554864, 35: 458443014, 36: 546568476, 37: 648288360}
B3 = {2: 6, 3: 84, 4: 558, 5: 1824, 6: 4614, 7: 10116, 8: 18762, 9: 33432,
      10: 53046, 11: 84168, 12: 121290, 13: 177876, 14: 241086, 15: 334236,
      16: 433350}
# Lemma DELTA walk-pinned
D = [WALK[m + 1] - WALK[m] for m in (33, 34, 35, 36)]
B3[34] = D[1] - D[0]; B3[35] = D[2] - D[1]; B3[36] = D[3] - D[2]
# optional extra points from stream runs passed on argv: "B3:s=v" / "CTR:m=v"
for a in sys.argv[1:]:
    kind, rest = a.split(':', 1)
    k, v = rest.split('=')
    (B3 if kind == 'B3' else CTR)[int(k)] = int(v)

def lagrange_eval(pts, x):
    # pts: list of (x, Fraction(y)); returns Fraction p(x) for deg len-1 poly
    n = len(pts); acc = Fraction(0)
    for i in range(n):
        xi, yi = pts[i]
        term = Fraction(yi)
        for j in range(n):
            if j == i: continue
            xj = pts[j][0]
            term *= Fraction(x - xj, xi - xj)
        acc += term
    return acc

def test(name, pts, deg, targets):
    """fit degree-deg poly on first deg+1 pts, check remaining pts as residuals,
    then predict targets (out-of-sample)."""
    fit = pts[:deg + 1]
    rest = pts[deg + 1:]
    print(f'== {name}: fit deg {deg} on {len(fit)} pts')
    ok = True
    for (x, y) in rest:
        p = lagrange_eval([(a, Fraction(b)) for a, b in fit], x)
        tag = 'OK' if p == y else 'MISS'
        if p != y: ok = False
        print(f'   residual at x={x}: pred={p} actual={y} {tag}')
    for x in targets:
        p = lagrange_eval([(a, Fraction(b)) for a, b in fit], x)
        print(f'   predict x={x}: {p} (float {float(p):.3f})')
    return ok

print('B3 table:', {s: B3[s] for s in sorted(B3)})
print('B3 walk-pinned: 34=%d 35=%d 36=%d' % (B3[34], B3[35], B3[36]))

# --- B3(s): period-2 QP tests ---
evenB = sorted([(s, B3[s]) for s in B3 if s % 2 == 0])
oddB = sorted([(s, B3[s]) for s in B3 if s % 2 == 1])
print('\n--- B3(s) period-2 QP ---')
test('B3 even subseq deg4', evenB, 4, [34, 36])
test('B3 even subseq deg5', evenB, 5, [34, 36])
test('B3 odd subseq deg4', oddB, 4, [35])

# --- comp3(m): period-2 QP tests ---
evenC = sorted([(m, CTR[m]) for m in CTR if m % 2 == 0])
oddC = sorted([(m, CTR[m]) for m in CTR if m % 2 == 1])
print('\n--- comp3(m) period-2 QP ---')
test('comp3 even deg4 (m=4..12 -> 14,34,36)', evenC, 4, [34, 36])
test('comp3 odd deg4 (m=5..13 -> 35)', oddC, 4, [35])
if 14 in CTR:
    test('comp3 even deg5 (m=4..14 -> 34,36)', evenC, 5, [34, 36])

# --- comp3(m): pure polynomial (period 1) ---
allC = sorted(CTR.items())
print('\n--- comp3(m) pure poly ---')
for d in (4, 5, 6):
    if len(allC) >= d + 2:
        test(f'comp3 deg{d}', allC, d, sorted(WALK))
