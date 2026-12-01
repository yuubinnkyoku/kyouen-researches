"""Build H (the 343-point induced subgraph on points not collinear with board point 0).

Input : ../tau-q7-and-w35-census-20261202/w37_board.txt   (header "400 400", then 400 lines of 8)
Output: adj.bin  (343 vertices x 6 uint64 little-endian bitmask rows)
        h_ids.txt (343 point ids, H-index -> board point id)

No geometry is re-derived here: everything comes from the board file.
"""
import sys, struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BOARD = ROOT / "research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt"

lines = []
with open(BOARD) as f:
    hdr = f.readline().split()
    NP, NL = int(hdr[0]), int(hdr[1])
    for _ in range(NL):
        row = [int(x) for x in f.readline().split()]
        assert len(row) == 8, row
        lines.append(row)
assert len(lines) == NL == 400 and NP == 400

# collinear with point 0  =  union of all lines through 0  (including 0 itself)
perp0 = set()
for L in lines:
    if 0 in L:
        perp0 |= set(L)
print("points collinear with 0 (incl. 0):", len(perp0))

H = [p for p in range(NP) if p not in perp0]
print("H vertices:", len(H), "= 7^3 ?", len(H) == 343)
idx = {p: i for i, p in enumerate(H)}
n = len(H)

adj = [set() for _ in range(n)]
line_of = {}
for li, L in enumerate(lines):
    sub = [p for p in L if p in idx]
    for a in range(len(sub)):
        for b in range(a + 1, len(sub)):
            i, j = idx[sub[a]], idx[sub[b]]
            adj[i].add(j); adj[j].add(i)
    if len(sub) >= 2:
        line_of[li] = sub

deg = sorted({len(a) for a in adj})
m = sum(len(a) for a in adj) // 2
print("degrees:", deg, " edges:", m)

W = (n + 63) // 64
buf = bytearray()
for v in range(n):
    words = [0] * W
    for u in adj[v]:
        words[u >> 6] |= 1 << (u & 63)
    buf += struct.pack("<%dQ" % W, *words)
(HERE / "adj.bin").write_bytes(buf)
(HERE / "h_ids.txt").write_text("\n".join(str(p) for p in H) + "\n")
print("wrote adj.bin (%d bytes), h_ids.txt" % len(buf))

# quick sanity: alpha >= 32 must be reachable by a cheap greedy (not a proof)
import random
best = []
for seed in range(30):
    rnd = random.Random(seed)
    order = list(range(n)); rnd.shuffle(order)
    S = set(); blocked = set()
    for v in order:
        if v not in blocked:
            S.add(v); blocked |= adj[v] | {v}
    if len(S) > len(best): best = sorted(S)
print("best of 30 random greedy:", len(best))
(HERE / "seed_greedy.txt").write_text(" ".join(map(str, best)) + "\n")
