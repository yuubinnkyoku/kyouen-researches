#!/usr/bin/env python3
"""Round32 controls for the target a=18 direct-selection encoder.

All writes stay in scratch/drat-a18-round32. Bytecode writing is disabled so
read-only imports of tracked modules do not create tracked __pycache__ files.

Checks
  1. Exact DIMACS-byte regressions on idx 0,1,100,7890,16806:
       target23 and target24 vs tracked round27 encoder;
       target22 vs tracked round28 encoder;
       target20 vs corrected tracked round29 encoder;
       target19 vs tracked round31 encoder.
     The two tracked round27 on-disk CNF fixtures are earlier pilot-layout files
     and are compared diagnostically only, not used as byte references.
  2. Target18 CNF across all ten m=|C12| values (one representative tuple per m):
       - x block equals fresh CardEnc.equals(bound=17) mtotalizer on literals 1..343;
       - y block equals fresh CardEnc.equals(bound=10) mtotalizer on actual tuple y vars;
       - x-count semantics: 17 SAT, 16 and 18 UNSAT (three selections each);
       - y-count semantics: 10 SAT, 9 and 11 UNSAT (three selections each);
       - joint cardinality blocks accept only (17,10) among
         (17,10) and rejecting neighbors (16,10),(18,10),(17,9),(17,11);
       - base clauses A,C,D identical across targets 18/19/20/22/23/24; cardinality
         blocks differ from target19, target20 and target23.
  3. Target24 idx7890 positive control: SAT model decoded to P/N24 and accepted by
     the tracked round28 verify_found.py.
  4. Tracked round25 a24 FOUND witness accepted at target24 under forced x/y
     projection and equals the tracked P,N sets.
  5. No target18 forced-projection positive witness is claimed: none is known and
     the full-run claim is UNSAT for all target18 instances. The satisfiability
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

D29 = ROOT / "research/experiments/w37-drat-a20-round29-20261227"
D31 = ROOT / "research/experiments/w37-drat-a19-round31-20261227"
D28A22 = ROOT / "research/experiments/w37-drat-a22-round28-20261227"
D27 = ROOT / "research/experiments/w37-lrat-a23-round27-20261227"
D25 = ROOT / "research/experiments/w37-partial-a23-round25-20261227"

# One representative tuple idx for each m=|C12| value (tracked round27 a23 ledger).
REP = {96: 16, 98: 8, 99: 3, 100: 1, 101: 4, 102: 56, 103: 0, 104: 60, 111: 632, 126: 9219}
TARGET = 18
X_BOUND = 17
Y_BOUND = 10

out = {"round": 32, "task": "task-153", "target": TARGET,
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
ref27 = load_module("encode_round27_ref", D27 / "encode.py")
ref28 = load_module("encode_round28_ref", D28A22 / "encode.py")
ref29 = load_module("encode_round29_ref", D29 / "encode.py")
ref31 = load_module("encode_round31_ref", D31 / "encode.py")
REFS = {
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
    for target in (19, 20, 22, 23, 24):
        refname, refmod, refpath = REFS[target]
        cl, meta = encode.build_instance(target, idx, "mtotalizer")
        cl0, meta0 = refmod.build_instance(target, idx, "mtotalizer")
        b = cnf_bytes(cl, meta["nv"])
        b0 = cnf_bytes(cl0, meta0["nv"])
        same_meta = all(meta[k] == meta0[k] for k in META_KEYS)
        assert cl == cl0 and same_meta and b == b0, ("tracked regression", target, idx)
        add("regression_target%d_vs_tracked_%s" % (target, refname),
            target=target, idx=idx, reference=refname,
            reference_encode_sha256=sha_file(refpath),
            identical_clauses=True, identical_metadata=same_meta,
            byte_identical=True, cnf_bytes=len(b),
            cnf_sha256=hashlib.sha256(b).hexdigest(),
            nv=meta["nv"], nclauses=len(cl), m=meta["c12_count"],
            card_x=meta["card_x"], card_y=meta["card_y"])
print("byte regressions: target19 vs tracked round31; target23/24 vs tracked round27, target22 vs tracked round28, target20 vs corrected tracked round29: identical DIMACS bytes on 5 samples each", flush=True)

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

# Independent reference x block for target18: exact bound a-1=17 over 343 literals.
x_lits = list(range(1, 344))
fresh_x, fresh_xtop = fresh_mtotalizer(x_lits, X_BOUND, 343)
xcl = len(fresh_x)
xaux = fresh_xtop - 343
assert len(x_lits) == 343 and fresh_xtop == 343 + xaux
assert X_BOUND == 17 and xaux == 3692 and xcl == 20705 and fresh_xtop == 4035
out["target18_x_block"] = {"bound": X_BOUND, "lits": 343, "top_id": 343,
                           "top": fresh_xtop, "aux": xaux, "clauses": xcl}
print("fresh target18 x block bound=%d aux=%d clauses=%d top=%d" % (
    X_BOUND, xaux, xcl, fresh_xtop), flush=True)

# ---------------------------------------------------------------- 2. target18 semantic checks
samples = []
for m in sorted(REP):
    idx = REP[m]
    inst = {t: encode.build_instance(t, idx, "mtotalizer") for t in (18, 19, 20, 22, 23, 24)}
    cl18, meta18 = inst[18]
    assert meta18["target"] == 18 and meta18["idx"] == idx
    assert meta18["crossers"] == encode.crossers_for_idx(idx)
    assert meta18["c12_count"] == m == len(meta18["C12"])
    assert len(meta18["skew0"]) == 343 and len(meta18["xvar"]) == 343
    assert [meta18["xvar"][str(l)] for l in meta18["skew0"]] == list(range(1, 344))
    bc = meta18["base_clauses"]
    xa, xc = meta18["card_x"]
    ya, yc = meta18["card_y"]
    assert xa == xaux and xc == xcl and meta18["xtop"] == fresh_xtop
    assert meta18["ystart"] == meta18["xtop"] + 1
    assert meta18["base_nv"] == meta18["xtop"] + m == meta18["ystart"] + m - 1
    inst_x = cl18[bc:bc + xc]
    inst_y = cl18[bc + xc:bc + xc + yc]
    assert len(inst_x) == xc and len(inst_y) == yc and len(cl18) == bc + xc + yc
    assert inst_x == fresh_x, (m, "x block differs from fresh bound17 mtotalizer")
    # x block only talks about x vars 1..343 and its own auxiliaries 344..xtop.
    assert all(1 <= abs(v) <= meta18["xtop"] for c in inst_x for v in c)
    # y block uses actual tuple y variables in sorted C12 order, bound10 fresh top base_nv.
    y_lits = [meta18["yvar"][str(l)] for l in meta18["C12"]]
    assert len(y_lits) == m and y_lits == list(range(meta18["ystart"], meta18["base_nv"] + 1))
    assert sorted(meta18["yvar"].values()) == y_lits
    fresh_y, fresh_ytop = fresh_mtotalizer(y_lits, Y_BOUND, meta18["base_nv"])
    assert inst_y == fresh_y, (m, "y block differs from fresh bound10 mtotalizer")
    assert ya == fresh_ytop - meta18["base_nv"] and meta18["nv"] == fresh_ytop == meta18["base_nv"] + ya
    assert all(meta18["ystart"] <= abs(v) <= meta18["nv"] for c in inst_y for v in c)

    # Semantic x block: count 17 SAT; counts 16 and 18 UNSAT, three selections each.
    x_trials = []
    for k in (17, 16, 18):
        for pname, sel in patterns(343, k):
            sat, model = solve_assumptions(inst_x, units(x_lits, sel))
            ntrue = sum(1 for v in (model or []) if v > 0 and 1 <= v <= 343)
            want = (k == 17)
            assert sat is want, (m, "x", k, pname, sat)
            if want:
                assert ntrue == 17, (m, "x model count", ntrue)
            x_trials.append({"requested_true": k, "pattern": pname, "sat": sat,
                             "model_true_x_count": ntrue if sat else None})
    assert all(t["sat"] for t in x_trials if t["requested_true"] == 17)
    assert all(not t["sat"] for t in x_trials if t["requested_true"] in (16, 18))

    # Semantic y block: count 10 SAT; counts 9 and 11 UNSAT, three selections each.
    y_trials = []
    yset = set(y_lits)
    for k in (10, 9, 11):
        for pname, sel in patterns(m, k):
            sat, model = solve_assumptions(inst_y, units(y_lits, sel))
            ntrue = sum(1 for v in (model or []) if v > 0 and v in yset)
            want = (k == 10)
            assert sat is want, (m, "y", k, pname, sat)
            if want:
                assert ntrue == 10, (m, "y model count", ntrue)
            y_trials.append({"requested_true": k, "pattern": pname, "sat": sat,
                             "model_true_y_count": ntrue if sat else None})
    assert all(t["sat"] for t in y_trials if t["requested_true"] == 10)
    assert all(not t["sat"] for t in y_trials if t["requested_true"] in (9, 11))

    # Semantic joint x+y cardinality blocks.
    joint_clauses = inst_x + inst_y
    joint_trials = []
    for (kx, ky, want) in ((17, 10, True), (16, 10, False), (18, 10, False),
                           (17, 9, False), (17, 11, False)):
        for pname, sx, sy in (("first", patterns(343, kx)[0][1], patterns(m, ky)[0][1]),
                              ("spread", patterns(343, kx)[2][1], patterns(m, ky)[2][1])):
            sat, model = solve_assumptions(joint_clauses, units(x_lits, sx) + units(y_lits, sy))
            ntx = sum(1 for v in (model or []) if v > 0 and 1 <= v <= 343)
            nty = sum(1 for v in (model or []) if v > 0 and v in yset)
            assert sat is want, (m, "joint", kx, ky, pname, sat)
            if want:
                assert (ntx, nty) == (17, 10), (m, "joint model counts", ntx, nty)
            joint_trials.append({"requested_x": kx, "requested_y": ky, "pattern": pname,
                                 "sat": sat, "model_true_x_count": ntx if sat else None,
                                 "model_true_y_count": nty if sat else None})

    # Base clauses A,C,D are target-independent; cardinality blocks depend on target.
    base18 = cl18[:bc]
    assert bc == meta18["base_clauses"] > 0 and bc < len(cl18)
    for t in (19, 20, 22, 23, 24):
        clt, metat = inst[t]
        bct = metat["base_clauses"]
        assert bct == bc, (m, t, "base clause count differs")
        assert clt[:bc] == base18, (m, t, "base clauses differ")
        assert metat["c12_count"] == m and metat["crossers"] == meta18["crossers"]
        assert metat["base_nv"] == metat["xtop"] + m == meta18["base_nv"]
    # Target18 x/y blocks differ from target19, target20 and target23 blocks at the same tuple.
    differing = {}
    for t in (19, 20, 23):
        clt, metat = inst[t]
        bct = metat["base_clauses"]
        xt = clt[bct:bct + metat["card_x"][1]]
        yt = clt[bct + metat["card_x"][1]:bct + metat["card_x"][1] + metat["card_y"][1]]
        assert inst_x != xt and inst_y != yt, (m, t)
        differing[t] = {"x_block_differs": inst_x != xt, "y_block_differs": inst_y != yt}

    rec = {"m": m, "idx": idx, "target": 18, "crossers": meta18["crossers"],
           "nv": meta18["nv"], "base_nv": meta18["base_nv"],
           "nclauses": len(cl18), "base_clauses": bc,
           "x_aux": xa, "x_clauses": xc, "y_aux": ya, "y_clauses": yc,
           "x_bound": X_BOUND, "y_bound": Y_BOUND,
           "x_block_matches_fresh_mtotalizer_bound17": True,
           "y_block_matches_fresh_mtotalizer_bound10": True,
           "base_identical_target18_19_20_22_23_24": True,
           "x_y_blocks_differ_from_targets": differing,
           "x_semantics": {"bound": X_BOUND, "accepted_counts": [17], "rejected_counts": [16, 18],
                           "patterns_per_count": 3,
                           "status_by_requested_count": {"17": "SAT", "16": "UNSAT", "18": "UNSAT"},
                           "trials": x_trials},
           "y_semantics": {"bound": Y_BOUND, "accepted_counts": [10], "rejected_counts": [9, 11],
                           "patterns_per_count": 3,
                           "status_by_requested_count": {"10": "SAT", "9": "UNSAT", "11": "UNSAT"},
                           "trials": y_trials},
           "joint_cardinality_semantics": {"accepted_pairs": [[17, 10]],
                                           "rejected_pairs": [[16, 10], [18, 10], [17, 9], [17, 11]],
                                           "trials": joint_trials}}
    samples.append(rec)
    add("target18_semantic_m", m=m, idx=idx, x_bound=X_BOUND, y_bound=Y_BOUND,
        x_accepted_count=17, x_rejected_counts=[16, 18],
        y_accepted_count=10, y_rejected_counts=[9, 11],
        x_trials=len(x_trials), y_trials=len(y_trials), joint_trials=len(joint_trials),
        x_sat_by_count={str(k): all(t["sat"] for t in x_trials if t["requested_true"] == k) for k in (17, 16, 18)},
        y_sat_by_count={str(k): all(t["sat"] for t in y_trials if t["requested_true"] == k) for k in (10, 9, 11)})
    print("target18 m=%3d idx=%5d nv=%d clauses=%d base=%d x(%d,%d) y(%d,%d) "
          "x:17 SAT/16,18 UNSAT y:10 SAT/9,11 UNSAT joint OK" % (
              m, idx, meta18["nv"], len(cl18), bc, xa, xc, ya, yc), flush=True)
out["m_samples"] = samples
assert len(samples) == 10 and sorted(s["m"] for s in samples) == [96, 98, 99, 100, 101, 102, 103, 104, 111, 126]

# ---------------------------------------------------------------- 3. a24 positive control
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

out["target18_forced_projection"] = {
    "available": False,
    "reason": "No a18 SAT witness is known or expected; all 16807 target18 instances are the UNSAT claim. The satisfiability positive control is target24 idx7890.",
}
out["elapsed_s"] = round(time.time() - t_start, 2)
out["checks"] = len(out["controls"])
out["ok"] = True
(HERE / "control_audit.json").write_text(json.dumps(out, indent=1) + "\n")
print("CONTROL AUDIT OK", out["checks"], "checks elapsed", out["elapsed_s"], "s", flush=True)
