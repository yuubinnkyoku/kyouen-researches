"""Exact total of 29-point blocking sets of W(3,5).

Reads
  triple_orbits.txt          orbit sizes + representatives (76 orbits, all 620620 triples)
  orbit_counts_partial.json  per-rep solution counts from the DFS sweep
  enum_<a>_<b>_<c>.dat       full (T,E) enumeration for the nonzero reps
and computes

  S = sum over orbits O of |O| * |Omega(rep_O)|  =  sum over all triples E of |Omega(E)|
    =  sum over all 29-blocking sets C of mult(C),

where Omega(E) = {C : E subset C, C minus E a transversal, C blocking} and
mult(C) = #{E subset C : |E|=3, C minus E a transversal}.

mult(C) is determined by the class-multiplicity pattern of C w.r.t. the spread:
  (2,2,2,1,...,1) -> 8,  (3,2,1,...,1) -> 6,  (4,1,...,1) -> 4,
so mult(C) >= 4 for every 29-set.  Hence if S equals the double-pencil value
      46800 * 6 + 3900 * 4 = 296400
and every double pencil is a 29-point blocking set, then no further 29-point
blocking set exists.
"""
import itertools, json, struct, sys
from pathlib import Path
P = 5
def canon(v):
    for x in v:
        if x % P:
            inv = pow(int(x), -1, P); return tuple((inv*y) % P for y in v)
    raise ValueError
POINTS = sorted({canon(v) for v in itertools.product(range(P), repeat=4) if any(v)})
def bform(x, y): return (x[0]*y[1]-x[1]*y[0]+x[2]*y[3]-x[3]*y[2]) % P
BP = [[bform(POINTS[i], POINTS[j]) for j in range(156)] for i in range(156)]
coll = [[j for j in range(156) if j != i and BP[i][j] == 0] for i in range(156)]
PERP = [frozenset([i] + coll[i]) for i in range(156)]
toks = Path("../../w35-close-k1-tau-20261201/independent_tau/board.txt").read_text().split()
vals = list(map(int, toks[2:])); LINES = [vals[i*6:(i+1)*6] for i in range(156)]
COLLPAIRS = [(i, j) for i in range(156) for j in coll[i] if i < j]
assert len(COLLPAIRS) == 2340
used = [False]*156; SPREAD = []
for p in range(156):
    if used[p]: continue
    for l in range(156):
        if p not in LINES[l]: continue
        if all(not used[q] for q in LINES[l]):
            SPREAD.append(l)
            for q in LINES[l]: used[q] = True
            break
assert len(SPREAD) == 26
classOf = {}
for i, li in enumerate(SPREAD):
    for q in LINES[li]: classOf[q] = i

def load_dat(path):
    raw = Path(path).read_bytes()
    assert len(raw) % 116 == 0
    n = len(raw)//116
    return [tuple(struct.unpack_from("<29i", raw, k*116)) for k in range(n)]

def mult_of(C):
    """number of triples E with C minus E a transversal (exact, by brute force)"""
    Cs = set(C); m = 0
    for E in itertools.combinations(sorted(C), 3):
        cc = {}
        ok = True
        for q in Cs:
            if q in E: continue
            c = classOf[q]; cc[c] = cc.get(c, 0)+1
        if len(cc) == 26 and all(v == 1 for v in cc.values()): m += 1
    return m

def check(C):
    S = set(C)
    assert len(S) == 29
    missed = [l for l, L in enumerate(LINES) if not (set(L) & S)]
    hist = {}
    for L in LINES:
        m = len(set(L) & S)
        if m: hist[m] = hist.get(m, 0)+1
    npair = sum(1 for (x, y) in COLLPAIRS if S <= PERP[x] | PERP[y])
    pat = {}
    for q in C: pat[classOf[q]] = pat.get(classOf[q], 0)+1
    return dict(blocked=not missed, hist=hist, npair=npair,
                classpat=sorted(pat.values(), reverse=True), mult=mult_of(C))

if __name__ == "__main__":
    sizes = {}
    for line in Path("triple_orbits.txt").read_text().splitlines():
        if line.startswith("#") or not line.strip(): continue
        p = line.split(); sizes[(int(p[1]), int(p[2]), int(p[3]))] = int(p[0])
    assert len(sizes) == 76, len(sizes)
    part = json.load(open("orbit_counts_partial.json"))
    done = {tuple(map(int, k.split())): v for k, v in part["per_rep"].items()}
    missing = [k for k in sizes if k not in done]
    print("orbits:", len(sizes), " counted:", len(done), " missing:", len(missing))
    if missing:
        print("  MISSING:", missing)
    S_total = 0; omega = {}; bad = []
    for rep, info in sorted(done.items()):
        if info["count"] == 0:
            omega[rep] = 0; continue
        f = Path("enum_%d_%d_%d.dat" % rep)
        if not f.exists():
            print("  no enumeration for", rep); continue
        Cs = sorted(set(load_dat(f)))
        recs = [check(C) for C in Cs]
        assert all(r["blocked"] for r in recs), rep
        npairs = sorted({r["npair"] for r in recs})
        hists = sorted({str(r["hist"]) for r in recs})
        mults = sorted({r["mult"] for r in recs})
        print("rep %-10s |Omega|=%3d of %4d raw  pencils(pair counts)=%s  mult=%s" %
              (str(rep), len(Cs), info["count"], npairs, mults))
        for r in recs:
            if r["npair"] == 0: bad.append((rep, r))
        print("      hists:", hists)
        omega[rep] = len(Cs)
    for rep, sz in sizes.items():
        if rep in omega:
            S_total += sz * omega[rep]
    print()
    print("TOTAL  S = sum_O |O| * |Omega(rep_O)| = ", S_total)
    print("double-pencil value 46800*6 + 3900*4 = 296400")
    print("equal:", S_total == 296400)
    print("non-pencil sets found:", len(bad))
    json.dump(dict(S_total=S_total, pencil_value=296400, equal=(S_total == 296400),
                   omega={str(k): v for k, v in omega.items()},
                   orbit_sizes={str(k): v for k, v in sizes.items()},
                   non_pencil=len(bad), missing=[list(m) for m in missing]),
              open("final_tally.json", "w"), indent=1)
