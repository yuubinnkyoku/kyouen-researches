"""Fit the moment identity  sum_u C(e(u),2) = a C(K,2) + b (v-K) + c X + d E  for W(3,q)."""
import itertools, random
import numpy as np
from pathlib import Path

def load(path):
    toks = Path(path).read_text(encoding="utf-8").split()
    np_, nl = int(toks[0]), int(toks[1]); vals = list(map(int, toks[2:])); per = len(vals)//nl
    return np_, [vals[i*per:(i+1)*per] for i in range(nl)]

def stats(np_, lines, C, r):
    S = set(C)
    kL = [len(S & set(L)) for L in lines]
    E = sum(k*(k-1)//2 for k in kL)
    X = sum(k-1 for k in kL)
    e = [0]*np_
    for li, L in enumerate(lines):
        el = kL[li] - 1
        if el:
            for p in L: e[p] += el
    T = sum(x*(x-1)//2 for x in e)
    return dict(K=len(C), T=T, E=E, X=X)

for q, path, r in [(5, "research/experiments/w35-close-k1-tau-20261201/independent_tau/board.txt", 6),
                   (7, "research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt", 8)]:
    np_, lines = load(path); v = np_
    rng = random.Random(7)
    rows, rhs = [], []
    samples = []
    for K in [3, 5, 8, 13, 21, 34]:
        C = rng.sample(range(np_), K)
        s = stats(np_, lines, C, r); s["v"] = v; samples.append(s)
    # solve for a,b,c,d using 4 samples
    A = []
    for s in samples[:4]:
        A.append([s["K"]*(s["K"]-1)//2, s["v"]-s["K"], s["X"], s["E"]])
    A = np.array(A, dtype=float); y = np.array([s["T"] for s in samples[:4]], dtype=float)
    coef, *_ = np.linalg.lstsq(A, y, rcond=None)
    print(f"q={q} v={v} r={r}: fitted (a,b,c,d) = {np.round(coef,6)}")
    # verify on remaining
    ok = True
    for s in samples[4:]:
        pred = coef @ np.array([s["K"]*(s["K"]-1)//2, s["v"]-s["K"], s["X"], s["E"]])
        print(f"   K={s['K']}: T={s['T']} pred={pred:.3f} E={s['E']} X={s['X']}")
        if abs(pred - s["T"]) > 1e-6: ok = False
    print("   exact on holdout:", ok)
