"""Analyse 29-point sets produced by the triple enumeration: size/blocking check,
line histograms, double-pencil containment, collinear-pair count."""
import itertools, json, struct, sys
from pathlib import Path
P = 5
def canon(v):
    for x in v:
        if x % P:
            inv = pow(int(x), -1, P); return tuple((inv*y) % P for y in v)
    raise ValueError
POINTS = sorted({canon(v) for v in itertools.product(range(P), repeat=4) if any(v)})
assert len(POINTS) == 156
def bform(x, y): return (x[0]*y[1]-x[1]*y[0]+x[2]*y[3]-x[3]*y[2]) % P
BP = [[bform(POINTS[i], POINTS[j]) for j in range(156)] for i in range(156)]
coll = [[j for j in range(156) if j != i and BP[i][j] == 0] for i in range(156)]
assert all(len(c) == 30 for c in coll), [len(c) for c in coll[:5]]
PERP = [frozenset([i] + coll[i]) for i in range(156)]
toks = Path("../../w35-close-k1-tau-20261201/independent_tau/board.txt").read_text().split()
vals = list(map(int, toks[2:])); LINES = [vals[i*6:(i+1)*6] for i in range(156)]
COLLPAIRS = [(i, j) for i in range(156) for j in coll[i] if i < j]
assert len(COLLPAIRS) == 2340

def load(path):
    raw = Path(path).read_bytes()
    assert len(raw) % (29*4) == 0, (len(raw), len(raw) % (29*4))
    n = len(raw)//(29*4)
    return [list(struct.unpack_from("<29i", raw, k*29*4)) for k in range(n)]

def check(C):
    S = set(C)
    assert len(S) == 29 and max(S) < 156 and min(S) >= 0
    missed = [l for l, L in enumerate(LINES) if not (set(L) & S)]
    hist = {}
    for L in LINES:
        m = len(set(L) & S)
        if m: hist[m] = hist.get(m, 0) + 1
    E = sum(1 for (a, b) in COLLPAIRS if a in S and b in S)
    # double-pencil containment
    contain = []
    for (x, y) in COLLPAIRS:
        if S <= PERP[x] | PERP[y]:
            contain.append((x, y))
    return dict(size=len(S), blocked=not missed, missed=missed, hist=hist, Ecoll=E,
                n_containing_pairs=len(contain), containing_pairs=contain[:8])

if __name__ == "__main__":
    out = {}
    for f in sys.argv[1:]:
        sets = load(f)
        rec = [check(C) for C in sets]
        uniq = len({tuple(sorted(C)) for C in sets})
        out[f] = dict(n=len(sets), distinct=uniq, recs=rec)
        print(f, "n=", len(sets), "distinct=", uniq,
              "all_blocked=", all(r["blocked"] for r in rec),
              "hists=", sorted({str(r["hist"]) for r in rec}),
              "E=", sorted({r["Ecoll"] for r in rec}),
              "npairs=", sorted({r["n_containing_pairs"] for r in rec}))
        for r in rec:
            print("   hist", r["hist"], "E", r["Ecoll"], "in_pencil", r["n_containing_pairs"])
    json.dump(out, open("analysis_examples.json", "w"), indent=1)
