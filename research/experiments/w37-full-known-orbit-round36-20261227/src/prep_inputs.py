#!/usr/bin/env python3
"""Read-only prep for the direct full PSp(4,7) BFS on 400-line 2-covers.

Writes only under scratch/full-known-orbit-round36/out.  Geometry and mask
conventions are checked against tracked artifacts; all target masks are
materialized as seven little-endian uint64 words (bits 0..399).
"""
from __future__ import annotations
import hashlib
import json
import sys
import time
from pathlib import Path
import numpy as np

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
BASE = HERE.parent
ROOT = BASE.parents[1]
OUT = BASE / "out"
EXP = ROOT / "research" / "experiments"
sys.path.insert(0, str(EXP / "w37-global-spreads-round30-20261227"))
from geom30 import build, symp, canon  # noqa: E402

Q = 7
VECS = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (1, 1, 0, 0)]


def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def mask_to_words(m):
    return np.array([(m >> (64 * w)) & ((1 << 64) - 1) for w in range(7)], dtype="<u8")


def main():
    t0 = time.time()
    geo = build()
    pts, lines = geo["pts"], geo["lines"]
    assert len(pts) == 400 and len(lines) == 400
    pidx = {p: i for i, p in enumerate(pts)}
    lidx = {frozenset(L): i for i, L in enumerate(lines)}
    gen_perms = []
    gen_details = []
    for v in VECS:
        vt = tuple(c % Q for c in v)
        def raw_act(x, vt=vt):
            b = symp(x, vt)
            return tuple((x[k] + b * vt[k]) % Q for k in range(4))
        # raw linear transvection preserves B (using canonical points as reps)
        for i in range(400):
            xi = pts[i]
            ti = raw_act(xi)
            for j in range(i + 1, 400):
                assert symp(ti, raw_act(pts[j])) == symp(xi, pts[j])
        pt_perm = [pidx[canon(raw_act(x))] for x in pts]
        assert sorted(pt_perm) == list(range(400))
        lp = []
        for L in lines:
            image = frozenset(pt_perm[p] for p in L)
            assert image in lidx
            lp.append(lidx[image])
        assert sorted(lp) == list(range(400))
        gen_perms.append(lp)
        gen_details.append({"vector": list(v), "line_perm": lp})
    P = np.array(gen_perms, dtype="<u2")
    assert P.shape == (5, 400)
    P.tofile(OUT / "generators_5x400.u16")
    # Cross-check convention against tracked full 2400x400 transvection table.
    tr_path = EXP / "w37-cegar-asym-round19-20261226/out/transvections.bin"
    tracked = np.fromfile(tr_path, dtype="<u2").reshape(2400, 400)
    tracked_rows = []
    for row in P:
        hits = np.flatnonzero(np.all(tracked == row, axis=1))
        assert len(hits) >= 1, "clean-room generator row absent from tracked table"
        tracked_rows.append(int(hits[0]))
    # Orbit of a line under these five permutations is all 400 lines.
    seen = {0}
    frontier = [0]
    while frontier:
        nxt = []
        for x in frontier:
            for row in P:
                y = int(row[x])
                if y not in seen:
                    seen.add(y)
                    nxt.append(y)
        frontier = nxt
    assert len(seen) == 400

    def check_mask(m, h, label):
        assert m.bit_count() == 100, (label, h, m.bit_count())
        loads = [0] * 400
        x = m
        while x:
            b = x & -x
            line = b.bit_length() - 1
            x ^= b
            for p in lines[line]:
                loads[p] += 1
        assert min(loads) == max(loads) == 2, (label, h[:24], min(loads), max(loads))
        return m

    # Y0 from tracked explicit 100-line witness.
    y0j = json.loads((EXP / "w37-frame-pgl-orbit-20261225/input/dual_q7_m2.json").read_text())
    y0_lines = y0j["solution"]
    assert len(y0_lines) == 100 and len(set(y0_lines)) == 100
    assert all(0 <= l < 400 for l in y0_lines)
    y0 = sum(1 << l for l in y0_lines)
    y0h = f"{y0:0100x}"
    y0 = check_mask(y0, y0h, "Y0")
    mask_to_words(y0).tofile(OUT / "start_y0.u64")
    (OUT / "start_y0.hex").write_text(y0h + "\n")

    # Literal 10080 B-fixed known covers.
    oc_path = EXP / "w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json"
    oc = json.loads(oc_path.read_text())
    known_hex = oc["mask_hex"]
    assert len(known_hex) == 10080 and len(set(known_hex)) == 10080
    literal = [check_mask(int(h, 16), h, "known10080") for h in known_hex]

    # Round27 sampled orbit39000: all occurrences and distinct mask list.
    val_path = EXP / "w37-orbit-flips-round27-20261227/out/orbit_covers_main_validation.tsv"
    orbit_occ = []
    orbit_distinct = []
    orbit_seen = set()
    with open(val_path) as f:
        hdr = f.readline().rstrip("\n").split("\t")
        for ln in f:
            d = dict(zip(hdr, ln.rstrip("\n").split("\t")))
            h = d["mask_hex"]
            m = check_mask(int(h, 16), h, "orbit39000")
            orbit_occ.append(m)
            if m not in orbit_seen:
                orbit_seen.add(m)
                orbit_distinct.append(m)
    assert len(orbit_occ) == 39000 and len(orbit_distinct) == 38996
    assert sum(1 for m in orbit_distinct if m in set(literal)) == 7
    del orbit_occ

    # K3550 three non-B-fixed known-orbit transports.
    k3550_path = EXP / "w37-core-completion-round32-20261227/results/candidates_new_explicit.json"
    k3550j = json.loads(k3550_path.read_text())
    assert k3550j["count"] == 3 and len(k3550j["candidates"]) == 3
    k3550 = [check_mask(int(c["U_hex"], 16), c["U_hex"], "K3550") for c in k3550j["candidates"]]
    assert len(set(k3550)) == 3 and not (set(k3550) & set(literal))

    # K3558 thirty c52 outside-sampled candidates.
    k3558_path = EXP / "w37-orbit-exit-round34-20261227/c52_outside_candidates.json"
    k3558j = json.loads(k3558_path.read_text())
    assert k3558j["count"] == 30 and len(k3558j["candidates"]) == 30
    k3558 = [check_mask(int(c["U_hex"], 16), c["U_hex"], "K3558") for c in k3558j["candidates"]]
    assert len(set(k3558)) == 30 and not (set(k3558) & set(literal)) and not (set(k3558) & orbit_seen)

    # K3561 eighty-one unique outside-sampled candidates (c51+c50+c49).
    k3561_sources = {}
    k3561_all = []
    low = EXP / "w37-orbit-exit-low-round35-20261227"
    for overlap, n_exp in [(51, 11), (50, 54), (49, 16)]:
        p = low / f"c{overlap}_outside_candidates.json"
        j = json.loads(p.read_text())
        assert j["count"] == n_exp and len(j["candidates"]) == n_exp
        ms = [check_mask(int(c["U_hex"], 16), c["U_hex"], f"K3561_c{overlap}") for c in j["candidates"]]
        assert len(set(ms)) == n_exp
        k3561_sources[str(overlap)] = {"path": str(p.relative_to(ROOT)), "count": n_exp}
        k3561_all += ms
    assert len(k3561_all) == 81 and len(set(k3561_all)) == 81
    assert not (set(k3561_all) & set(literal)) and not (set(k3561_all) & orbit_seen)
    k3561 = k3561_all

    groups = [
        ("literal_known10080", literal),
        ("orbit39000_distinct", orbit_distinct),
        ("K3550_three", k3550),
        ("K3558_thirty", k3558),
        ("K3561_eightyone", k3561),
        ("start_Y0", [y0]),
    ]
    rows = []
    manifest_groups = []
    offset = 0
    for name, ms in groups:
        rows.extend(mask_to_words(m) for m in ms)
        manifest_groups.append({"name": name, "offset": offset, "count": len(ms),
                                "unique": len(set(ms))})
        offset += len(ms)
    T = np.stack(rows)
    assert T.shape == (offset, 7) and T.dtype == np.dtype("<u8")
    T.tofile(OUT / "targets_56.bin")
    # Separate distinct set checks (counts inside sets, not just occurrences).
    set_info = {
        "literal_known10080": len(set(literal)),
        "orbit39000_distinct": len(set(orbit_distinct)),
        "K3550_three": len(set(k3550)),
        "K3558_thirty": len(set(k3558)),
        "K3561_eightyone": len(set(k3561)),
        "start_Y0": 1,
    }
    manifest = {
        "task": "task-173 direct full PSp(4,7) orbit BFS from Y0",
        "mask_convention": "int(hex,16); bit l = tracked wplane line l; seven little-endian uint64 words",
        "generator_vectors": [list(v) for v in VECS],
        "generator_line_perm_sha256": sha_file(OUT / "generators_5x400.u16"),
        "generator_rows_in_tracked_2400_table": tracked_rows,
        "tracked_transvection_table_sha256": sha_file(tr_path),
        "tracked_orbit_closure_sha256": sha_file(oc_path),
        "tracked_orbit39000_validation_sha256": sha_file(val_path),
        "k3550_source_sha256": sha_file(k3550_path),
        "k3558_source_sha256": sha_file(k3558_path),
        "k3561_sources": k3561_sources,
        "y0_hex": y0h,
        "targets_bin_sha256": sha_file(OUT / "targets_56.bin"),
        "target_rows": offset,
        "groups": manifest_groups,
        "all_targets_popcount100_and_loads2": True,
        "orbit39000_occurrences": 39000,
        "orbit39000_distinct": len(orbit_distinct),
        "orbit39000_literal_known10080_hits": 7,
        "elapsed_s": round(time.time() - t0, 3),
    }
    (OUT / "inputs_manifest.json").write_text(json.dumps(manifest, indent=1) + "\n")
    print(json.dumps(manifest, indent=1))


if __name__ == "__main__":
    main()
