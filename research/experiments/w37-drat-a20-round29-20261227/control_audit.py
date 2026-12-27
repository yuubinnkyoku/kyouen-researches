#!/usr/bin/env python3
"""Round29 controls: target20 generalized encoder, target23 regression, a24 positive control.

All writes stay in scratch/drat-a20-round29. Bytecode writing is disabled so
imports of tracked read-only modules do not create tracked __pycache__ files.

Checks
  1. target23 (and target24) clauses + metadata are byte-identical to the tracked
     round27 encoder on samples 0,1,100,7890,16806; target22 is byte-identical to
     the tracked round28 encoder on the same samples.
  2. target20 CNF across all ten m=|C12| values (representative tuple per m):
     - x block equals a fresh CardEnc.equals(bound=19) mtotalizer and y block equals
       a fresh CardEnc.equals(bound=12) mtotalizer on the actual tuple variables;
     - semantic: on the extracted x block, x-count 19 is SAT and 18/20 are UNSAT
       (three different selections per count); on the extracted y block, y-count
       12 is SAT and 11/13 are UNSAT; on the joint x+y cardinality blocks the pair
       (19,12) is SAT while (18,12),(20,12),(19,11),(19,13) are UNSAT;
     - base clauses A,C,D are target-independent and identical across
       target 20/22/23/24 for the same tuple, while cardinality blocks differ.
  3. target24 idx7890 positive control: SAT, model decoded, written for the tracked
     verify_found.py; tracked round25 a24 FOUND witness is accepted under the
     target24 encoder with forced x/y projection equal to the tracked sets.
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

D27 = ROOT / "research/experiments/w37-lrat-a23-round27-20261227"
D28A22 = ROOT / "research/experiments/w37-drat-a22-round28-20261227"
D25 = ROOT / "research/experiments/w37-partial-a23-round25-20261227"

# One representative tuple idx for each m=|C12| value (tracked round27 a23 ledger).
REP = {96: 16, 98: 8, 99: 3, 100: 1, 101: 4, 102: 56, 103: 0, 104: 60, 111: 632, 126: 9219}

out = {"round": 29, "task": "task-134", "target": 20, "bounds": {"x": 19, "y": 12},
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


# ---------------------------------------------------------------- 1. regressions
ref27 = load_module("encode_round27_ref", D27 / "encode.py")
ref28 = load_module("encode_round28_ref", D28A22 / "encode.py")
META_KEYS = ("nv", "base_nv", "nclauses", "base_clauses", "card_x", "card_y",
             "c12_count", "xtop", "ystart", "crossers", "kind_counts")
for idx in (0, 1, 100, 7890, 16806):
    for target in (23, 24):
        cl, meta = encode.build_instance(target, idx, "mtotalizer")
        cl0, meta0 = ref27.build_instance(target, idx, "mtotalizer")
        same = cl == cl0 and all(meta[k] == meta0[k] for k in META_KEYS)
        assert same, ("round27 regression", target, idx)
        add("round27_regression", target=target, idx=idx,
            identical_clauses_and_metadata=True, nv=meta["nv"], nclauses=len(cl),
            m=meta["c12_count"], card_x=meta["card_x"], card_y=meta["card_y"])
    cl, meta = encode.build_instance(22, idx, "mtotalizer")
    cl0, meta0 = ref28.build_instance(22, idx, "mtotalizer")
    same = cl == cl0 and all(meta[k] == meta0[k] for k in META_KEYS)
    assert same, ("round28 regression", idx)
    add("round28_target22_regression", target=22, idx=idx,
        identical_clauses_and_metadata=True, nv=meta["nv"], nclauses=len(cl),
        m=meta["c12_count"], card_x=meta["card_x"], card_y=meta["card_y"])
print("regressions: target23/24 vs tracked round27 and target22 vs tracked round28 identical on 5 samples", flush=True)

# Fresh independent reference cardinality blocks for target20.
x_lits = list(range(1, 344))
fresh_x, fresh_xtop = fresh_mtotalizer(x_lits, 19, 343)
xcl = len(fresh_x)
xaux = fresh_xtop - 343
out["target20_x_block"] = {"bound": 19, "lits": 343, "top_id": 343, "top": fresh_xtop,
                           "aux": xaux, "clauses": xcl}
assert fresh_xtop == 343 + xaux

# ---------------------------------------------------------------- 2. target20 semantic checks
samples = []
for m in sorted(REP):
    idx = REP[m]
    inst = {}
    for t in (20, 22, 23, 24):
        inst[t] = encode.build_instance(t, idx, "mtotalizer")
    cl20, meta20 = inst[20]
    assert meta20["target"] == 20 and meta20["idx"] == idx
    assert meta20["crossers"] == encode.crossers_for_idx(idx)
    assert meta20["c12_count"] == m == len(meta20["C12"])
    assert len(meta20["skew0"]) == 343 and len(meta20["xvar"]) == 343
    assert [meta20["xvar"][str(l)] for l in meta20["skew0"]] == list(range(1, 344))
    bc = meta20["base_clauses"]
    xa, xc = meta20["card_x"]
    ya, yc = meta20["card_y"]
    assert xa == xaux and xc == xcl and meta20["xtop"] == fresh_xtop
    assert meta20["ystart"] == meta20["xtop"] + 1
    assert meta20["base_nv"] == meta20["xtop"] + m == meta20["ystart"] + m - 1
    inst_x = cl20[bc:bc + xc]
    inst_y = cl20[bc + xc:bc + xc + yc]
    assert len(inst_x) == xc and len(inst_y) == yc and len(cl20) == bc + xc + yc
    assert inst_x == fresh_x, (m, "x block differs from fresh bound19 mtotalizer")
    # x block only talks about x vars 1..343 and its own auxiliaries 344..xtop.
    assert all(1 <= abs(v) <= meta20["xtop"] for c in inst_x for v in c)
    # y block uses actual tuple y variables in sorted C12 order, bound12 fresh top base_nv.
    y_lits = [meta20["yvar"][str(l)] for l in meta20["C12"]]
    assert len(y_lits) == m and y_lits == list(range(meta20["ystart"], meta20["base_nv"] + 1))
    assert sorted(meta20["yvar"].values()) == y_lits
    fresh_y, fresh_ytop = fresh_mtotalizer(y_lits, 12, meta20["base_nv"])
    assert inst_y == fresh_y, (m, "y block differs from fresh bound12 mtotalizer")
    assert ya == fresh_ytop - meta20["base_nv"] and meta20["nv"] == fresh_ytop == meta20["base_nv"] + ya
    assert all(meta20["ystart"] <= abs(v) <= meta20["nv"] for c in inst_y for v in c)

    # Semantic x block: count 19 SAT; counts 18 and 20 UNSAT, three selections each.
    x_trials = []
    for k in (19, 18, 20):
        for pname, sel in patterns(343, k):
            sat, model = solve_assumptions(inst_x, units(x_lits, sel))
            ntrue = sum(1 for v in (model or []) if v > 0 and 1 <= v <= 343)
            want = (k == 19)
            assert sat is want, (m, "x", k, pname, sat)
            if want:
                assert ntrue == 19, (m, "x model count", ntrue)
            x_trials.append({"requested_true": k, "pattern": pname, "sat": sat,
                             "model_true_x_count": ntrue if sat else None})
    assert all(t["sat"] for t in x_trials if t["requested_true"] == 19)
    assert all(not t["sat"] for t in x_trials if t["requested_true"] in (18, 20))

    # Semantic y block: count 12 SAT; counts 11 and 13 UNSAT, three selections each.
    y_trials = []
    for k in (12, 11, 13):
        for pname, sel in patterns(m, k):
            sat, model = solve_assumptions(inst_y, units(y_lits, sel))
            ntrue = sum(1 for v in (model or []) if v > 0 and v in set(y_lits))
            want = (k == 12)
            assert sat is want, (m, "y", k, pname, sat)
            if want:
                assert ntrue == 12, (m, "y model count", ntrue)
            y_trials.append({"requested_true": k, "pattern": pname, "sat": sat,
                             "model_true_y_count": ntrue if sat else None})
    assert all(t["sat"] for t in y_trials if t["requested_true"] == 12)
    assert all(not t["sat"] for t in y_trials if t["requested_true"] in (11, 13))

    # Semantic joint x+y cardinality blocks.
    joint_clauses = inst_x + inst_y
    joint_trials = []
    for (kx, ky, want) in ((19, 12, True), (18, 12, False), (20, 12, False),
                           (19, 11, False), (19, 13, False)):
        for pname, sx, sy in (("first", patterns(343, kx)[0][1], patterns(m, ky)[0][1]),
                              ("spread", patterns(343, kx)[2][1], patterns(m, ky)[2][1])):
            sat, model = solve_assumptions(joint_clauses, units(x_lits, sx) + units(y_lits, sy))
            ntx = sum(1 for v in (model or []) if v > 0 and 1 <= v <= 343)
            nty = sum(1 for v in (model or []) if v > 0 and v in set(y_lits))
            assert sat is want, (m, "joint", kx, ky, pname, sat)
            if want:
                assert (ntx, nty) == (19, 12), (m, "joint model counts", ntx, nty)
            joint_trials.append({"requested_x": kx, "requested_y": ky, "pattern": pname,
                                 "sat": sat, "model_true_x_count": ntx if sat else None,
                                 "model_true_y_count": nty if sat else None})

    # Base clauses A,C,D are target-independent; cardinality blocks depend on target.
    base20 = cl20[:bc]
    assert bc == meta20["base_clauses"] > 0 and bc < len(cl20)
    for t in (22, 23, 24):
        clt, metat = inst[t]
        bct = metat["base_clauses"]
        assert bct == bc, (m, t, "base clause count differs")
        assert clt[:bc] == base20, (m, t, "base clauses differ")
        assert metat["c12_count"] == m and metat["crossers"] == meta20["crossers"]
        assert metat["base_nv"] == metat["xtop"] + m == meta20["base_nv"]
    # Target20 x/y blocks differ from target23 blocks at the same tuple.
    cl23, meta23 = inst[23]
    bc23 = meta23["base_clauses"]
    x23 = cl23[bc23:bc23 + meta23["card_x"][1]]
    y23 = cl23[bc23 + meta23["card_x"][1]:bc23 + meta23["card_x"][1] + meta23["card_y"][1]]
    assert inst_x != x23 and inst_y != y23, m

    rec = {"m": m, "idx": idx, "target": 20, "crossers": meta20["crossers"],
           "nv": meta20["nv"], "base_nv": meta20["base_nv"],
           "nclauses": len(cl20), "base_clauses": bc,
           "x_aux": xa, "x_clauses": xc, "y_aux": ya, "y_clauses": yc,
           "x_bound": 19, "y_bound": 12,
           "x_block_matches_fresh_mtotalizer_bound19": True,
           "y_block_matches_fresh_mtotalizer_bound12": True,
           "base_identical_target20_22_23_24": True,
           "x_y_blocks_differ_from_target23": True,
           "x_semantics": {"bound": 19, "accepted_counts": [19], "rejected_counts": [18, 20],
                           "patterns_per_count": 3,
                           "status_by_requested_count": {"19": "SAT", "18": "UNSAT", "20": "UNSAT"},
                           "trials": x_trials},
           "y_semantics": {"bound": 12, "accepted_counts": [12], "rejected_counts": [11, 13],
                           "patterns_per_count": 3,
                           "status_by_requested_count": {"12": "SAT", "11": "UNSAT", "13": "UNSAT"},
                           "trials": y_trials},
           "joint_cardinality_semantics": {"accepted_pairs": [[19, 12]],
                                           "rejected_pairs": [[18, 12], [20, 12], [19, 11], [19, 13]],
                                           "trials": joint_trials}}
    samples.append(rec)
    add("target20_semantic_m", m=m, idx=idx, x_bound=19, y_bound=12,
        x_accepted_count=19, x_rejected_counts=[18, 20],
        y_accepted_count=12, y_rejected_counts=[11, 13],
        x_trials=len(x_trials), y_trials=len(y_trials), joint_trials=len(joint_trials),
        x_sat_by_count={str(k): all(t["sat"] for t in x_trials if t["requested_true"] == k) for k in (19, 18, 20)},
        y_sat_by_count={str(k): all(t["sat"] for t in y_trials if t["requested_true"] == k) for k in (12, 11, 13)})
    print("target20 m=%3d idx=%5d nv=%d clauses=%d base=%d x(%d,%d) y(%d,%d) "
          "x:19 SAT/18,20 UNSAT y:12 SAT/11,13 UNSAT joint OK" % (
              m, idx, meta20["nv"], len(cl20), bc, xa, xc, ya, yc), flush=True)
out["m_samples"] = samples
assert len(samples) == 10 and sorted(s["m"] for s in samples) == [96, 98, 99, 100, 101, 102, 103, 104, 111, 126]

# ---------------------------------------------------------------- 3. a24 positive control
cl24, meta24 = encode.build_instance(24, 7890, "mtotalizer")
assert meta24["c12_count"] == 101 and meta24["target"] == 24
print("a24 control m", meta24["c12_count"], "nv", meta24["nv"], "clauses", len(cl24), flush=True)
t = time.time()
s24 = Cadical195(bootstrap_with=cl24)
r = s24.solve()
dt = time.time() - t
stats = s24.accum_stats()
model = s24.get_model()
s24.delete()
assert r is True, "a24 positive control must be SAT"
P, N = encode.decode_model(model, meta24)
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
# it is run from its tracked (rather than scratch) location.
_pp = [str(ROOT / "research/experiments/w37-quotient-exact-20261206"),
       str(ROOT / "research/experiments/w37-quotient-exact-20261207")]
if env.get("PYTHONPATH"):
    _pp.append(env["PYTHONPATH"])
env["PYTHONPATH"] = os.pathsep.join(_pp)
vr = subprocess.run([sys.executable, str(D28A22 / "verify_found.py"), str(inp_path)],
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
add("target23_regression_samples", samples=[0, 1, 100, 7890, 16806],
    identical_to_tracked_round27=True)
add("target24_regression_samples", samples=[0, 1, 100, 7890, 16806],
    identical_to_tracked_round27=True)
add("target22_regression_samples", samples=[0, 1, 100, 7890, 16806],
    identical_to_tracked_round28=True)

# Tracked round25 a24 FOUND witness accepted under forced x/y projection.
found = json.loads((D25 / "control24_progress.tsv.FOUND.json").read_text())
Pset = set(found["P"])
Nset = set(found["N"])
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

out["elapsed_s"] = round(time.time() - t_start, 2)
out["checks"] = len(out["controls"])
out["ok"] = True
(HERE / "control_audit.json").write_text(json.dumps(out, indent=1) + "\n")
print("CONTROL AUDIT OK", out["checks"], "checks elapsed", out["elapsed_s"], "s")
