"""Verify found covers, compute invariants and run exact split tests.

Inputs:
  * the 12 mapped Singer covers (wplane indexing via common.load_singer)
  * emitted new covers from output/orbit_*.json

For every cover C (200 lines):
  - exact verification: 200 distinct isotropic lines, point loads {4:400}
  - canonical key sorted line indices + sha256 400-bit hash
  - S-invariance: is C a union of the 16 fixed S line orbits? plus
    |C cap g_s^e C| for e=1..24 and the S-stabilizer exponents
  - intersections with the 12 cover cluster (sorted vector + histogram),
    with complements, and with the three known 2-covers Y0/seed1/seed2
  - line-collinearity graph invariants on the 200 lines (regularity, triangles,
    spectrum) for orbit comparison
  - split test: HiGHS raw MILP (200 binaries, 400 equalities load=2 per point),
    optionally presolve off; status/time/nodes recorded.  A feasible half is
    extracted and verified exactly; none is expected for GSp images of the 12.
"""
from __future__ import annotations

import argparse
import glob
import json
import time
from collections import Counter

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csc_matrix

import common as C


def json_status(res, dur):
    def opt(name):
        v = getattr(res, name, None)
        return None if v is None else float(v)
    nodes = getattr(res, "mip_node_count", None)
    return {
        "status": int(res.status),
        "message": str(res.message),
        "solve_s": round(dur, 3),
        "mip_node_count": None if nodes is None else int(nodes),
        "mip_gap": opt("mip_gap"),
        "mip_dual_bound": opt("mip_dual_bound"),
        "fun": None if res.fun is None else float(res.fun),
    }


def split_milp(G, cover, presolve="on", time_limit=60.0):
    lines = list(cover)
    n = len(lines)
    B = np.zeros((400, n), dtype=np.int8)
    for i, L in enumerate(lines):
        for p in G["iso_lines"][L]:
            B[p, i] = 1
    constr = LinearConstraint(csc_matrix(B), np.full(400, 2.0), np.full(400, 2.0))
    t = time.time()
    res = milp(c=np.zeros(n), integrality=np.ones(n), bounds=Bounds(np.zeros(n), np.ones(n)), constraints=constr,
               options={"time_limit": float(time_limit), "presolve": presolve == "on", "disp": False})
    dur = time.time() - t
    info = json_status(res, dur)
    info["presolve"] = presolve
    info["nvars"] = n
    info["nrows"] = 400
    info["nnz"] = int(B.sum())
    info["row_degrees"] = dict(sorted(Counter(int(B[p].sum()) for p in range(400)).items()))
    info["col_degrees"] = dict(sorted(Counter(int(B[:, i].sum()) for i in range(n)).items()))
    half = None
    if res.x is not None:
        x = res.x
        dev = float(np.max(np.abs(x - np.round(x))))
        info["max_int_deviation"] = dev
        if dev < 1e-6:
            chosen_idx = [i for i in range(n) if x[i] > 0.5]
            half = sorted(lines[i] for i in chosen_idx)
            info["half_size"] = len(half)
            info["half_load_hist"] = dict(sorted(Counter(C.loads(G, half)).items()))
            rest = sorted(set(lines) - set(half))
            info["rest_size"] = len(rest)
            info["rest_load_hist"] = dict(sorted(Counter(C.loads(G, rest)).items()))
            info["half_rest_intersection"] = len(set(half) & set(rest))
    info["witness_half_lines"] = half
    return info


def split_sat(G, cover):
    """pysat CaDiCaL195 direct exactly-2-of-4 CNF on the cover's 200 lines."""
    from pysat.solvers import Solver
    lines = list(cover)
    pos = {L: i + 1 for i, L in enumerate(lines)}
    clauses = []
    for p in range(400):
        ls = [pos[L] for L in G["lines_through"][p] if L in pos]
        assert len(ls) == 4, (p, ls)
        for sub in [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]:
            triplet = [ls[j] for j in sub]
            clauses.append([-x for x in triplet])  # no 3 ones => at most 2
            clauses.append(list(triplet))          # no 3 zeros => at least 2
    t = time.time()
    solver = Solver(name="cadical195", bootstrap_with=clauses)
    try:
        solver.configure({"seed": 1})
    except Exception:
        pass
    res = solver.solve_limited(expect_interrupt=False)
    dur = time.time() - t
    stats = solver.accum_stats()
    out = {"engine": "pysat CaDiCaL195", "encoding": "direct exactly-2-of-4 (8 clauses/point)", "nvars": 200,
           "nclauses": len(clauses), "result": res, "solve_s": round(dur, 3), "stats": stats, "witness_half_lines": None}
    if res:
        model = solver.get_model()
        val = {lit for lit in model if lit > 0}
        half = sorted(lines[i - 1] for i in val if 1 <= i <= 200)
        out["witness_half_lines"] = half
        out["half_load_hist"] = dict(sorted(Counter(C.loads(G, half)).items()))
    solver.delete()
    return out


def graph_invariants(G, cover):
    lines = list(cover)
    n = len(lines)
    # adjacency by sharing a point
    sets = [set(G["iso_lines"][L]) for L in lines]
    A = np.zeros((n, n), dtype=np.int8)
    for i in range(n):
        for j in range(i + 1, n):
            if sets[i] & sets[j]:
                A[i, j] = A[j, i] = 9  # mark adjacent; A^3 counts closed walks
    ones = (A == 9).astype(np.int32)
    deg = ones.sum(axis=1)
    triangles = int(np.trace(ones @ ones @ ones) // 6)
    # spectrum of 0/1 adjacency matrix
    ev = np.linalg.eigvalsh(ones.astype(float))
    ev_round = [round(float(x), 6) for x in ev]
    # common-neighbour distribution for adjacent pairs
    cn = ones @ ones
    hist_adj = Counter(int(cn[i, j]) for i in range(n) for j in range(i + 1, n) if ones[i, j])
    hist_skew = Counter(int(cn[i, j]) for i in range(n) for j in range(i + 1, n) if not ones[i, j])
    return {
        "vertices": n,
        "edges": int(deg.sum() // 2),
        "degree_histogram": dict(sorted(Counter(int(d) for d in deg).items())),
        "triangles": triangles,
        "common_neighbors_adjacent_hist": dict(sorted(hist_adj.items())),
        "common_neighbors_skew_hist": dict(sorted(hist_skew.items())),
        "spectrum_ascending_rounded_6dp": ev_round,
        "spectrum_note": "Floating-point eigvalsh output, rounded to 6 dp; not used as a hash/invariant (last digits can differ between isomorphic graphs).",
    }


def invariant_record(G, S, known, cover, id_label, source=None):
    lines = sorted(int(x) for x in cover)
    ok, info = C.verify_lines_load(G, lines, 4, 200)
    h = C.cover_hash(lines)
    known_keys = {tuple(c["lines"]): c["id"] for c in S["covers"]}
    known_hashes = {C.cover_hash(c["lines"]): c["id"] for c in S["covers"]}
    all_lines = set(range(400))
    comp = sorted(all_lines - set(lines))
    comp_hash = C.cover_hash(comp)
    comp_ok, comp_info = C.verify_lines_load(G, comp, 4, 200)
    g_line = S["g_line_perm"]
    gs = set(S["covers"][0]["lines"])
    # overlaps |C cap g^e C|, e=0..24
    cur = set(lines)
    overlaps = []
    stab = []
    for e in range(25):
        ov = len(cur & set(lines))
        overlaps.append(ov)
        if ov == 200:
            stab.append(e)
        cur = {g_line[L] for L in cur}
    orbit_counts = [len(set(lines) & o) for o in S["orbit_sets"]]
    s_inv = all((o <= set(lines)) or not (o & set(lines)) for o in S["orbit_sets"])
    assert s_inv == (stab != [0]), (id_label, s_inv, stab, orbit_counts)
    ov12 = {c["id"]: len(set(lines) & set(c["lines"])) for c in S["covers"]}
    ov2 = {k: len(set(lines) & set(known[k])) for k in known}
    is_known = known_keys.get(tuple(lines))
    is_comp_known = known_keys.get(tuple(comp))
    same_as_knownhash = known_hashes.get(h)
    assert is_known == same_as_knownhash, (id_label, is_known, same_as_knownhash, is_comp_known)
    assert (is_comp_known is not None) == (is_known is not None), (id_label, is_known, is_comp_known)
    rec = {
        "id": id_label,
        "source": source,
        "ok": ok,
        "verification": info,
        "complement": {"hash": comp_hash, "ok": comp_ok, "verification": comp_info},
        "canonical_lines_sorted": lines,
        "hash": h,
        "is_known_singer_cover": is_known,
        "is_complement_of_known_singer_cover": is_comp_known,
        "s_invariant": s_inv,
        "s_orbit_intersection_counts": orbit_counts,
        "s_orbit_intersection_histogram": dict(sorted(Counter(orbit_counts).items())),
        "overlap_with_g_powers_C": overlaps,
        "overlap_with_g_powers_histogram": dict(sorted(Counter(overlaps).items())),
        "s_stabilizer_exponents": stab,
        "overlaps_with_known12": ov12,
        "overlaps_with_known12_sorted": sorted(ov12.values()),
        "overlaps_with_known12_histogram": dict(sorted(Counter(ov12.values()).items())),
        "overlap_with_known2": ov2,
        "line_intersection_graph": graph_invariants(G, lines),
    }
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--orbit-files", nargs="+", default=["output/orbit_psp_outer_sample.json"])
    ap.add_argument("--out", default="output/cover_analysis.json")
    ap.add_argument("--skip-split", action="store_true")
    ap.add_argument("--sat-split", action="store_true", help="also run CaDiCaL195 direct split CNF for every cover")
    ap.add_argument("--sat-only-new", action="store_true")
    ap.add_argument("--presolve-off", action="store_true", help="also run raw split MILP with presolve off")
    ap.add_argument("--time-limit", type=float, default=60.0)
    args = ap.parse_args()
    t0 = time.time()
    G = C.build()
    S = C.load_singer(G)
    known = C.load_known_2covers(G)
    records = []
    known_by_hash = {C.cover_hash(c["lines"]): c["id"] for c in S["covers"]}
    # the 12 known mapped covers first
    for c in S["covers"]:
        rec = invariant_record(G, S, known, c["lines"], "known_" + c["id"], source="Singer-invariant cluster (mapped by T)")
        prev = len(rec["canonical_lines_sorted"])
        records.append(rec)
    # new emitted covers from orbit files
    new_seen = set()
    next_id = 0
    for fn in args.orbit_files:
        path = fn if fn.startswith("output/") else fn
        doc = json.load(open(path, encoding="utf-8"))
        for em in doc.get("emitted_new_covers", []):
            h = C.cover_hash(em["lines"])
            if h in known_by_hash:
                continue
            if h in new_seen:
                continue
            new_seen.add(h)
            rec = invariant_record(G, S, known, em["lines"], f"new_N{next_id:03d}", source={"orbit_file": path, "source_singer_id": em.get("source_singer_id"), "transport_g": em.get("transport_g")})
            assert rec["ok"] and not rec["s_invariant"] and not rec["is_known_singer_cover"] and not rec["is_complement_of_known_singer_cover"]
            records.append(rec)
            next_id += 1
    print(f"[analyze] {len(records)} covers verified/analyzed ({next_id} new, {len(records)-next_id} known); t={time.time()-t0:.2f}s", flush=True)
    # split tests
    for rec in records:
        if args.skip_split:
            break
        rec["split_milp_presolve_on"] = split_milp(G, rec["canonical_lines_sorted"], "on", args.time_limit)
        st = rec["split_milp_presolve_on"]
        print(f"[analyze] {rec['id']} hash={rec['hash']} known={rec['is_known_singer_cover']} S_inv={rec['s_invariant']} stab={rec['s_stabilizer_exponents']} ovY0={rec['overlap_with_known2']['Y0']} -> HiGHS status={st['status']} ({st['message']}) {st['solve_s']}s nodes={st['mip_node_count']}", flush=True)
        if st["witness_half_lines"] is not None:
            print(f"[analyze] !!! SPLIT WITNESS FOUND for {rec['id']}: size={st.get('half_size')} half_hist={st.get('half_load_hist')} rest_hist={st.get('rest_load_hist')}", flush=True)
            rec["split_witness"] = {"cover_id": rec["id"], "cover_hash": rec["hash"], "cover_lines": rec["canonical_lines_sorted"], "half_lines": st["witness_half_lines"]}
        if args.presolve_off:
            rec["split_milp_presolve_off"] = split_milp(G, rec["canonical_lines_sorted"], "off", args.time_limit)
            st2 = rec["split_milp_presolve_off"]
            print(f"[analyze]   presolve off: status={st2['status']} ({st2['message']}) {st2['solve_s']}s nodes={st2['mip_node_count']} witness={st2['witness_half_lines'] is not None}", flush=True)
            if st2["witness_half_lines"] is not None:
                rec["split_witness"] = {"cover_id": rec["id"], "cover_hash": rec["hash"], "cover_lines": rec["canonical_lines_sorted"], "half_lines": st2["witness_half_lines"]}
        if args.sat_split and not (args.sat_only_new and rec["id"].startswith("known_")):
            rec["split_sat_cadical195"] = split_sat(G, rec["canonical_lines_sorted"])
            ss = rec["split_sat_cadical195"]
            print(f"[analyze]   SAT split: result={ss['result']} {ss['solve_s']}s stats={ss['stats']} witness={ss['witness_half_lines'] is not None}", flush=True)
            if ss["witness_half_lines"] is not None:
                rec["split_witness"] = {"cover_id": rec["id"], "cover_hash": rec["hash"], "cover_lines": rec["canonical_lines_sorted"], "half_lines": ss["witness_half_lines"]}
    witnesses = [r["split_witness"] for r in records if "split_witness" in r]
    out = {
        "experiment": "w37-nonsinger-m4-20261226",
        "description": "Verification, invariants and exact split status for the 12 mapped Singer-invariant m=4 covers and explicit non-S-invariant GSp transport covers.",
        "params": vars(args),
        "wall_s": round(time.time() - t0, 3),
        "counts": {"total": len(records), "known12": sum(1 for r in records if r["is_known_singer_cover"]), "new": sum(1 for r in records if not r["is_known_singer_cover"]),
                   "s_invariant": sum(1 for r in records if r["s_invariant"]), "non_s_invariant": sum(1 for r in records if not r["s_invariant"]),
                   "splittable_witnesses": len(witnesses)},
        "split_status_counts": dict(sorted(Counter(str(r.get("split_milp_presolve_on", {}).get("status")) for r in records).items())) if not args.skip_split else {},
        "split_witnesses": witnesses,
        "records": records,
    }
    C.OUT.mkdir(exist_ok=True)
    with open(C.OUT / "cover_analysis.json" if args.out == "output/cover_analysis.json" else C.OUT / args.out, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1)
    print(f"[analyze] DONE total={len(records)} new={out['counts']['new']} splittable={len(witnesses)} split_status_counts={out['split_status_counts']} wall={time.time()-t0:.2f}s", flush=True)


if __name__ == "__main__":
    main()
