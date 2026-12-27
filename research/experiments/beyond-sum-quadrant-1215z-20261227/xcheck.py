# Independent Python cross-check for the BEYOND-SUM QUADRANT theorem (1215z fast lane).
# Separate code path: raw recursion, no empty-family shortcut, direct mex on a list,
# memo keyed by (R, tuple(X), z). No imports from the JS engine.
import sys
sys.setrecursionlimit(100000)

memo = {}
def Hpy(R, X, z):
    """Raw engine: A x>=2->x-1; B x==1->remove,z+1; C z>=1->z-1 xor 1. mex."""
    if R == 0:
        return 0
    key = (R, X, z)
    v = memo.get(key)
    if v is not None:
        return v
    vals = []
    seen = set()
    for x in X:
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:X.index(x)] + (x - 1,) + X[X.index(x) + 1:], reverse=True))
            vals.append(Hpy(R - 1, Y, z))
        else:
            Y = tuple(sorted(X[:X.index(x)] + X[X.index(x) + 1:], reverse=True))
            vals.append(Hpy(R - 1, Y, z + 1))
    if z >= 1:
        vals.append(1 ^ Hpy(R - 1, X, z - 1))
    g = 0
    vs = set(vals)
    while g in vs:
        g += 1
    memo[key] = g
    return g

def fams(s):
    out = []
    def rec(rem, maxv, cur):
        if rem == 0:
            out.append(tuple(sorted(cur, reverse=True)))
            return
        for v in range(min(rem, maxv), 0, -1):
            rec(rem - v, v, cur + [v])
    rec(s, s, [])
    return out

def claim(pi, Y, rho):
    """Independent re-implementation of the claim classification.
    Returns ('val', v) | ('weak',) | ('hole',)."""
    sg = sum(Y)
    if len(Y) == 0:
        return ('val', 0)  # empty-fiber lemma
    if pi <= min(rho, sg):
        return ('val', 2 * (pi % 2))
    if pi == rho + 1 and pi <= sg:
        return ('val', 1)
    if pi >= sg + 1 and rho >= sg + 1:
        return ('val', 1 if sg % 2 == 1 else 0)
    if pi == sg + 1 and rho == sg:
        return ('val', 1 if sg % 2 == 1 else 2)
    if pi >= sg + 2 and rho == sg:
        return ('weak',)
    return ('hole',)

def mexl(vals):
    vs = set(vals)
    g = 0
    while g in vs:
        g += 1
    return g

fails = []
def check(cond, msg):
    if not cond:
        fails.append(msg)

# X1: empty-fiber lemma direct
for R in range(0, 7):
    for z in range(0, 7):
        check(Hpy(R, (), z) == 0, 'X1 empty R=%d z=%d' % (R, z))

# X2: FAR-FIELD direct: s=1..9, k=1..4, c=1..4
pts = 0
for s in range(1, 10):
    for X in fams(s):
        for k in range(1, 5):
            for c in range(1, 5):
                pts += 1
                v = Hpy(s + k, X, s + c)
                exp = 1 if s % 2 == 1 else 0
                check(v == exp, 'X2 FF s=%d X=%s k=%d c=%d v=%d' % (s, X, k, c, v))
print('X2 FAR-FIELD: %d pts, fails so far %d' % (pts, len(fails)))

# X3: region (d): s=1..11 all families
pts = 0
for s in range(1, 12):
    for X in fams(s):
        pts += 1
        v = Hpy(s + 1, X, s)
        exp = 1 if s % 2 == 1 else 2
        check(v == exp, 'X3 d s=%d X=%s v=%d' % (s, X, v))
print('X3 region-d: %d pts, fails so far %d' % (pts, len(fails)))

# X4: weak column: s=1..9, k=2..5
pts = 0
for s in range(1, 10):
    for X in fams(s):
        for k in range(2, 6):
            pts += 1
            v = Hpy(s + k, X, s)
            if s % 2 == 1:
                check(v != 0, 'X4 odd-zero s=%d X=%s k=%d' % (s, X, k))
            else:
                check(v != 1, 'X4 even-one s=%d X=%s k=%d' % (s, X, k))
print('X4 weak-col: %d pts, fails so far %d' % (pts, len(fails)))

# X5: W region (b) incl single tokens: s=1..9, rho=0..s-1
pts = 0
for s in range(1, 10):
    for X in fams(s):
        for rho in range(0, s):
            pts += 1
            v = Hpy(rho + 1, X, rho)
            check(v == 1, 'X5 W s=%d X=%s rho=%d v=%d' % (s, X, rho, v))
print('X5 W: %d pts, fails so far %d' % (pts, len(fails)))

# X6: MASTER anchor: s=1..9
pts = 0
for s in range(1, 10):
    for X in fams(s):
        for rho in range(0, s + 3):
            for pi in range(0, min(rho, s) + 1):
                pts += 1
                v = Hpy(pi, X, rho)
                check(v == 2 * (pi % 2), 'X6 MASTER s=%d X=%s pi=%d rho=%d v=%d' % (s, X, pi, rho, v))
print('X6 MASTER: %d pts, fails so far %d' % (pts, len(fails)))

# X7: independent STEP-REWRITE (claim-only reconstruction) for regions (c)(d):
# s=1..8, k=1..4, c=1..4 (region c) and region d. Full mex from claims; holes fail.
steps = 0
for s in range(1, 9):
    for X in fams(s):
        # region (c)
        for k in range(1, 5):
            for c in range(1, 5):
                pi, rho = s + k, s + c
                if k >= 2 and c == 1:
                    # weak-C case: verify child vals + weak col inequality + law
                    colv = Hpy(pi - 1, X, s)
                    if s % 2 == 1:
                        check(colv != 0, 'X7 colweak odd s=%d X=%s k=%d' % (s, X, k))
                    else:
                        check(colv != 1, 'X7 colweak even s=%d X=%s k=%d' % (s, X, k))
                    check(Hpy(pi, X, rho) == (1 if s % 2 == 1 else 0), 'X7 law s=%d X=%s k=%d c=1' % (s, X, k))
                    steps += 1
                    continue
                vals = []
                seen = set()
                for i in range(len(X)):
                    x = X[i]
                    if x in seen:
                        continue
                    seen.add(x)
                    if x >= 2:
                        Y = tuple(sorted(X[:i] + (x - 1,) + X[i + 1:], reverse=True))
                        rr = rho
                    else:
                        Y = tuple(sorted(X[:i] + X[i + 1:], reverse=True))
                        rr = rho + 1
                    cl = claim(pi - 1, Y, rr)
                    check(cl[0] == 'val', 'X7 hole A/B s=%d X=%s k=%d c=%d' % (s, X, k, c))
                    vals.append(cl[1])
                cl = claim(pi - 1, X, rho - 1)
                check(cl[0] == 'val', 'X7 hole C s=%d X=%s k=%d c=%d' % (s, X, k, c))
                vals.append(1 ^ cl[1])
                rebuilt = mexl(vals)
                enginev = Hpy(pi, X, rho)
                check(rebuilt == enginev, 'X7 mex s=%d X=%s k=%d c=%d rebuilt=%d engine=%d' % (s, X, k, c, rebuilt, enginev))
                steps += 1
        # region (d)
        pi, rho = s + 1, s
        vals = []
        seen = set()
        for i in range(len(X)):
            x = X[i]
            if x in seen:
                continue
            seen.add(x)
            if x >= 2:
                Y = tuple(sorted(X[:i] + (x - 1,) + X[i + 1:], reverse=True))
                rr = rho
            else:
                Y = tuple(sorted(X[:i] + X[i + 1:], reverse=True))
                rr = rho + 1
            cl = claim(pi - 1, Y, rr)
            check(cl[0] == 'val', 'X7d hole A/B s=%d X=%s' % (s, X))
            vals.append(cl[1])
        cl = claim(pi - 1, X, rho - 1)
        check(cl[0] == 'val', 'X7d hole C s=%d X=%s' % (s, X))
        vals.append(1 ^ cl[1])
        rebuilt = mexl(vals)
        enginev = Hpy(pi, X, rho)
        check(rebuilt == enginev, 'X7d mex s=%d X=%s rebuilt=%d engine=%d' % (s, X, rebuilt, enginev))
        steps += 1
print('X7 step-rewrite: %d steps, fails so far %d' % (steps, len(fails)))

# X8: ROWS-ABOVE-SUM COLLAPSE corollary (independent): s=1..8, rho=s+1..s+3, pi=0..s+4
pts = 0
for s in range(1, 9):
    for X in fams(s):
        for rho in range(s + 1, s + 4):
            for pi in range(0, s + 5):
                pts += 1
                v = Hpy(pi, X, rho)
                exp = 2 * (pi % 2) if pi <= s else (1 if s % 2 == 1 else 0)
                check(v == exp, 'X8 s=%d X=%s rho=%d pi=%d v=%d exp=%d' % (s, X, rho, pi, v, exp))
print('X8 rows-above-sum: %d pts, fails so far %d' % (pts, len(fails)))

if fails:
    print('XCHECK FAIL (%d)' % len(fails))
    for f in fails[:20]:
        print('  ' + f)
    sys.exit(1)
print('XCHECK ALL PASS')
