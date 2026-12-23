"""regression_check.py — generalized sweep vs published ktpi true-sweep slim records.

Compares all float fields exactly, list fields exactly, and the sha256 of the
big-int string fields (minTT, Wshadow, Dshadow, Wdiag, Ddiag) against the
published 0333z kit records (true-041-500-slim.jsonl, j=41,147,226,266,452,492).
"""
import json, sys, hashlib, importlib.util

spec = importlib.util.spec_from_file_location("rsg", "scripts/ray_sweep_gen.py")
rsg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rsg)

pub = [json.loads(l) for l in open("pub/true-pub-slim.jsonl") if l.strip()]
nbad = 0
for p in pub:
    j = p["j"]
    rec = rsg.sweep_ray(22*j, 7*j, fam="22x7", j=j)
    # big-int sha256 comparison
    for f in ["minTT", "Wshadow", "Dshadow", "Wdiag", "Ddiag"]:
        mine = {"sha256": hashlib.sha256(rec[f].encode()).hexdigest(),
               "digits": len(rec[f].lstrip("-"))}
        if mine != p[f]:
            nbad += 1
            print("MISMATCH j=%d field=%s mine=%s pub=%s" % (j, f, mine, p[f]))
    # float / list / bool fields
    for f in ["k", "t", "s", "s_frac", "eps", "phi", "tt_pair", "minTT_over_m",
              "shadow_rungs", "Wshadow_over_m", "shadow_ratio", "diag_rungs",
              "Wdiag_over_m", "shadow_beats", "diag_beats", "Wpred_over_m",
              "verdict_pred", "m_digits"]:
        if json.loads(json.dumps(rec[f])) != p[f]:
            nbad += 1
            print("MISMATCH j=%d field=%s mine=%r pub=%r" % (j, f, rec[f], p[f]))
    print("j=%d: all fields checked (verdict=%s ratio=%.8f)" % (j, rec["verdict_pred"], rec["shadow_ratio"]))
print("REGRESSION: %s (%d mismatches over %d records)" %
      ("PASS" if nbad == 0 else "FAIL", nbad, len(pub)))
