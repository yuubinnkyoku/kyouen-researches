#!/usr/bin/env python3
"""Round19 prep: materialize 2400 transvection permutation rows on the 400
isotropic lines (same ordering as tracked orbit_search.build_orbit_tools) AND
their 4x4 matrices over F7.  Also dump known1428 hex masks for the C walker.
Writes only under scratch/cegar-asym-round19/out/.
"""
from __future__ import annotations
import hashlib, itertools, json, sys, time
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent.parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "research/experiments/w37-orbit-local2cover-20261226"))
sys.path.insert(0, str(HERE / "src"))
import orbit_search  # noqa: E402
import common  # noqa: E402
import wplane  # noqa: E402


def main():
    t0 = time.time()
    geo = wplane.build(7)
    pts, raw = geo["pts"], geo["iso_lines"]
    lines = [tuple(sorted(L)) for L in raw]
    pidx = {tuple(p): i for i, p in enumerate(pts)}
    inv7 = [0, 1, 4, 5, 2, 3, 6]
    def canon(v):
        v = [int(x) % 7 for x in v]
        for x in v:
            if x:
                ip = inv7[x]
                return tuple((y * ip) % 7 for y in v)
        raise ValueError("zero")
    pair_to_line = {}
    for li, L in enumerate(lines):
        for a, b in itertools.combinations(L, 2):
            pair_to_line[(a, b)] = li
    allreps = []
    for a, b, c, d in itertools.product(range(7), repeat=4):
        v = (a, b, c, d)
        if not any(v):
            continue
        if canon(v) == v:
            allreps.append(v)
    assert len(allreps) == 400
    J = np.array([[0, 0, 1, 0], [0, 0, 0, 1], [6, 0, 0, 0], [0, 6, 0, 0]], dtype=int)
    perms = []
    mats = []
    reps = []
    for vi, v in enumerate(allreps):
        for t in range(1, 7):
            jv = [v[2], v[3], (-v[0]) % 7, (-v[1]) % 7]
            M = np.eye(4, dtype=int)
            for i in range(4):
                for j in range(4):
                    M[i, j] = (M[i, j] + t * v[i] * jv[j]) % 7
            assert np.all((M.T @ J @ M) % 7 == J)
            out = []
            for L in lines:
                u = pidx[canon(M @ np.array(pts[L[0]], dtype=int))]
                w = pidx[canon(M @ np.array(pts[L[1]], dtype=int))]
                out.append(pair_to_line[(min(u, w), max(u, w))])
            assert len(set(out)) == 400
            perms.append(out)
            mats.append(M.copy())
            reps.append((vi, v, t))
    P = np.asarray(perms, dtype="<u2")
    M = np.asarray(mats, dtype=np.int16)
    assert P.shape == (2400, 400) and M.shape == (2400, 4, 4)
    P.tofile(HERE / "out" / "transvections.bin")
    np.save(HERE / "out" / "transvection_mats.npy", M)
    # cross-check against the canonical tracked builder (its own loop order)
    lines2, perms2 = orbit_search.build_orbit_tools()
    assert lines2 == lines and np.array_equal(P, np.asarray(perms2, dtype="<u2"))
    pools = common.load_pools()
    known = pools["1428"]
    (HERE / "out" / "known1428_hex.txt").write_text("\n".join(format(m, "0100x") for m in known) + "\n")
    meta = dict(perms_sha256=hashlib.sha256((HERE / "out" / "transvections.bin").read_bytes()).hexdigest(),
                mats_sha256=hashlib.sha256((HERE / "out" / "transvection_mats.npy").read_bytes()).hexdigest(),
                known1428_sha256=hashlib.sha256((HERE / "out" / "known1428_hex.txt").read_bytes()).hexdigest(),
                known1428_count=len(known), elapsed_s=round(time.time() - t0, 2),
                note="perms ordering identical to tracked orbit_search.build_orbit_tools; matrices T_{v,t}=I+t v (Jv)^T, r=vi*6+(t-1)")
    (HERE / "out" / "prep_meta.json").write_text(json.dumps(meta, indent=1) + "\n")
    print(json.dumps(meta, indent=1), flush=True)


if __name__ == "__main__":
    main()
