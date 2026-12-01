"""Structure of H and of a witness: fibre (Heisenberg) decomposition and plateau statistics.

Board point 0 is <e3> = (0,0,0,1)  (point ids are the lexicographic order of the canonical
representatives, so the first id is <e3>).  Hence
      p collinear with 0  <=>  B(e3, p) = 0  <=>  p_2 = 0,
so H = { p : p_2 != 0 } = { <(a,b,1,d)> : a,b,d in F_7 },  |H| = 343 = 7^3.

Write w = (a,b) in F_7^2 and t = d.  Then, for two points of H,
      X ~ Y  <=>  B(u,v) = 0  <=>  t' - t = det(w', w),        det((a,b),(a',b')) = a b' - b a'.
This is verified for ALL pairs below.  The 49 sets
      F_w = { (t, w) : t in F_7 }        ("fibres", cosets of the centre)
are cliques of size 7 (they meet no line), and between two distinct fibres the edges form a
perfect matching t' = t + det(w', w).

For a witness S with A_w = S cap F_w the necessary condition is
      A_w  cap  (A_{w'} + det(w',w)) = empty   for all w != w',
in particular   |A_w| + |A_{w'}| <= 7   for all w != w'.
"""
import itertools, json, sys
from collections import Counter
from pathlib import Path

Q = 7
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BOARD = ROOT / "research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt"

with open(BOARD) as f:
    hdr = f.readline().split(); NP, NL = int(hdr[0]), int(hdr[1])
    board = [[int(x) for x in f.readline().split()] for _ in range(NL)]

def canon(v):
    for x in v:
        if x % Q:
            inv = pow(int(x), -1, Q); return tuple((inv*y) % Q for y in v)
    raise ValueError
PTS = sorted({canon(v) for v in itertools.product(range(Q), repeat=4) if any(v)})
def B(x, y): return (x[0]*y[1]-x[1]*y[0]+x[2]*y[3]-x[3]*y[2]) % Q

coll0 = set()
for L in board:
    if 0 in L: coll0 |= set(L)
H_ids = [p for p in range(NP) if p not in coll0]
HI = {p: i for i, p in enumerate(H_ids)}
n = len(H_ids)
adj = [set() for _ in range(n)]
for L in board:
    sub = [HI[p] for p in L if p in HI]
    for a in range(len(sub)):
        for b in range(a+1, len(sub)):
            adj[sub[a]].add(sub[b]); adj[sub[b]].add(sub[a])
deg = sorted({len(a) for a in adj}); m = sum(map(len, adj))//2

# (t, w) coordinates
tw = {}
for i, p in enumerate(H_ids):
    v = PTS[p]; inv = pow(v[2], -1, Q)
    u = tuple((inv*y) % Q for y in v)          # (a, b, 1, d)
    tw[i] = (u[3], (u[0], u[1]))               # (t, w)

ok = True
for i in range(n):
    for j in range(i+1, n):
        ti, wi = tw[i]; tj, wj = tw[j]
        pred = ((tj - ti) % Q == (-(wi[0]*wj[1] - wi[1]*wj[0])) % Q)
        if pred != (j in adj[i]): ok = False
print("[struct] H = Cayley graph of H_3(F_7), (t,w) ~ (t',w') <=> t'-t = det(w',w) :", ok)
print("[struct] n = %d, degree = %s, edges = %d" % (n, deg, m))
fibs = {}
for i in range(n): fibs.setdefault(tw[i][1], []).append(i)
print("[struct] fibres (cosets of the centre): %d, sizes %s" % (len(fibs), sorted({len(v) for v in fibs.values()})))

wf = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "seed32.txt"
S = sorted({int(t) for t in wf.read_text().split()})
Sset = set(S)
occ = Counter(tw[v][1] for v in S)
print("\n[witness] %s : |S| = %d" % (wf.name, len(S)))
print("[witness] fibre occupancy histogram: %s" % dict(Counter(occ.values())))
print("[witness] fibres used: %d of 49 ; max per fibre %d" % (len(occ), max(occ.values())))
print("[witness] necessary condition |A_w|+|A_w'| <= 7 : %s"
      % (max(sum(sorted(occ.values())[-2:]), 0) <= 7))
cnt = Counter()
for v in range(n):
    if v in Sset: continue
    cnt[sum(1 for u in adj[v] if u in Sset)] += 1
print("[witness] plateau: #(v outside S : |N(v) cap S| = j) for j=0..4: %s"
      % [cnt.get(j, 0) for j in range(5)])
f1 = [v for v in range(n) if v not in Sset and sum(1 for u in adj[v] if u in Sset) == 1]
hit = 0
for s in S:
    C = [u for u in f1 if s in adj[u]]
    for a in range(len(C)):
        for b in range(a+1, len(C)):
            if C[b] not in adj[C[a]]: hit += 1
print("[witness] |F1| = %d (equal-size plateau moves) ; (1,2) augmenting pairs = %d" % (len(f1), hit))
json.dump({"n": n, "edges": m, "degree": deg, "cayley_check": ok,
           "fibres": 49, "fibre_size": 7,
           "fibre_occupancy_histogram": {str(k): v for k, v in sorted(Counter(occ.values()).items())},
           "fibres_used": len(occ), "max_per_fibre": max(occ.values()),
           "plateau_cnt_histogram": {str(j): cnt.get(j, 0) for j in range(5)},
           "F1_size": len(f1), "augmenting_pairs": hit},
          open(HERE / "structure.json", "w"), indent=1)
print("\nwrote structure.json")
