"""closure.py - symbolic mex-closure checker for law4.

For comp X: computes option values from the LAW (children forms via law4,
toggle = 1 XOR V(y-1) with V = law4(X) claim itself) and checks
mex(options at y) == law4(X) value at y, for y in a sufficient window.
If this holds for X, the induction step (s-1 -> s) is valid at X.
"""
from law4 import law4, form_vals

def law_value(X, y):
    f = law4(X)
    sig = sum(X) % 2
    return form_vals(f, sig, y)[y] if y >= 0 else None

def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g

def children(X):
    """Distinct-value children: list of (Y, yshift)."""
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
    """Return (ok, detail). Window covers all anomalies of claim and children."""
    f = law4(X)
    sig = sum(X) % 2
    # window: claim anomalies + children anomalies + slack
    ymax = 12
    if f[0] == "P":
        ymax = max(ymax, f[1] + 3)
    for Y, sh in children(X):
        g = law4(Y)
        if g[0] == "P":
            # child evaluated at y+sh; its 2 sits at y = g[1]-sh
            ymax = max(ymax, g[1] - sh + 4)
    ymax = max(ymax, extra)
    V = form_vals(f, sig, ymax)
    Bv = sum(X) + len(X) - 1
    base_y = 4 - Bv   # engine returns 0 here by definition (z=0)
    bad = []
    for y in range(0, ymax+1):
        if y == base_y:
            # base cell: value forced to 0 by engine definition; law agreement
            # is checked separately (check_base_agreement). No mex closure.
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
