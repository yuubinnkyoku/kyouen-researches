#!/usr/bin/env python3
"""Round28 preflight: target21 structural/semantic tests and positive controls.

Checks performed before launching the full a21 proof run:
  1. tuple map agreement with tracked round25 progress_final.tsv for all 16807 idx;
  2. target23 byte-regression: generalized encoder reproduces tracked round27
     worker CNF SHA256 exactly on a 22-index sample;
  3. target21 structural + semantic bound tests for one representative of every
     distinct |C12| value (10 values): x mtotalizer is exactly bound 20, y
     mtotalizer exactly bound 13, clause counts/hash/literals consistent, and
     direct SAT tests of the cardinality blocks accept exactly the target count
     and reject count-1 / count+1;
  4. target24 positive control on idx7890: SAT, decoded trade passes the tracked
     round25 independent verifier; the tracked round25 a24 FOUND witness is also
     accepted under forced projection; both are rejected by target21 (bounds 20/13);
  5. local drat-trim binary verifies the tracked round27 pilot CNF+DRAT;
  6. writes a pre-run CNF SHA256 snapshot for 177 deterministic target21 indices
     plus tool hashes and versions to preflight_round28.json.
"""
from __future__ import annotations
import collections
import hashlib
import json
import re
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import encode  # noqa: E402
from pysat.card import CardEnc, EncType  # noqa: E402
from pysat.solvers import Cadical195  # noqa: E402

N = 16807


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha_file(p):
    return sha_bytes(Path(p).read_bytes())


def cnf_bytes(clauses, nv):
    return ("p cnf %d %d\n" % (nv, len(clauses)) +
            "".join(" ".join(map(str, c)) + " 0\n" for c in clauses)).encode("ascii")


def main():
    t0 = time.time()
    out = {}
    print("== 1. tuple map vs tracked round25 progress_final.tsv ==", flush=True)
    pf = ROOT / "research/experiments/w37-partial-a23-round25-20261227/progress_final.tsv"
    rows = pf.read_text().splitlines()[1:]
    assert len(rows) == N
    mism = 0
    for row in rows:
        f = row.split("\t")
        idx = int(f[0])
        cr = [int(x) for x in f[1].strip(",").split(",")]
        if encode.crossers_for_idx(idx) != cr:
            mism += 1
    assert mism == 0
    out["tuple_map"] = {"checked": N, "mismatches": mism,
                         "source": "research/experiments/w37-partial-a23-round25-20261227/progress_final.tsv",
                         "source_sha256": sha_file(pf)}
    print("tuple map mismatches:", mism, flush=True)

    print("== 2. target23 byte-regression vs tracked round27 ledger ==", flush=True)
    ledger_path = ROOT / "research/experiments/w37-lrat-a23-round27-20261227/full/results_sorted.tsv"
    lines = ledger_path.read_text().splitlines()
    hdr = lines[0].split("\t")
    r27 = {int(d["idx"]): d for d in (dict(zip(hdr, l.split("\t"))) for l in lines[1:])}
    assert len(r27) == N
    sel23 = sorted(set(range(0, 16001, 1000)) | {1, 100, 7890, 9219, 16806})
    reg = []
    for idx in sel23:
        clauses, meta = encode.build_instance(23, idx, "mtotalizer")
        h = sha_bytes(cnf_bytes(clauses, meta["nv"]))
        ok = (h == r27[idx]["cnf_sha256"] and
              int(r27[idx]["nv"]) == meta["nv"] and
              int(r27[idx]["nclauses"]) == meta["nclauses"] and
              int(r27[idx]["base_clauses"]) == meta["base_clauses"] and
              int(r27[idx]["c12_count"]) == meta["c12_count"])
        reg.append({"idx": idx, "m": meta["c12_count"], "nv": meta["nv"],
                    "nclauses": meta["nclauses"], "cnf_sha256": h,
                    "round27_cnf_sha256": r27[idx]["cnf_sha256"], "identical": ok})
        assert ok, (idx, reg[-1])
        print("  target23 idx%05d m=%d nv=%d clauses=%d SHA matches round27 worker CNF: True" % (
            idx, meta["c12_count"], meta["nv"], meta["nclauses"]), flush=True)
    out["target23_regression"] = {"sample": len(reg), "all_identical": True,
                                  "round27_ledger_sha256": sha_file(ledger_path), "rows": reg}

    print("== 3. target21 structural + semantic tests across all |C12| values ==", flush=True)
    lines_geom = encode.get_geom()
    lsets = [set(L) for L in lines_geom]
    lbits = [sum(1 << p for p in L) for L in lines_geom]
    line0bits = lbits[0]
    skew0 = [l for l in range(400) if l != 0 and not (lbits[l] & line0bits)]
    through = [0] * 400
    for l, L in enumerate(lines_geom):
        for p in L:
            through[p] |= 1 << l

    def c12_for_idx(idx):
        cross = encode.crossers_for_idx(idx)
        forb = 0
        for c in cross:
            for p in lines_geom[c]:
                forb |= through[p]
        return [l for l in skew0 if not ((forb >> l) & 1)]

    reps = {}
    expected_m = {96, 98, 99, 100, 101, 102, 103, 104, 111, 126}
    scan = 0
    while set(reps) != expected_m and scan < N:
        cc = c12_for_idx(scan)
        if len(cc) not in reps:
            reps[len(cc)] = scan
        scan += 1
    assert set(reps) == expected_m, (sorted(reps), scan)
    # explicit known anchors
    for idx, want in ((0, 103), (7890, 101), (9219, 126)):
        got = len(c12_for_idx(idx))
        assert got == want, (idx, got, want)
        assert reps[want] <= idx
    print("found one representative for every m in", sorted(reps), "after scanning", scan, "indices", flush=True)

    def card_block_semantics(block, lits, bound):
        """Direct SAT tests of a cardinality block under forced literal assignments."""
        tests = {}
        for k in (bound - 1, bound, bound + 1):
            assumps = [v if i < k else -v for i, v in enumerate(lits)]
            s = Cadical195(bootstrap_with=block)
            r = s.solve(assumptions=assumps)
            s.delete()
            tests[k] = bool(r)
        return tests

    struct = []
    for m in sorted(reps):
        idx = reps[m]
        clauses, meta = encode.build_instance(21, idx, "mtotalizer")
        assert meta["target"] == 21 and meta["idx"] == idx
        assert meta["c12_count"] == m and len(meta["C12"]) == m and len(meta["skew0"]) == 343
        C12 = meta["C12"]
        ystart = meta["ystart"]
        ylits = list(range(ystart, ystart + m))
        assert [meta["yvar"][str(l)] for l in C12] == ylits
        # Reconstruct the expected mtotalizer blocks independently.
        ex = CardEnc.equals(lits=list(range(1, 344)), bound=20, top_id=343, encoding=EncType.mtotalizer)
        ey = CardEnc.equals(lits=ylits, bound=13, top_id=meta["base_nv"], encoding=EncType.mtotalizer)
        ex_cl = [list(c) for c in ex.clauses]
        ey_cl = [list(c) for c in ey.clauses]
        xa = meta["base_clauses"]
        xb = xa + len(ex_cl)
        assert meta["base_clauses"] == xa and meta["nclauses"] == len(clauses)
        assert ex.nv == meta["xtop"] == 4035
        assert len(ex_cl) == meta["card_x"][1] and ex.nv - 343 == meta["card_x"][0]
        assert clauses[xa:xb] == ex_cl, "x cardinality block not exactly target21 bound20"
        assert clauses[xb:] == ey_cl, "y cardinality block not exactly target21 bound13"
        assert len(ey_cl) == meta["card_y"][1] and ey.nv - meta["base_nv"] == meta["card_y"][0]
        assert meta["nv"] == ey.nv
        # Ensure these are genuinely different blocks from the accidental target23 bounds.
        e23x = CardEnc.equals(lits=list(range(1, 344)), bound=22, top_id=343, encoding=EncType.mtotalizer)
        e23y = CardEnc.equals(lits=ylits, bound=15, top_id=meta["base_nv"], encoding=EncType.mtotalizer)
        assert ex_cl != [list(c) for c in e23x.clauses]
        assert ey_cl != [list(c) for c in e23y.clauses]
        # Independent clause statistics from meta/geometry.
        kinds = collections.Counter(meta["kind_counts"])
        counts = meta["kind_counts"]
        assert counts["A_atleast1_Z0"] == 56 and counts["A_atmost1_Z0"] == 56 * 21
        assert counts["C_AMO_x_outside"] == 336 * 21
        assert counts["C_x_imp_ORy"] == 336 * 7
        ycnts = [sum(1 for l in C12 if p in lsets[l]) for p in meta["outside"]]
        assert counts["C_y_imp_ORx"] == sum(ycnts) == 8 * m
        assert counts["C_AMO_y_outside"] == sum(c * (c - 1) // 2 for c in ycnts)
        assert counts["D_not_x_and_y"] == m
        assert sum(counts.values()) == meta["base_clauses"]
        assert meta["base_clauses"] + len(ex_cl) + len(ey_cl) == len(clauses) == meta["nclauses"]
        # Literal sanity across the whole CNF.
        assert all(c and all(isinstance(v, int) and v != 0 and abs(v) <= meta["nv"] for v in c) for c in clauses)
        assert all(len(set(c)) == len(c) for c in clauses)
        assert max(abs(v) for c in clauses for v in c) == meta["nv"]
        # Semantic count tests of each block separately.
        xt = card_block_semantics(ex_cl, list(range(1, 344)), 20)
        yt = card_block_semantics(ey_cl, ylits, 13)
        assert xt == {19: False, 20: True, 21: False}, (idx, xt)
        assert yt == {12: False, 13: True, 14: False}, (idx, yt)
        rec = {"m": m, "representative_idx": idx, "crossers": meta["crossers"],
               "nv": meta["nv"], "base_nv": meta["base_nv"], "nclauses": meta["nclauses"],
               "base_clauses": meta["base_clauses"], "x_card_aux": meta["card_x"][0],
               "x_card_clauses": meta["card_x"][1], "y_card_aux": meta["card_y"][0],
               "y_card_clauses": meta["card_y"][1], "x_block_bound20_sat_tests": xt,
               "y_block_bound13_sat_tests": yt,
               "x_block_differs_from_bound22": True, "y_block_differs_from_bound15": True}
        struct.append(rec)
        print("  m=%d rep idx=%d nv=%d clauses=%d base=%d; x bound20 tests=%s; y bound13 tests=%s" % (
            m, idx, meta["nv"], meta["nclauses"], meta["base_clauses"], xt, yt), flush=True)
    out["target21_structural"] = {"m_values_tested": sorted(reps),
                                  "representatives": {str(k): v for k, v in sorted(reps.items())},
                                  "rows": struct, "all_ok": True}

    print("== 4. target24 positive control idx7890 + target21 rejection ==", flush=True)
    cl24, meta24 = encode.build_instance(24, 7890, "mtotalizer")
    print("  target24 idx7890: m=%d nv=%d clauses=%d" % (meta24["c12_count"], meta24["nv"], len(cl24)), flush=True)
    t = time.time()
    s = Cadical195(bootstrap_with=cl24)
    r24 = s.solve()
    stats24 = s.accum_stats()
    model24 = s.get_model()
    s.delete()
    assert r24 is True
    P24, N24 = encode.decode_model(model24, meta24)
    verify_input = {"idx": 7890, "crossers": meta24["crossers"], "P": P24, "N": N24}
    Path("control_a24_idx7890_verify_input.json").write_text(json.dumps(verify_input) + "\n")
    print("  target24 solve SAT wall=%.3fs conflicts=%d; P(%d)=%s; N(%d)=%s" % (
        time.time() - t, stats24.get("conflicts", -1), len(P24), P24, len(N24), N24), flush=True)
    vf = subprocess.run([sys.executable, str(HERE / "verify_found.py"),
                         str(HERE / "control_a24_idx7890_verify_input.json")],
                        capture_output=True, text=True, timeout=120)
    Path("control_verify.log").write_text(vf.stdout + vf.stderr)
    assert vf.returncode == 0 and "VERIFIED" in vf.stdout and '"ok": true' in vf.stdout, (vf.returncode, vf.stdout[-500:], vf.stderr[-500:])
    mverify = re.search(r"VERIFIED (\{.*\})", vf.stdout)
    assert mverify
    vobj = json.loads(mverify.group(1))
    assert vobj["ok"] and vobj["a"] == 24 and vobj["sizes"] == [24, 24] and vobj["incidence_hist"] == {"0": 208, "1": 192}
    print("  independent round25 verifier: VERIFIED a=24 sizes[24,24] hist{0:208,1:192}", flush=True)
    out["control_a24"] = {"idx": 7890, "m": meta24["c12_count"], "nv": meta24["nv"],
                          "nclauses": len(cl24), "solve_s": round(time.time() - t, 4),
                          "stats": {k: stats24.get(k) for k in ("conflicts", "decisions", "propagations", "restarts")},
                          "P": P24, "N": N24, "verify_ok": True, "verify_a": vobj["a"],
                          "incidence_hist": vobj["incidence_hist"]}
    # Force tracked round25 a24 FOUND witness into the target24 formula -> SAT, exact projection.
    found_path = ROOT / "research/experiments/w37-partial-a23-round25-20261227/control24_progress.tsv.FOUND.json"
    found = json.loads(found_path.read_text())
    Pset, Nset = set(found["P"]), set(found["N"])
    assumps = []
    for k, v in meta24["xvar"].items():
        assumps.append(v if int(k) in Pset else -v)
    for k, v in meta24["yvar"].items():
        assumps.append(v if int(k) in Nset else -v)
    s = Cadical195(bootstrap_with=cl24)
    rw = s.solve(assumptions=assumps)
    if rw:
        Pr, Nr = encode.decode_model(s.get_model(), meta24)
    s.delete()
    assert rw is True and set(Pr) == Pset and set(Nr) == Nset
    print("  tracked round25 a24 FOUND witness accepted under forced projection: True; projection exact: True", flush=True)
    out["control_a24"]["tracked_round25_witness_accepted"] = True
    out["control_a24"]["tracked_witness_projection_exact"] = True
    # Same forced projection into target21 formula -> must be UNSAT (size 24 != 21).
    cl21_7890, meta21_7890 = encode.build_instance(21, 7890, "mtotalizer")
    assert cl21_7890 != cl24
    assumps21 = []
    for k, v in meta21_7890["xvar"].items():
        assumps21.append(v if int(k) in Pset else -v)
    for k, v in meta21_7890["yvar"].items():
        assumps21.append(v if int(k) in Nset else -v)
    s = Cadical195(bootstrap_with=cl21_7890)
    r21reject = s.solve(assumptions=assumps21)
    s.delete()
    assert r21reject is False, "target21 must reject a 24-line trade projection"
    print("  same forced a24 projection on target21 idx7890: UNSAT (correctly rejected by bounds 20/13)", flush=True)
    out["control_a24"]["forced_projection_target21_idx7890_unsat"] = True
    out["target21_idx7890_nv"] = meta21_7890["nv"]
    out["target21_idx7890_nclauses"] = len(cl21_7890)

    print("== 5. local drat-trim binary smoke on tracked round27 pilot ==", flush=True)
    pcnf = HERE / "a23_idx0_mtotalizer.cnf"
    pproof = HERE / "a23_idx0_additions_only.drat"
    d = subprocess.run([str(HERE / "drat-trim.exe"), str(pcnf), str(pproof)],
                       capture_output=True, text=True, timeout=120)
    Path("drat_trim_round27_pilot.log").write_text(d.stdout + d.stderr)
    assert d.returncode == 0 and re.search(r"^s VERIFIED\s*$", d.stdout, re.M), (d.returncode, d.stdout[-500:])
    out["drat_trim_smoke"] = {"cnf": pcnf.name, "cnf_sha256": sha_file(pcnf),
                               "proof": pproof.name, "proof_sha256": sha_file(pproof),
                               "exit": d.returncode, "verified": True}
    print("  drat-trim.exe exit0 s VERIFIED on round27 pilot additions-only proof", flush=True)

    print("== 6. pre-run target21 CNF snapshot (177 deterministic indices) ==", flush=True)
    sel21 = sorted(set(range(0, 16801, 100)) | {1, 7855, 7873, 7874, 7886, 7890, 9219, 16806} | set(reps.values()))
    snap = []
    t1 = time.time()
    for n, idx in enumerate(sel21):
        clauses, meta = encode.build_instance(21, idx, "mtotalizer")
        assert meta["target"] == 21
        snap.append({"idx": idx, "m": meta["c12_count"], "nv": meta["nv"],
                     "base_nv": meta["base_nv"], "nclauses": meta["nclauses"],
                     "base_clauses": meta["base_clauses"],
                     "cnf_sha256": sha_bytes(cnf_bytes(clauses, meta["nv"]))})
        if (n + 1) % 50 == 0 or n + 1 == len(sel21):
            print("  snapshot %d/%d elapsed=%.1fs" % (n + 1, len(sel21), time.time() - t1), flush=True)
    assert len({r["idx"] for r in snap}) == len(snap)
    out["preflight_cnf_snapshot"] = {"target": 21, "count": len(snap), "rows": snap,
                                      "elapsed_s": round(time.time() - t1, 2)}

    out["tools"] = {
        "python": sys.version.split()[0],
        "pysat": __import__("pysat").__version__,
        "encode_py_sha256": sha_file(HERE / "encode.py"),
        "run_all_py_sha256": sha_file(HERE / "run_all.py"),
        "summarize_py_sha256": sha_file(HERE / "summarize.py"),
        "reverify_sample_py_sha256": sha_file(HERE / "reverify_sample.py"),
        "drat_trim_c_sha256": sha_file(HERE / "drat-trim.c"),
        "drat_trim_exe_sha256": sha_file(HERE / "drat-trim.exe"),
        "tracked_vendor_drat_trim_c_sha256": sha_file(
            ROOT / "research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c"),
        "geom_sha256": sha_file(ROOT / "research/experiments/w37-partial-a23-round25-20261227/geom.txt"),
        "found_witness_sha256": sha_file(found_path),
    }
    xz = subprocess.run(["xz", "--version"], capture_output=True, text=True)
    out["tools"]["xz_cli"] = xz.stdout.strip().splitlines()[0] if xz.stdout else ""
    assert out["tools"]["drat_trim_c_sha256"] == out["tools"]["tracked_vendor_drat_trim_c_sha256"]
    out["total_elapsed_s"] = round(time.time() - t0, 2)
    out["ok"] = True
    Path("preflight_round28.json").write_text(json.dumps(out, indent=1) + "\n")
    print("PREFLIGHT OK elapsed=%.1fs snapshot=%d target23_regression=%d structural_m=%d" % (
        out["total_elapsed_s"], len(snap), len(reg), len(struct)), flush=True)


if __name__ == "__main__":
    main()
