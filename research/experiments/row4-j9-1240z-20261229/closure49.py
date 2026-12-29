"""closure49.py - symbolic mex-closure checker for law49 (all k, master formula).

Identical machinery to the published closure48.py (K3774 kit), with two
differences:
  (a) child forms come from law49 (covers ALL k, master formula);
  (b) a signature memo: for k>=7 comps the base cell y=4-B is always
      negative (never inside the window y>=0), so the check is a pure
      function of (sigma, form_X, [(shift, sigma_Y, form_Y)]).  Heavy
      families are deduped on that signature; per-comp semantics are
      unchanged (same signature => identical check).
"""
from law49 import law49
from law4 import form_vals

_sig_memo = {}

def law_value(X, y):
    if y < 0:
        return None
    f = law49(X)
    sig = sum(X) % 2
    return form_vals(f, sig, y)[y]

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

def closure_check(X, extra=6, memo=True):
    f = law49(X)
    sig = sum(X) % 2
    ch = children(X)
    ch_forms = [(sh, sum(Y) % 2, law49(Y)) for Y, sh in ch]
    key = None
    if memo and len(X) >= 7:
        key = (sig, f, tuple(ch_forms))
        if key in _sig_memo:
            return _sig_memo[key][0], _sig_memo[key][1], _sig_memo[key][2]
    ymax = 12
    if f[0] == "P":
        ymax = max(ymax, f[1] + 3)
    for sh, sy, g in ch_forms:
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
        for (Y, sh), (sh2, sy, g) in zip(ch, ch_forms):
            v = law_value(Y, y + sh)
            if v is not None:
                opts.add(v)
        if y >= 1:
            opts.add(1 ^ V[y-1])
        g2 = mex(opts)
        if g2 != V[y]:
            bad.append((y, g2, V[y], sorted(opts)))
            if len(bad) > 3:
                break
    res = (len(bad) == 0, bad, ymax)
    if key is not None:
        _sig_memo[key] = res
    return res
