"""closure48.py - symbolic mex-closure checker for law48 (k<=8).

Identical machinery to closure.py, but the child forms come from law48
(covers k<=8), so the induction step for k in {7,8} comps is verified with
children in {k-1..k} <= 8 (k-1 <= 7 in scope; k<=6 children already proven).
"""
from law48 import law48
from law4 import form_vals

def law_value(X, y):
    f = law48(X)
    sig = sum(X) % 2
    return form_vals(f, sig, y)[y] if y >= 0 else None

def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g

def children(X):
    out = []
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x-1,) + X[i+1:], reverse=True))
            out.append((Y, 0))
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            out.append((Y, 1))
    return out

def closure_check(X, extra=6):
    f = law48(X)
    sig = sum(X) % 2
    ymax = 12
    if f[0] == "P":
        ymax = max(ymax, f[1] + 3)
    for Y, sh in children(X):
        g = law48(Y)
        if g[0] == "P":
            ymax = max(ymax, g[1] - sh + 4)
    ymax = max(ymax, extra)
    V = form_vals(f, sig, ymax)
    Bv = sum(X) + len(X) - 1
    base_y = 4 - Bv
    bad = []
    for y in range(0, ymax+1):
        if y == base_y:
            if V[y] != 0:
                bad.append((y, "BASE", 0, V[y], []))
            continue
        opts = set()
        for Y, sh in children(X):
            opts.add(law_value(Y, y + sh))
        if y >= 1:
            opts.add(1 ^ V[y-1])
        g = mex(opts)
        if g != V[y]:
            bad.append((y, g, V[y], sorted(opts)))
            if len(bad) > 3:
                break
    return (len(bad) == 0), bad, ymax
