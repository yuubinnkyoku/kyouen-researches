"""Step 1: build W(3,7) from coordinates, verify srg(400,56,6,8), compare with the
input board file, build the local graph H on the 343 non-neighbours of (1,0,0,0),
verify H is 48-regular, verify Sp(4,7)-transitivity by transvection orbits, and
record LP/Hoffman bounds for context."""
from __future__ import annotations

import json
import time

import numpy as np
from scipy.optimize import linprog

import w37 as W

OUT = __file__.rsplit("\\", 1)[0]
T0 = time.time()
Q = 7
BOARD = (
    "..\\..\\tau-q7-and-w35-census-20261202\\w37_board.txt"
)

pts, idx, LINES, adj, info = W.build(Q)
W.check_srg(info, Q)
print(f"[board] {info}", flush=True)

# ---- compare with the input board file (exact, same canonical ordering) ----
with open(BOARD, encoding="utf-8") as f:
    toks = f.read().split("\n")
head = toks[0].split()
assert head == ["400", "400"], head
file_lines = [tuple(sorted(int(x) for x in ln.split())) for ln in toks[1:] if ln.strip()]
assert len(file_lines) == 400, len(file_lines)
assert sorted(file_lines) == [tuple(L) for L in LINES], "board file differs"
print("[board] input file w37_board.txt matches the coordinate construction exactly", flush=True)
# independent check: rebuild collinearity from the file alone
fadj = [0] * 400
for L in file_lines:
    m = 0
    for p in L:
        m |= 1 << p
    for p in L:
        fadj[p] |= m ^ (1 << p)
assert fadj == adj, "collinearity from file differs"
print("[board] collinearity graph rebuilt from file is identical", flush=True)

# ---- transitivity: orbit of a point under all symplectic transvections ----
assert W.verify_transvections(pts, Q)
p0 = idx[(1, 0, 0, 0)]
orb, passes = W.orbit_of_point(pts, idx, Q, p0)
print(f"[transitivity] orbit of p0 under 400 transvections: {len(orb)}/400 in {passes} passes", flush=True)
# visible (duality) transitivity: check every point has the same local-graph degree sequence
sig = set()
for p in range(400):
    nn = [j for j in range(400) if j != p and not (adj[p] >> j & 1)]
    ds = tuple(
        sorted(
            (sum(1 for b in nn if adj[nn[a]] >> b & 1) for a in range(len(nn))),
            reverse=True,
        )
    )
    sig.add(ds)
print(f"[transitivity] distinct degree sequences of local graphs over all 400 base points: {len(sig)}", flush=True)
assert len(orb) == 400 and len(sig) == 1

# ---- local graph H ----
non, perp, hadj, edges = W.local_graph(adj, 400, p0)
nv = len(non)
assert len(perp) == 57 and nv == 343
assert sorted({h.bit_count() for h in hadj}) == [48], sorted({h.bit_count() for h in hadj})
print(f"[H] |perp(p0)| = {len(perp)}, |V(H)| = {nv}, |E(H)| = {len(edges)}, degree 48", flush=True)
# cross-check mu = 8: neighbours of a vertex that lie in perp(p0)
mu_counts = {adj[non[a]].bit_count() - hadj[a].bit_count() for a in range(nv)}
print(f"[H] |N(x) cap perp(p0)| over x in H = {sorted(mu_counts)}", flush=True)
assert mu_counts == {8}

# ---- LP relaxation with all 400 lines (Hoffman-type bound) ----
A = np.zeros((400, 400))
for r, L in enumerate(LINES):
    for p in L:
        A[r, p] = 1.0
lp = linprog(-np.ones(400), A_ub=A, b_ub=np.ones(400), bounds=[(0, 1)] * 400, method="highs")
lp_opt = -lp.fun
print(f"[LP-400] line-constraint LP optimum = {lp_opt!r} (status {lp.status})", flush=True)
ev = np.linalg.eigvalsh(np.array([[1.0 if adj[i] >> j & 1 else 0.0 for j in range(400)] for i in range(400)]))
hoff = 400 * (-ev[0]) / (56 - ev[0])
print(f"[spectrum] min eigenvalue {ev[0]:.6f}; Hoffman bound alpha(W(3,7)) <= {hoff:.4f}", flush=True)

res = {
    "board": info,
    "board_file_matches_coordinates": True,
    "collinearity_identical": True,
    "transvection_symplectic": True,
    "orbit_size": len(orb),
    "transitivity_passes": passes,
    "local_degree_sequences": len(sig),
    "perp_size": len(perp),
    "H_vertices": nv,
    "H_edges": len(edges),
    "H_degree": 48,
    "H_mu_into_perp": sorted(mu_counts),
    "lp_400_optimum": float(lp_opt),
    "spectrum_min": float(ev[0]),
    "spectrum_max": float(ev[-1]),
    "hoffman_bound": float(hoff),
    "p0": list(pts[p0]),
    "seconds": round(time.time() - T0, 2),
}
with open(OUT + "\\board_check.json", "w", encoding="utf-8") as f:
    json.dump(res, f, indent=1, sort_keys=True)

np.save(OUT + "\\H_adj.npy", np.array(hadj, dtype=object), allow_pickle=True)
np.save(OUT + "\\H_edges.npy", np.array(edges, dtype=np.int32))
with open(OUT + "\\H_vertices.txt", "w", encoding="utf-8") as f:
    f.write(" ".join(str(v) for v in non) + "\n")
print("[done]", json.dumps(res, sort_keys=True), flush=True)
