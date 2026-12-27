#!/usr/bin/env python3
"""Round28 controls: encoder regression vs tracked round27, a24 positive control.

All writes stay in scratch/drat-a22-round28. Bytecode writing is disabled so
imports of tracked read-only modules do not create tracked __pycache__ files.
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
import time, json, hashlib, importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import encode
from pysat.solvers import Cadical195

out = {"controls": []}

# 1. Regression: target23 and target24 CNFs must be byte-for-byte identical
# (clauses + metadata) to the tracked round27 final encoder on sampled indices.
ref_path = ROOT / "research/experiments/w37-lrat-a23-round27-20261227/encode.py"
spec = importlib.util.spec_from_file_location("encode_round27_ref", ref_path)
ref = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ref)
for idx in (0, 1, 100, 7890, 16806):
    for target in (23, 24):
        cl, meta = encode.build_instance(target, idx, "mtotalizer")
        cl0, meta0 = ref.build_instance(target, idx, "mtotalizer")
        same = (cl == cl0 and all(meta[k] == meta0[k] for k in
                ("nv", "base_nv", "nclauses", "base_clauses", "card_x", "card_y",
                 "c12_count", "xtop", "ystart", "crossers", "kind_counts")))
        print("regression target", target, "idx", idx,
              "identical_to_tracked_round27", same,
              "nv", meta["nv"], "clauses", len(cl), "m", meta["c12_count"])
        out["controls"].append({"kind": "round27_regression", "target": target, "idx": idx,
                                "identical_clauses_and_metadata": bool(same),
                                "nv": meta["nv"], "nclauses": len(cl), "m": meta["c12_count"]})
        assert same, (target, idx)

# 2. Round28 target22 encoder smoke metadata (bounds are checked independently
# by validate_round24_a22.py and audit_tuples.py).
for idx in (0, 7890, 9219, 16806):
    cl, meta = encode.build_instance(22, idx, "mtotalizer")
    print("target22 idx", idx, "crossers", meta["crossers"], "m", meta["c12_count"],
          "nv", meta["nv"], "base_nv", meta["base_nv"], "nclauses", len(cl),
          "base_clauses", meta["base_clauses"], "card_x", meta["card_x"], "card_y", meta["card_y"])
    out["controls"].append({"kind": "target22_smoke", "idx": idx, "crossers": meta["crossers"],
                            "m": meta["c12_count"], "nv": meta["nv"], "base_nv": meta["base_nv"],
                            "nclauses": len(cl), "base_clauses": meta["base_clauses"],
                            "card_x": meta["card_x"], "card_y": meta["card_y"]})
    assert meta["target"] == 22

# 3. a24 positive control with the round28 encoder (target24 bounds 23/16).
cl, meta = encode.build_instance(24, 7890, "mtotalizer")
print("a24 control m", meta["c12_count"], "nv", meta["nv"], "clauses", len(cl))
t = time.time(); s = Cadical195(bootstrap_with=cl); r = s.solve(); dt = time.time() - t
stats = s.accum_stats()
print("a24 solve", r, "wall", round(dt, 4), "stats", stats)
assert r is True
P, N = encode.decode_model(s.get_model(), meta); s.delete()
print("P", P); print("N", N)
verify_input = {"idx": 7890, "crossers": meta["crossers"], "P": P, "N": N}
(HERE / "control_a24_idx7890_verify_input.json").write_text(json.dumps(verify_input) + "\n")
(HERE / "control_a24_idx7890_decoded.json").write_text(json.dumps(
    {"idx": 7890, "crossers": meta["crossers"], "P": P, "N": N, "wall_s": round(dt, 4),
     "stats": stats, "nv": meta["nv"], "nclauses": len(cl)}, indent=1) + "\n")
out["controls"].append({"kind": "a24_positive_sat", "idx": 7890, "sat": True,
                        "wall_s": round(dt, 4), "stats": stats, "nv": meta["nv"],
                        "nclauses": len(cl), "P": P, "N": N})

# 4. Tracked round25 FOUND a24 witness also accepted under forced x/y projection.
found_path = ROOT / "research/experiments/w37-partial-a23-round25-20261227/control24_progress.tsv.FOUND.json"
found = json.loads(found_path.read_text())
Pset = set(found["P"]); Nset = set(found["N"])
assumps = []
for k, v in meta["xvar"].items():
    assumps.append(v if int(k) in Pset else -v)
for k, v in meta["yvar"].items():
    assumps.append(v if int(k) in Nset else -v)
s = Cadical195(bootstrap_with=cl); r = s.solve(assumptions=assumps)
print("tracked round25 a24 witness accepted under forced projection:", r)
Pr, Nr = encode.decode_model(s.get_model(), meta) if r else (None, None)
s.delete()
assert r is True and set(Pr) == Pset and set(Nr) == Nset
print("projected equals tracked P,N sets:", set(Pr) == Pset, set(Nr) == Nset)
out["controls"].append({"kind": "tracked_round25_a24_forced_projection", "sat": True,
                        "projected_equals_tracked": True, "P": Pr, "N": Nr})
(HERE / "control_audit.json").write_text(json.dumps(out, indent=1) + "\n")
print("CONTROL AUDIT OK", len(out["controls"]), "checks")
