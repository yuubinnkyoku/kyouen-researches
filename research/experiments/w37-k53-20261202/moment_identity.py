"""Verify the general moment identity  T = r*C(K,2) - C(q+1,2)(v-K) - r^2 X + 2q E  on many random sets."""
import random
from pathlib import Path

def load(path):
    toks = Path(path).read_text(encoding="utf-8").split()
    np_, nl = int(toks[0]), int(toks[1]); vals = list(map(int, toks[2:])); per = len(vals)//nl
    return np_, [vals[i*per:(i+1)*per] for i in range(nl)]

def build(q):
    import itertools
    Q = q
    def canon(v):
        for x in v:
            if x % Q:
                inv = pow(int(x), -1, Q); return tuple((inv*y) % Q for y in v)
        raise ValueError
    P = sorted({canon(v) for v in itertools.product(range(Q), repeat=4) if any(v)})
    IDX = {p: i for i, p in enumerate(P)}
    def bf(x, y): return (x[0]*y[1]-x[1]*y[0]+x[2]*y[3]-x[3]*y[2]) % Q
    lines = set()
    for i in range(len(P)):
        for j in range(i+1, len(P)):
            if bf(P[i], P[j]) != 0: continue
            span = set()
            for a in range(Q):
                for b in range(Q):
                    if (a, b) == (0, 0): continue
                    w = tuple((a*P[i][k] + b*P[j][k]) % Q for k in range(4))
                    span.add(IDX[canon(w)])
            lines.add(tuple(sorted(span)))
    return len(P), sorted(lines)

def check(q, np_, lines, ntests=25, seed=1):
    r = q+1; v = np_
    rng = random.Random(seed)
    bad = 0
    for _ in range(ntests):
        K = rng.randrange(1, v)
        C = set(rng.sample(range(v), K))
        kL = [len(C & set(L)) for L in lines]
        E = sum(k*(k-1)//2 for k in kL); X = sum(k-1 for k in kL)
        e = [0]*v
        for li, L in enumerate(lines):
            el = kL[li]-1
            if el:
                for p in L: e[p] += el
        T = sum(x*(x-1)//2 for x in e)
        pred = r*K*(K-1)//2 - (q+1)*q//2*(v-K) - r*r*X + 2*q*E
        if T != pred:
            bad += 1
            if bad <= 3: print(f"  q={q} K={K} MISMATCH T={T} pred={pred} E={E} X={X}")
    print(f"q={q}: {ntests-bad}/{ntests} exact")
    return bad

for q in (2, 3):
    np_, lines = build(q)
    check(q, np_, lines)
for q, path in [(5, "research/experiments/w35-close-k1-tau-20261201/independent_tau/board.txt"),
                (7, "research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt")]:
    np_, lines = load(path)
    check(q, np_, lines)
