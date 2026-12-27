#!/usr/bin/env python3
"""Round39 controls for the target a=11 direct-selection encoder.

All writes stay in scratch/drat-a11-round39. Bytecode writing is disabled so
read-only imports of tracked modules do not create tracked __pycache__ files.

Checks
  1. Exact DIMACS-byte regressions on idx 0,1,100,7890,16806:
       target12 vs tracked round38 encoder;
       target13 vs tracked round37 encoder;
       target14 vs tracked round36 encoder;
       target15 vs tracked round35 encoder;
       target16 vs tracked round34 encoder;
       target17 vs tracked round33 encoder;
       target18 vs tracked round32 encoder;
       target19 vs tracked round31 encoder;
       target20 vs corrected tracked round29 encoder;
       target22 vs tracked round28 encoder;
       target23 and target24 vs tracked round27 encoder.
  2. Target11 CNF across all ten m=|C12| values (one representative tuple per m):
       - x block equals fresh CardEnc.equals(bound=10) mtotalizer on literals 1..343;
       - y block equals fresh CardEnc.equals(bound=3) mtotalizer on actual tuple y vars;
       - x-count semantics: 10 SAT, 9 and 11 UNSAT (three selections each);
       - y-count semantics: 3 SAT, 2 and 4 UNSAT (three selections each);
       - joint cardinality blocks accept only (10,3) and reject neighbors
         (9,3),(11,3),(10,2),(10,4) in first/spread selections;
       - base clauses A,C,D identical across targets 11/12/13/14/15/16/17/18/19/20/22/23/24;
         target11 x/y blocks differ from each of the other twelve targets.
  3. Target12 (the tracked round38 main) and target13..18 regression
     semantic controls at all ten m values:
      target12 with fresh bounds x=11, y=4 (x11 SAT vs10/12 UNSAT; y4 SAT vs3/5
      UNSAT; joint (11,4) accept and neighbors reject);
      target13 with fresh bounds x=12, y=5 (x12 SAT vs11/13 UNSAT; y5 SAT vs4/6
      UNSAT; joint (12,5) accept and neighbors reject);
      target14 with fresh bounds x=13, y=6 (x13 SAT vs12/14 UNSAT; y6 SAT vs5/7
      UNSAT; joint (13,6) accept and neighbors reject);
      target15 with fresh bounds x=14, y=7 (x14 SAT vs13/15 UNSAT; y7 SAT vs6/8
      UNSAT; joint (14,7) accept and neighbors reject);
      target16 with fresh bounds x=15, y=8 (x15 SAT vs14/16 UNSAT; y8 SAT vs7/9
      UNSAT; joint (15,8) accept and neighbors reject);
      target17 with fresh bounds x=16, y=9 (x16 SAT vs15/17 UNSAT; y9 SAT vs8/10
      UNSAT; joint (16,9) accept and neighbors reject); target18 with fresh bounds
      x=17, y=10 (x17 SAT vs16/18 UNSAT; y10 SAT vs9/11 UNSAT; joint (17,10)
      accept and neighbors reject). These independently re-check that generalizing
      the encoder to include target12 did not alter target13-18 behaviour.
  4. Target24 idx7890 positive control: SAT model decoded to P/N24 and accepted by
     the tracked round28 verify_found.py.
  5. Tracked round25 a24 FOUND witness accepted at target24 under forced x/y
     projection and equals the tracked P,N sets.
  6. No target11 forced-projection positive witness is claimed: none is known and
     the full-run claim is UNSAT for all target11 instances. The satisfiability
     control is target24.
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
import hashlib
import importlib.util
import json
import os
import subprocess
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import encode  # noqa: E402
from pysat.card import CardEnc, EncType  # noqa: E402
from pysat.solvers import Cadical195  # noqa: E402

D38 = ROOT / "research/experiments/w37-drat-a12-round38-20261227"
D37 = ROOT / "research/experiments/w37-drat-a13-round37-20261227"
D36 = ROOT / "research/experiments/w37-drat-a14-round36-20261227"
D35 = ROOT / "research/experiments/w37-drat-a15-round35-20261227"
D34 = ROOT / "research/experiments/w37-drat-a16-round34-20261227"
D32 = ROOT / "research/experiments/w37-drat-a18-round32-20261227"
D33 = ROOT / "research/experiments/w37-drat-a17-round33-20261227"
D29 = ROOT / "research/experiments/w37-drat-a20-round29-20261227"
D31 = ROOT / "research/experiments/w37-drat-a19-round31-20261227"
D28A22 = ROOT / "research/experiments/w37-drat-a22-round28-20261227"
D27 = ROOT / "research/experiments/w37-lrat-a23-round27-20261227"
D25 = ROOT / "research/experiments/w37-partial-a23-round25-20261227"

# One representative tuple idx for each m=|C12| value (tracked round27 a23 ledger).
REP = {96: 16, 98: 8, 99: 3, 100: 1, 101: 4, 102: 56, 103: 0, 104: 60, 111: 632, 126: 9219}
TARGET = 11
X_BOUND = 10
Y_BOUND = 3
ALL_TARGETS = (11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 22, 23, 24)

out = {"round": 39, "task": "task-185", "target": TARGET,
       "bounds": {"x": X_BOUND, "y": Y_BOUND},
       "controls": [], "counts": {}, "elapsed_s": None}
t_start = time.time()


def add(kind, **kw):
    rec = {"kind": kind}
    rec.update(kw)
    out["controls"].append(rec)
    out["counts"][kind] = out["counts"].get(kind, 0) + 1
    return rec


def sha_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def fresh_mtotalizer(lits, bound, top_id):
    c = CardEnc.equals(lits=list(lits), bound=bound, top_id=top_id, encoding=EncType.mtotalizer)
    return [list(cl) for cl in c.clauses], c.nv


def cnf_bytes(clauses, nv):
    return ("p cnf %d %d\n" % (nv, len(clauses)) +
            "".join(" ".join(map(str, c)) + " 0\n" for c in clauses)).encode("ascii")


def solve_assumptions(clauses, assumptions):
    s = Cadical195(bootstrap_with=clauses)
    try:
        r = s.solve(assumptions=assumptions)
        model = s.get_model() if r else None
        return r is True, model
    finally:
        try:
            s.delete()
        except Exception:
            pass


def patterns(n, k):
    """Three deterministic k-subsets of range(n): first, last, strided spread."""
    assert 0 <= k <= n
    first = list(range(k))
    last = list(range(n - k, n))
    if k == 0:
        return [("first", first), ("last", last), ("spread", [])]
    step = max(1, n // k)
    spread = list(range(0, n, step))[:k]
    if len(set(spread)) != k:
        spread = list(range(k))
    assert len(set(first)) == len(set(last)) == len(set(spread)) == k
    return [("first", first), ("last", last), ("spread", spread)]


def units(lits, selected_positions):
    sel = set(selected_positions)
    return [v if i in sel else -v for i, v in enumerate(lits)]


# ---------------------------------------------------------------- 1. byte regressions
ref38 = load_module("encode_round38_ref", D38 / "encode.py")
ref37 = load_module("encode_round37_ref", D37 / "encode.py")
ref36 = load_module("encode_round36_ref", D36 / "encode.py")
ref35 = load_module("encode_round35_ref", D35 / "encode.py")
ref34 = load_module("encode_round34_ref", D34 / "encode.py")
ref27 = load_module("encode_round27_ref", D27 / "encode.py")
ref28 = load_module("encode_round28_ref", D28A22 / "encode.py")
ref29 = load_module("encode_round29_ref", D29 / "encode.py")
ref31 = load_module("encode_round31_ref", D31 / "encode.py")
ref32 = load_module("encode_round32_ref", D32 / "encode.py")
ref33 = load_module("encode_round33_ref", D33 / "encode.py")
REFS = {
    12: ("round38", ref38, D38 / "encode.py"),
    13: ("round37", ref37, D37 / "encode.py"),
    14: ("round36", ref36, D36 / "encode.py"),
    15: ("round35", ref35, D35 / "encode.py"),
    16: ("round34", ref34, D34 / "encode.py"),
    17: ("round33", ref33, D33 / "encode.py"),
    18: ("round32", ref32, D32 / "encode.py"),
    19: ("round31", ref31, D31 / "encode.py"),
    20: ("round29_corrected", ref29, D29 / "encode.py"),
    22: ("round28", ref28, D28A22 / "encode.py"),
    23: ("round27", ref27, D27 / "encode.py"),
    24: ("round27", ref27, D27 / "encode.py"),
}
META_KEYS = ("nv", "base_nv", "nclauses", "base_clauses", "card_x", "card_y",
             "c12_count", "xtop", "ystart", "crossers", "kind_counts")
REG_IDX = (0, 1, 100, 7890, 16806)
for idx in REG_IDX:
    for target in (12, 13, 14, 15, 16, 17, 18, 19, 20, 22, 23, 24):
        refname, refmod, refpath = REFS[target]
        cl, meta = encode.build_instance(target, idx, "mtotalizer")
        cl0, meta0 = refmod.build_instance(target, idx, "mtotalizer")
        b = cnf_bytes(cl, meta["nv"])
        b0 = cnf_bytes(cl0, meta0["nv"])
        same_meta = all(meta[k] == meta0[k] for k in META_KEYS)
        assert cl == cl0 and same_meta and b == b0, ("tracked regression", target, idx)
        # Every retained target12..24 instance is also byte-identical to the
        # tracked round38 encoder output (independent cross-check of the chain).
        if target >= 13:
            cl38, m38 = ref38.build_instance(target, idx, "mtotalizer")
            assert cl38 == cl and all(m38[k] == meta[k] for k in META_KEYS)
            assert cnf_bytes(cl38, m38["nv"]) == b, ("round38 cross-check", target, idx)
        add("regression_target%d_vs_tracked_%s" % (target, refname),
            target=target, idx=idx, reference=refname,
            reference_encode_sha256=sha_file(refpath),
            identical_clauses=True, identical_metadata=same_meta,
            byte_identical=True, cnf_bytes=len(b),
            cnf_sha256=hashlib.sha256(b).hexdigest(),
            nv=meta["nv"], nclauses=len(cl), m=meta["c12_count"],
            card_x=meta["card_x"], card_y=meta["card_y"],
            also_matches_tracked_round38=True,
            round38_encode_sha256=sha_file(D38 / "encode.py"))
print("byte regressions: target12 vs tracked round38; target13 vs tracked round37; target14 vs tracked round36; target15 vs tracked round35; target16 vs tracked round34; target17 vs tracked round33; target18 vs tracked round32; target19 vs tracked round31; target23/24 vs tracked round27, target22 vs tracked round28, target20 vs corrected tracked round29: identical DIMACS bytes on 5 samples each; all targets12..24 also cross-checked against tracked round38", flush=True)

# Diagnostic on the only tracked on-disk reference CNFs (round27 pilot layout).
fixture_diag = {}
for name, target, idx, rel in (
        ("a23_idx0_mtotalizer.cnf", 23, 0, "research/experiments/w37-lrat-a23-round27-20261227/a23_idx0_mtotalizer.cnf"),
        ("a24_idx7890_mtotalizer.cnf", 24, 7890, "research/experiments/w37-lrat-a23-round27-20261227/a24_idx7890_mtotalizer.cnf")):
    cl, meta = encode.build_instance(target, idx, "mtotalizer")
    b = cnf_bytes(cl, meta["nv"])
    p = ROOT / rel
    fb = p.read_bytes()
    firstdiff = next((i for i, (x, y) in enumerate(zip(b, fb)) if x != y), None)
    fixture_diag[name] = {
        "target": target, "idx": idx,
        "tracked_path": rel, "tracked_bytes": len(fb), "tracked_sha256": hashlib.sha256(fb).hexdigest(),
        "tracked_pilot_layout_nclauses": int(fb.split(b"\n", 1)[0].split()[-1]),
        "generated_bytes": len(b), "generated_sha256": hashlib.sha256(b).hexdigest(),
        "generated_nclauses": len(cl), "byte_identical": b == fb,
        "first_differing_byte": firstdiff,
        "note": "Tracked round27 on-disk CNFs are earlier pilot-layout files; the expected byte reference for target23/24 is the tracked round27 encode.py output, which matches exactly.",
    }
out["tracked_round27_on_disk_cnf_fixtures_diagnostic"] = fixture_diag
print("diagnostic only: tracked round27 on-disk CNFs are earlier pilot-layout files; target23/24 encoder-output byte regressions above are exact", flush=True)

# Independent reference x blocks: target11 bound10, target12 bound11, target13 bound12, target14 bound13, target15 bound14, target16 bound15, target17 bound16, target18 bound17 over 343 literals.
x_lits = list(range(1, 344))
fresh_x11, top11 = fresh_mtotalizer(x_lits, 10, 343)
fresh_x12, top12 = fresh_mtotalizer(x_lits, 11, 343)
fresh_x13, top13 = fresh_mtotalizer(x_lits, 12, 343)
fresh_x14, top14 = fresh_mtotalizer(x_lits, 13, 343)
fresh_x15, top15 = fresh_mtotalizer(x_lits, 14, 343)
fresh_x16, top16 = fresh_mtotalizer(x_lits, 15, 343)
fresh_x17, top17 = fresh_mtotalizer(x_lits, 16, 343)
fresh_x18, top18 = fresh_mtotalizer(x_lits, 17, 343)
assert top11 == top12 == top13 == top14 == top15 == top16 == top17 == top18 == 4035
assert len(fresh_x11) == len(fresh_x12) == len(fresh_x13) == len(fresh_x14) == len(fresh_x15) == len(fresh_x16) == len(fresh_x17) == len(fresh_x18) == 20705
XREF = {"11": fresh_x11, "12": fresh_x12, "13": fresh_x13, "14": fresh_x14, "15": fresh_x15, "16": fresh_x16, "17": fresh_x17, "18": fresh_x18}
for ta in sorted(XREF):
    for tb in sorted(XREF):
        if ta < tb:
            assert XREF[ta] != XREF[tb], "target%s and target%s x blocks must differ" % (ta, tb)
out["target11_x_block"] = {"bound": 10, "lits": 343, "top_id": 343, "top": top11,
                           "aux": top11 - 343, "clauses": len(fresh_x11)}
out["target12_regression_x_block"] = {"bound": 11, "lits": 343, "top_id": 343, "top": top12,
                           "aux": top12 - 343, "clauses": len(fresh_x12)}
out["target13_regression_x_block"] = {"bound": 12, "lits": 343, "top_id": 343, "top": top13,
                           "aux": top13 - 343, "clauses": len(fresh_x13)}
out["target14_x_block"] = {"bound": 13, "lits": 343, "top_id": 343, "top": top14,
                           "aux": top14 - 343, "clauses": len(fresh_x14)}
out["target15_x_block"] = {"bound": 14, "lits": 343, "top_id": 343, "top": top15,
                           "aux": top15 - 343, "clauses": len(fresh_x15)}
out["target16_x_block"] = {"bound": 15, "lits": 343, "top_id": 343, "top": top16,
                           "aux": top16 - 343, "clauses": len(fresh_x16)}
out["target17_x_block"] = {"bound": 16, "lits": 343, "top_id": 343, "top": top17,
                           "aux": top17 - 343, "clauses": len(fresh_x17)}
out["target18_regression_x_block"] = {"bound": 17, "lits": 343, "top_id": 343, "top": top18,
                                      "aux": top18 - 343, "clauses": len(fresh_x18)}
for ta in ("11", "12", "13", "14", "15", "16", "17", "18"):
    for tb in ("11", "12", "13", "14", "15", "16", "17", "18"):
        if ta < tb:
            out["target%s_x_block_differs_from_target%s" % (ta, tb)] = XREF[ta] != XREF[tb]
print("fresh x blocks: target11 bound10 aux=%d clauses=%d top=%d; target12 bound11 aux=%d clauses=%d top=%d; target13 bound12 aux=%d clauses=%d top=%d; target14 bound13 aux=%d clauses=%d top=%d; target15 bound14 aux=%d clauses=%d top=%d; target16 bound15 aux=%d clauses=%d top=%d; target17 bound16 aux=%d clauses=%d top=%d; target18 bound17 aux=%d clauses=%d top=%d; all 28 x-block pairs differ=%s" % (
    top11 - 343, len(fresh_x11), top11,
    top12 - 343, len(fresh_x12), top12,
    top13 - 343, len(fresh_x13), top13,
    top14 - 343, len(fresh_x14), top14, top15 - 343, len(fresh_x15), top15, top16 - 343, len(fresh_x16), top16,
    top17 - 343, len(fresh_x17), top17, top18 - 343, len(fresh_x18), top18,
    all(XREF[ta] != XREF[tb] for ta in XREF for tb in XREF if ta < tb)), flush=True)


def check_semantics(target, xbound, ybound, fresh_x, fresh_xtop, reg_kind):
    """Fresh-block literal equality and semantic cardinality checks across all ten m."""
    samples = []
    for m in sorted(REP):
        idx = REP[m]
        inst = {t: encode.build_instance(t, idx, "mtotalizer") for t in ALL_TARGETS}
        cl, meta = inst[target]
        assert meta["target"] == target and meta["idx"] == idx
        assert meta["crossers"] == encode.crossers_for_idx(idx)
        assert meta["c12_count"] == m == len(meta["C12"])
        assert len(meta["skew0"]) == 343 and len(meta["xvar"]) == 343
        assert [meta["xvar"][str(l)] for l in meta["skew0"]] == list(range(1, 344))
        bc = meta["base_clauses"]
        xa, xc = meta["card_x"]
        ya, yc = meta["card_y"]
        assert meta["xtop"] == fresh_xtop and xa == fresh_xtop - 343 and xc == len(fresh_x)
        assert meta["ystart"] == fresh_xtop + 1
        assert meta["base_nv"] == meta["xtop"] + m == meta["ystart"] + m - 1
        inst_x = cl[bc:bc + xc]
        inst_y = cl[bc + xc:bc + xc + yc]
        assert len(inst_x) == xc and len(inst_y) == yc and len(cl) == bc + xc + yc
        assert inst_x == fresh_x, (target, m, "x block differs from fresh bound%d mtotalizer" % xbound)
        assert all(1 <= abs(v) <= meta["xtop"] for c in inst_x for v in c)
        y_lits = [meta["yvar"][str(l)] for l in meta["C12"]]
        assert len(y_lits) == m and y_lits == list(range(meta["ystart"], meta["base_nv"] + 1))
        assert sorted(meta["yvar"].values()) == y_lits
        fresh_y, fresh_ytop = fresh_mtotalizer(y_lits, ybound, meta["base_nv"])
        assert inst_y == fresh_y, (target, m, "y block differs from fresh bound%d mtotalizer" % ybound)
        assert ya == fresh_ytop - meta["base_nv"] and meta["nv"] == fresh_ytop == meta["base_nv"] + ya
        assert all(meta["ystart"] <= abs(v) <= meta["nv"] for c in inst_y for v in c)

        # Semantic x block: count xbound SAT; xbound-1 and xbound+1 UNSAT.
        x_trials = []
        for k in (xbound, xbound - 1, xbound + 1):
            for pname, sel in patterns(343, k):
                sat, model = solve_assumptions(inst_x, units(x_lits, sel))
                ntrue = sum(1 for v in (model or []) if v > 0 and 1 <= v <= 343)
                want = (k == xbound)
                assert sat is want, (target, m, "x", k, pname, sat)
                if want:
                    assert ntrue == xbound, (target, m, "x model count", ntrue)
                x_trials.append({"requested_true": k, "pattern": pname, "sat": sat,
                                 "model_true_x_count": ntrue if sat else None})
        assert all(t["sat"] for t in x_trials if t["requested_true"] == xbound)
        assert all(not t["sat"] for t in x_trials if t["requested_true"] in (xbound - 1, xbound + 1))

        # Semantic y block: count ybound SAT; ybound-1 and ybound+1 UNSAT.
        y_trials = []
        yset = set(y_lits)
        for k in (ybound, ybound - 1, ybound + 1):
            for pname, sel in patterns(m, k):
                sat, model = solve_assumptions(inst_y, units(y_lits, sel))
                ntrue = sum(1 for v in (model or []) if v > 0 and v in yset)
                want = (k == ybound)
                assert sat is want, (target, m, "y", k, pname, sat)
                if want:
                    assert ntrue == ybound, (target, m, "y model count", ntrue)
                y_trials.append({"requested_true": k, "pattern": pname, "sat": sat,
                                 "model_true_y_count": ntrue if sat else None})
        assert all(t["sat"] for t in y_trials if t["requested_true"] == ybound)
        assert all(not t["sat"] for t in y_trials if t["requested_true"] in (ybound - 1, ybound + 1))

        # Semantic joint x+y cardinality blocks.
        joint_clauses = inst_x + inst_y
        joint_trials = []
        for (kx, ky, want) in ((xbound, ybound, True),
                               (xbound - 1, ybound, False), (xbound + 1, ybound, False),
                               (xbound, ybound - 1, False), (xbound, ybound + 1, False)):
            for pname, sx, sy in (("first", patterns(343, kx)[0][1], patterns(m, ky)[0][1]),
                                  ("spread", patterns(343, kx)[2][1], patterns(m, ky)[2][1])):
                sat, model = solve_assumptions(joint_clauses, units(x_lits, sx) + units(y_lits, sy))
                ntx = sum(1 for v in (model or []) if v > 0 and 1 <= v <= 343)
                nty = sum(1 for v in (model or []) if v > 0 and v in yset)
                assert sat is want, (target, m, "joint", kx, ky, pname, sat)
                if want:
                    assert (ntx, nty) == (xbound, ybound), (target, m, "joint model counts", ntx, nty)
                joint_trials.append({"requested_x": kx, "requested_y": ky, "pattern": pname,
                                     "sat": sat, "model_true_x_count": ntx if sat else None,
                                     "model_true_y_count": nty if sat else None})

        # Base clauses A,C,D are target-independent; cardinality blocks depend on target.
        base = cl[:bc]
        assert bc == meta["base_clauses"] > 0 and bc < len(cl)
        for t in ALL_TARGETS:
            if t == target:
                continue
            clt, metat = inst[t]
            bct = metat["base_clauses"]
            assert bct == bc, (target, m, t, "base clause count differs")
            assert clt[:bc] == base, (target, m, t, "base clauses differ")
            assert metat["c12_count"] == m and metat["crossers"] == meta["crossers"]
            assert metat["base_nv"] == metat["xtop"] + m == meta["base_nv"]
            assert metat["ystart"] == meta["ystart"]
        differing = {}
        for t in ALL_TARGETS:
            if t == target:
                continue
            clt, metat = inst[t]
            bct = metat["base_clauses"]
            xt = clt[bct:bct + metat["card_x"][1]]
            yt = clt[bct + metat["card_x"][1]:bct + metat["card_x"][1] + metat["card_y"][1]]
            differing[str(t)] = {"x_block_differs": inst_x != xt, "y_block_differs": inst_y != yt}
        for t, d in differing.items():
            assert d["x_block_differs"] and d["y_block_differs"], (target, m, t, d)

        rec = {"m": m, "idx": idx, "target": target, "crossers": meta["crossers"],
               "nv": meta["nv"], "base_nv": meta["base_nv"],
               "nclauses": len(cl), "base_clauses": bc,
               "x_aux": xa, "x_clauses": xc, "y_aux": ya, "y_clauses": yc,
               "x_bound": xbound, "y_bound": ybound,
               "x_block_matches_fresh_mtotalizer": True,
               "y_block_matches_fresh_mtotalizer": True,
               "base_identical_all_targets": True,
               "x_y_blocks_differ_from_targets": differing,
               "x_semantics": {"bound": xbound, "accepted_counts": [xbound],
                               "rejected_counts": [xbound - 1, xbound + 1],
                               "patterns_per_count": 3,
                               "status_by_requested_count": {str(xbound): "SAT",
                                                               str(xbound - 1): "UNSAT",
                                                               str(xbound + 1): "UNSAT"},
                               "trials": x_trials},
               "y_semantics": {"bound": ybound, "accepted_counts": [ybound],
                               "rejected_counts": [ybound - 1, ybound + 1],
                               "patterns_per_count": 3,
                               "status_by_requested_count": {str(ybound): "SAT",
                                                               str(ybound - 1): "UNSAT",
                                                               str(ybound + 1): "UNSAT"},
                               "trials": y_trials},
               "joint_cardinality_semantics": {"accepted_pairs": [[xbound, ybound]],
                                               "rejected_pairs": [[xbound - 1, ybound], [xbound + 1, ybound],
                                                                  [xbound, ybound - 1], [xbound, ybound + 1]],
                                               "trials": joint_trials}}
        samples.append(rec)
        kind = "target%d_semantic_m" % target if target == TARGET else reg_kind
        add(kind, m=m, idx=idx, x_bound=xbound, y_bound=ybound,
            x_accepted_count=xbound, x_rejected_counts=[xbound - 1, xbound + 1],
            y_accepted_count=ybound, y_rejected_counts=[ybound - 1, ybound + 1],
            x_trials=len(x_trials), y_trials=len(y_trials), joint_trials=len(joint_trials),
            x_sat_by_count={str(k): all(t["sat"] for t in x_trials if t["requested_true"] == k)
                            for k in (xbound, xbound - 1, xbound + 1)},
            y_sat_by_count={str(k): all(t["sat"] for t in y_trials if t["requested_true"] == k)
                            for k in (ybound, ybound - 1, ybound + 1)})
        print("target%d m=%3d idx=%5d nv=%d clauses=%d base=%d x(%d,%d) y(%d,%d) "
              "x:%d SAT/%d,%d UNSAT y:%d SAT/%d,%d UNSAT joint OK" % (
                  target, m, idx, meta["nv"], len(cl), bc, xa, xc, ya, yc,
                  xbound, xbound - 1, xbound + 1, ybound, ybound - 1, ybound + 1), flush=True)
    assert len(samples) == 10 and sorted(s["m"] for s in samples) == [96, 98, 99, 100, 101, 102, 103, 104, 111, 126]
    return samples


# ---------------------------------------------------------------- 2. target11 semantic checks (main)
samples11 = check_semantics(11, 10, 3, fresh_x11, top11, None)
out["m_samples"] = samples11

# ---------------------------------------------------------------- 2a. target12 regression semantic checks
samples12 = check_semantics(12, 11, 4, fresh_x12, top12, "target12_regression_semantic_m")
out["target12_regression_samples"] = samples12

# ---------------------------------------------------------------- 2b. target13 regression semantic checks
samples13 = check_semantics(13, 12, 5, fresh_x13, top13, "target13_regression_semantic_m")
out["target13_regression_samples"] = samples13

# ---------------------------------------------------------------- 2b. target14 regression semantic checks
samples14 = check_semantics(14, 13, 6, fresh_x14, top14, "target14_regression_semantic_m")
out["target14_regression_samples"] = samples14

# ---------------------------------------------------------------- 2b. target15 regression semantic checks
samples15 = check_semantics(15, 14, 7, fresh_x15, top15, "target15_regression_semantic_m")
out["target15_regression_samples"] = samples15

# ---------------------------------------------------------------- 2c. target16 regression semantic checks
samples16 = check_semantics(16, 15, 8, fresh_x16, top16, "target16_regression_semantic_m")
out["target16_regression_samples"] = samples16

# ---------------------------------------------------------------- 2d. target17 regression semantic checks
samples17 = check_semantics(17, 16, 9, fresh_x17, top17, "target17_regression_semantic_m")
out["target17_regression_samples"] = samples17

# ---------------------------------------------------------------- 2e. target18 regression semantic checks
samples18 = check_semantics(18, 17, 10, fresh_x18, top18, "target18_regression_semantic_m")
out["target18_regression_samples"] = samples18

# ---------------------------------------------------------------- 4. a24 positive control
cl24, meta24 = encode.build_instance(24, 7890, "mtotalizer")
assert meta24["c12_count"] == 101 and meta24["target"] == 24
print("a24 control idx7890 m", meta24["c12_count"], "nv", meta24["nv"], "clauses", len(cl24), flush=True)
t = time.time()
s24 = Cadical195(bootstrap_with=cl24)
r = s24.solve()
dt = time.time() - t
stats = s24.accum_stats()
model = s24.get_model()
s24.delete()
assert r is True, "a24 positive control must be SAT"
P, N = encode.decode_model(model, meta24)
assert len(P) == len(N) == 24 and not (set(P) & set(N))
print("a24 solve", r, "wall", round(dt, 4), "stats", stats, flush=True)
print("P", P, flush=True)
print("N", N, flush=True)
verify_input = {"idx": 7890, "crossers": meta24["crossers"], "P": P, "N": N}
inp_path = HERE / "control_a24_idx7890_verify_input.json"
inp_path.write_text(json.dumps(verify_input, separators=(",", ":")) + "\n")
(HERE / "control_a24_idx7890_decoded.json").write_text(json.dumps(
    {"idx": 7890, "crossers": meta24["crossers"], "P": P, "N": N, "wall_s": round(dt, 4),
     "stats": stats, "nv": meta24["nv"], "nclauses": len(cl24)}, indent=1) + "\n")
env = dict(os.environ)
env["PYTHONDONTWRITEBYTECODE"] = "1"
# The tracked verifier's common.py expects the quotient modules on sys.path when
# run from its tracked location.
_pp = [str(ROOT / "research/experiments/w37-quotient-exact-20261206"),
       str(ROOT / "research/experiments/w37-quotient-exact-20261207")]
if env.get("PYTHONPATH"):
    _pp.append(env["PYTHONPATH"])
env["PYTHONPATH"] = os.pathsep.join(_pp)
vr = subprocess.run([sys.executable, "-B", str(D28A22 / "verify_found.py"), str(inp_path)],
                    capture_output=True, text=True, env=env, cwd=str(ROOT))
(HERE / "control_verify.log").write_text(vr.stdout + vr.stderr)
assert vr.returncode == 0 and "VERIFIED {" in vr.stdout and "checked 1 FOUND certificate(s)" in vr.stdout, (
    vr.returncode, vr.stdout, vr.stderr)
add("a24_positive_sat", idx=7890, sat=True, wall_s=round(dt, 4), stats=stats,
    nv=meta24["nv"], nclauses=len(cl24), P=P, N=N,
    decoded_valid_by_tracked_verify_found=True,
    tracked_verifier=str((D28A22 / "verify_found.py").relative_to(ROOT)).replace("\\", "/"),
    tracked_verifier_sha256=sha_file(D28A22 / "verify_found.py"))
print("a24 decoded model accepted by tracked verify_found.py; P/N sizes", len(P), len(N), flush=True)

# Tracked round25 a24 FOUND witness accepted under forced x/y projection.
found = json.loads((D25 / "control24_progress.tsv.FOUND.json").read_text())
Pset = set(found["P"])
Nset = set(found["N"])
assert len(Pset) == len(Nset) == 24
assumps = []
for k, v in meta24["xvar"].items():
    assumps.append(v if int(k) in Pset else -v)
for k, v in meta24["yvar"].items():
    assumps.append(v if int(k) in Nset else -v)
ss = Cadical195(bootstrap_with=cl24)
rr = ss.solve(assumptions=assumps)
mm = ss.get_model() if rr else None
ss.delete()
assert rr is True
Pr, Nr = encode.decode_model(mm, meta24)
assert set(Pr) == Pset and set(Nr) == Nset
add("tracked_round25_a24_forced_projection", sat=True, projected_equals_tracked=True,
    P=Pr, N=Nr)
print("tracked round25 a24 FOUND witness accepted under forced x/y projection; equals tracked sets", flush=True)

out["target11_forced_projection"] = {
    "available": False,
    "reason": "No a11 SAT witness is known or expected; all 16807 target11 instances are the UNSAT claim. The satisfiability positive control is target24 idx7890.",
}
out["elapsed_s"] = round(time.time() - t_start, 2)
out["checks"] = len(out["controls"])
out["ok"] = True
(HERE / "control_audit.json").write_text(json.dumps(out, indent=1) + "\n")
print("CONTROL AUDIT OK", out["checks"], "checks elapsed", out["elapsed_s"], "s", flush=True)
