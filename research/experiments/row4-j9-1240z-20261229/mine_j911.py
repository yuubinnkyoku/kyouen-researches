"""mine_j911.py - fresh Lambda mining dump for j=9,10,11 (+ j=12 boundary probe).

Prediction-free extraction: for each probe comp, compute the engine window,
read off the P-threshold tau directly from the engine row (position of the
unique 2), then implied Lambda = tau + 4o + t. Compare with the master
formula LamF. Also j=12 probes (out-of-scope boundary, reported separately).
"""
import sys
from functools import lru_cache
sys.setrecursionlimit(1000000)

def B(X): return sum(X) + len(X) - 1

@lru_cache(maxsize=None)
def row(c, X, y):
    if y + B(X) - c == 0:
        return 0
    opts = set(); seen = set()
    for i, x in enumerate(X):
        if x in seen: continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x-1,) + X[i+1:], reverse=True))
            opts.add(row(c, Y, y))
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            opts.add(row(c, Y, y + 1))
    if y >= 1:
        opts.add(1 ^ row(c, X, y - 1))
    g = 0
    while g in opts: g += 1
    return g

from law49 import LamF, law49
from law4 import form_vals

def engine_tau(X, ymax):
    """Return (form, tau) read off the engine row, prediction-free."""
    s = sum(X); sig = s % 2
    vals = [row(4, X, y) for y in range(ymax + 1)]
    if all(v == sig for v in vals):
        return ("AS", None)
    twos = [y for y, v in enumerate(vals) if v == 2]
    if len(twos) == 1:
        tau = twos[0]
        ok = all(v == 1 - sig for y, v in enumerate(vals) if y < tau)
        tail_ok = all(v == sig for y, v in enumerate(vals) if y > tau)
        if ok and tail_ok:
            return ("P", tau)
    return ("OTHER", vals)

probes = []
for k in (9, 10, 11):
    m_hi = 7 if k <= 10 else 6                # box-size guard (OOM lesson)
    for m in range(6, m_hi+1):                # (m^k) ladder
        probes.append((m,)*k)
    for m in (6, 7):                          # small-tail mixes
        probes.append(tuple(sorted((m,)*(k-1) + (4,), reverse=True)))
        probes.append(tuple(sorted((m,)*(k-1) + (3,), reverse=True)))
        probes.append(tuple(sorted((m,)*(k-2) + (4, 3), reverse=True)))
        probes.append(tuple(sorted((m,)*(k-2) + (5, 2), reverse=True)))
        probes.append(tuple(sorted((m,)*(k-3) + (5, 2, 2), reverse=True)))
        probes.append(tuple(sorted((m,)*(k-3) + (4, 4, 3), reverse=True)))
# j=12 boundary probes (OUT OF SCOPE of the k<=11 claim; small boxes only)
j12 = [(6,)*12, (7,)*12]

print("=== j=9,10,11 Lambda mining (engine-derived, prediction-free) ===")
bad = 0
for X in probes:
    k = len(X)
    f_pred = law49(X)
    pred_tau = f_pred[1] if f_pred[1] is not None and f_pred[0] == "P" else None
    ymax = (pred_tau + 6) if pred_tau is not None else 16
    f_eng, tau_eng = engine_tau(X, ymax)
    row.cache_clear()
    s = sum(X); o = X.count(1); t = 2*max(X) - B(X)
    core = tuple(p for p in X if p > 1)
    if f_eng == "P":
        lam_eng = tau_eng + 4*o + t
        lam_f = LamF(core)
        match = "OK" if lam_eng == lam_f else "MISMATCH"
        if lam_eng != lam_f: bad += 1
        print(f"k={k:2d} {str(X):34s} engine P({tau_eng:2d})  Lambda_eng={lam_eng:4d}  LamF={lam_f:4d}  {match}")
    else:
        pred = f_pred[0]
        match = "OK" if f_eng == pred else "MISMATCH"
        if f_eng != pred: bad += 1
        print(f"k={k:2d} {str(X):34s} engine {f_eng:3s}          predicted {pred:3s}              {match}")
print("mining mismatches:", bad)

print()
print("=== j=12 boundary probes (conjecture support only, outside k<=11 scope) ===")
for X in j12:
    f_pred = law49(X)
    pred_tau = f_pred[1] if f_pred[0] == "P" else None
    ymax = (pred_tau + 6) if pred_tau is not None else 16
    try:
        f_eng, tau_eng = engine_tau(X, ymax)
        row.cache_clear()
        s = sum(X); o = X.count(1); t = 2*max(X) - B(X)
        core = tuple(p for p in X if p > 1)
        if f_eng == "P":
            lam_eng = tau_eng + 4*o + t
            print(f"k=12 {str(X):34s} engine P({tau_eng}) Lambda_eng={lam_eng} LamF={LamF(core)} pred={f_pred}")
        else:
            print(f"k=12 {str(X):34s} engine {f_eng} predicted {f_pred[0]}")
    except Exception as e:
        print(f"k=12 {X}: FAILED ({type(e).__name__})")
        row.cache_clear()
