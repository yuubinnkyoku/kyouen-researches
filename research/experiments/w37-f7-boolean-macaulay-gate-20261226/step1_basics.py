"""Step 1: build incidence, verify data, exact ranks/nullities, positive controls."""
import json
import pathlib
import sys
import time

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import (ROOT, load_frame_data, incidence_from_lines, incidence_from_wplane,
                    affine_setup, encode_solution, eval_quadrics_z, quad_coeffs, save_json)

OUT = pathlib.Path(__file__).resolve().parent / "out"
OUT.mkdir(exist_ok=True)

t0 = time.time()
points, lines, rest = load_frame_data()
print("frame_data: points", len(points), "lines", len(lines), "rest tokens", len(rest))
print("first rest tokens", rest[:5], "last", rest[-5:])
assert len(points) == 400 and len(lines) == 400 and all(len(L) == 8 for L in lines)
N = incidence_from_lines(lines, 400)
assert N.shape == (400, 400)
deg_p = N.sum(axis=0)
deg_l = N.sum(axis=1)
print("point degrees", sorted(set(deg_p.tolist())), "line sizes", sorted(set(deg_l.tolist())))
assert np.all(deg_p == 8) and np.all(deg_l == 8)
# pairwise point collinearity: offdiag of N N^T should be 0/1, row sum 56 offdiag
G = N @ N.T
off = G - np.diag(np.diag(G))
print("NN^T diag", sorted(set(np.diag(G).tolist())), "offdiag vals", sorted(set(off.ravel().tolist())),
      "offdiag rowsum", sorted(set(off.sum(axis=1).tolist())))
assert np.all(np.diag(G) == 8) and set(off.ravel().tolist()) == {0, 1}
assert np.all(off.sum(axis=1) == 56)

# cross-check frame_data against wplane.build(7), both points and lines
w7 = incidence_from_wplane(7)
print("wplane(7): n", w7["n"], "points match", w7["pts"] == points,
      "lines match", [tuple(L) for L in w7["iso_lines"]] == lines)
if w7["pts"] != points:
    print("point order differs; first diffs", [(i, w7["pts"][i], points[i]) for i in range(400) if w7["pts"][i] != points[i]][:5])
if [tuple(L) for L in w7["iso_lines"]] != lines:
    print("line order differs; first diffs", [(i, w7["iso_lines"][i], lines[i]) for i in range(400) if tuple(w7["iso_lines"][i]) != lines[i]][:5])

results = {}
t = time.time()
results["w37_N_rank_F7"] = int(np.linalg.matrix_rank(N % 7)) if False else None
# exact rank/rref over F7 via affine setup
for p in (7, 5, 3):
    st = affine_setup(lines, 400, 3, p)
    print(f"W(3,7), p={p}: rank N={st['rank']}, nullity={st['nullity']}, rowsum={st['rowsum']}, x0 const={st['c0']}")
    results[f"w37_p{p}_m3"] = {"rank": st["rank"], "nullity": st["nullity"], "rowsum": st["rowsum"], "c0": st["c0"]}
print("rref/rank time for 4 primes", round(time.time() - t, 2), "s")

# positive controls for q=7 over F7
for fname, m in [("q7_m2_milp_plane.json", 2), ("q7_m4_milp_plane.json", 4)]:
    path = ROOT / "research/experiments/w37-3ovoid-plane-20261205/output" / fname
    d = json.loads(path.read_text())
    sol = d["solution"]
    x = np.zeros(400, dtype=np.int64)
    x[sol] = 1
    loads = N @ x
    print(f"{fname}: m={m}, size={len(sol)}, line loads={sorted(set(loads.tolist()))}")
    assert len(sol) == m * 50 and np.all(loads == m) and len(set(sol)) == len(sol)
    st = affine_setup(lines, 400, m, 7)
    z = encode_solution(st, x)
    qvals = eval_quadrics_z(st, z)
    print(f"  affine z dim {len(z)}, q_i(z) nonzero count = {int(np.count_nonzero(qvals))}")
    assert np.all(qvals == 0)
    # also evaluate via coefficient arrays
    c, l, qd = quad_coeffs(st)
    zz = z
    val = c.copy()
    val = (val + l @ zz) % 7
    pairs = [(a, b) for a in range(len(z)) for b in range(a, len(z))]
    mon = np.array([(zz[a] * zz[b]) % 7 for a, b in pairs], dtype=np.int64)
    val = (val + qd @ mon) % 7
    assert np.array_equal(val, qvals)
    results[f"control_{fname}"] = {"m": m, "size": len(sol), "loads": sorted(set(loads.tolist())),
                                   "affine_dim": len(z), "q_nonzero": int(np.count_nonzero(qvals)),
                                   "z_sha": __import__("hashlib").sha256(z.tobytes()).hexdigest()}

# positive controls for q=5 over F7 from wplane(5) and q=3 over F5 from wplane(3)
for q, p, m, fnames in [
    (5, 7, 3, ["q5_m3_milp_plane.json", "q5_m3_dfs.json"]),
    (3, 5, 2, ["q3_m2_dfs.json"]),
]:
    w = incidence_from_wplane(q)
    n = w["n"]
    Nq = incidence_from_lines(w["iso_lines"], n)
    assert np.all(Nq.sum(axis=0) == q + 1) and np.all(Nq.sum(axis=1) == q + 1)
    st = affine_setup(w["iso_lines"], n, m, p)
    print(f"W(3,{q}), p={p}, m={m}: n={n}, lines={len(w['iso_lines'])}, rank N={st['rank']}, nullity={st['nullity']}, x0 const={st['c0']}")
    results[f"w3{q}_p{p}_m{m}"] = {"n": n, "lines": len(w["iso_lines"]), "rank": st["rank"], "nullity": st["nullity"], "c0": st["c0"]}
    for fname in fnames:
        path = ROOT / "research/experiments/w37-3ovoid-plane-20261205/output" / fname
        d = json.loads(path.read_text())
        sol = d["solution"]
        x = np.zeros(n, dtype=np.int64)
        x[sol] = 1
        loads = Nq @ x
        print(f"  {fname}: size={len(sol)}, line loads={sorted(set(loads.tolist()))}")
        assert len(sol) == m * (q * q + 1) and np.all(loads == m) and len(set(sol)) == len(sol)
        z = encode_solution(st, x)
        qvals = eval_quadrics_z(st, z)
        print(f"    affine z dim {len(z)}, q_i(z) nonzero count = {int(np.count_nonzero(qvals))}")
        assert np.all(qvals == 0)
        results[f"control_q{q}_{fname}"] = {"m": m, "size": len(sol), "affine_dim": len(z), "q_nonzero": int(np.count_nonzero(qvals))}

results["elapsed_s"] = round(time.time() - t0, 2)
save_json(OUT / "step1_basics.json", results)
print("done in", round(time.time() - t0, 2), "s")
