#!/usr/bin/env python3
"""Assemble out/results.json for the prime-power complete-cap bounds kit.
Reads the artifacts produced by fresh_run.sh (selftest.log, verify_witnesses.json,
calibration.json, lemma_bounds.json, final SA logs) and adds the heuristic
search context (negative SA results are NOT claims, only search-effort context).
Deterministic."""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "out")

def readjson(name):
    with open(os.path.join(OUT, name)) as f:
        return json.load(f)

def final_witness(logname):
    with open(os.path.join(OUT, logname)) as f:
        for line in f:
            if line.startswith("WITNESS"):
                return [int(x) for x in line.split("ids:")[1].split()]
    raise AssertionError(f"no WITNESS in {logname}")

def audit_summary(logname):
    ok = fail = 0
    with open(os.path.join(OUT, logname)) as f:
        for line in f:
            if line.startswith("AUDIT-OK"): ok += 1
            if line.startswith("AUDIT-FAIL"): fail += 1
    return {"audit_ok": ok, "audit_fail": fail}

BOUNDS = {
    "AG(2,25)": {"lower": 9, "upper": 12,
        "lower_reason": "field-free lemmas: A excludes k<=7, C excludes k=8 (first_admissible_k=9)",
        "upper_reason": "verified complete 12-cap witness (SA, both implementations)",
        "status": "bounds only (exact minimum open)"},
    "AG(2,27)": {"lower": 9, "upper": 12,
        "lower_reason": "field-free lemma A excludes k<=8 (first_admissible_k=9)",
        "upper_reason": "verified complete 12-cap witness (SA, both implementations); improves the 13-cap witness found earlier in the same session",
        "status": "bounds only (exact minimum open)"},
    "AG(2,32)": {"lower": 10, "upper": 14,
        "lower_reason": "field-free lemmas: A excludes k<=8, C excludes k=9 (first_admissible_k=10); consistent with K1410",
        "upper_reason": "verified complete 14-cap witness (SA, both implementations); improves both this session's 15-cap witness and the K1410 AG(2,32) upper bound of 15",
        "status": "bounds only (improves the K1410 upper bound 15 to 14)"},
    "PG(2,25)": {"lower": 9, "upper": 12,
        "lower_reason": "any complete k-arc in PG(2,q) with C(k,2)+k(q+2-k) < q^2+q+1 has an external line (K1413 D4, field-free count), hence reduces to an AG complete cap of the same size; for k<=12, q=25 the count 651-66-180=405>0 holds, so min_PG >= min_AG >= 9",
        "upper_reason": "the AG(2,25) 12-cap witness covers all q+1=26 secant directions, so cap + line at infinity is a complete 12-arc in PG(2,25) (K1413 D2, field-free)",
        "status": "bounds only"},
    "PG(2,27)": {"lower": 9, "upper": 12,
        "lower_reason": "same reduction; for k<=12, q=27: 757-66-204=487>0",
        "upper_reason": "the AG(2,27) 12-cap witness covers all 28 directions, so cap + line at infinity is a complete 12-arc in PG(2,27) (D2); improves the 13-arc bound",
        "status": "bounds only"},
    "PG(2,32)": {"lower": 10, "upper": 14,
        "lower_reason": "same reduction; for k<=14, q=32: 1057-91-280=686>0",
        "upper_reason": "the AG(2,32) 14-cap witness (seed-12 SA run, first witness at restart 135) covers all 33 directions, so cap + line at infinity is a complete 14-arc in PG(2,32) (D2); improves the 15-arc bound and the K1410 upper bound of 15",
        "status": "bounds only (new; K1410/K1413 covered only q<=16 exact and prime q<=13)"},
}

HEURISTIC_NEG = {
    "note": "NOT claims of nonexistence: these are SA search budgets that terminated without a witness (or are still running). The lower bounds in this kit come only from the lemmas. These runs are session records: fresh_run.sh does NOT regenerate them; the neg_*.log / s2_*.log files in out/ are the raw records.",
    "runs": [
        {"q": 25, "k": 11, "init": "terminal-subset", "restarts": 400, "iters": 800000, "result": "NOTFOUND", "logs": ["neg_q25_k11.log", "s2_q25_k11.log"]},
        {"q": 27, "k": 11, "init": "terminal-subset", "restarts": 200, "iters": 800000, "result": "NOTFOUND", "logs": ["neg_q27_k11.log"]},
        {"q": 27, "k": 11, "init": "terminal-subset", "restarts": 400, "iters": 800000, "result": "NOTFOUND", "logs": ["s2_q27_k11.log"]},
        {"q": 27, "k": 12, "init": "terminal-subset", "restarts": 400, "iters": 800000, "result": "NOTFOUND", "logs": ["s2_q27_k12.log"], "note": "seed 11; a different seed (26) finds a witness at restart 58, so this negative is seed-specific"},
        {"q": 32, "k": 12, "init": "terminal-subset", "restarts": 150, "iters": 800000, "result": "NOTFOUND", "logs": ["neg_q32_k12.log"]},
        {"q": 32, "k": 13, "init": "terminal-subset", "restarts": 150, "iters": 800000, "result": "NOTFOUND", "logs": ["neg_q32_k13.log"]},
        {"q": 32, "k": 13, "init": "terminal-subset", "restarts": 200, "iters": 800000, "result": "NOTFOUND", "logs": ["s2_q32_k13.log"]},
    ],
    "provenance_note": "All runs above used the final audited binary. Earlier development-session searches (the small *_sa*.log / v3_*.log / v4_*.log / v5_*.log files, mostly random init) used intermediate buggy binaries and are kept only as raw history in out/, not cited as evidence.",
    "superseded_note": "Earlier draft records claimed NOTFOUND for q27 k=12 and q32 k=14; both were wrong: continued SA runs found a complete 12-cap (AG(2,27)) at restart 186 and a complete 14-cap (AG(2,32)) at restart 18. Those witnesses are the published upper bounds above.",
}

def main():
    res = {
        "scope": "complete cap/arc minimum-size bounds in AG(2,q) and PG(2,q) for prime powers q=25,27,32 (GF(p^e)); the GF(p^e) extension of the K1410/K1412/K1413 toolkit",
        "fields": {
            "25": "GF(5)[t]/(t^2+2)",
            "27": "GF(3)[t]/(t^3+2t+1)",
            "32": "GF(2)[t]/(t^5+t^2+1)",
            "16 (calibration only)": "GF(2)[t]/(t^4+t+1), reproduces the K1410 q16 9-cap witness ids exactly, pinning the published encoding",
        },
        "bounds": BOUNDS,
        "witnesses": {
            "q25_k12": final_witness("final_q25_k12.log"),
            "q27_k12": final_witness("final_q27_k12.log"),
            "q27_k13_secondary": final_witness("final_q27_k13.log"),
            "q32_k14": final_witness("final_q32_k14.log"),
            "q32_k15_secondary": final_witness("final_q32_k15.log"),
        },
        "witness_search": {
            "q25_k12": {"params": "sa 12 100 300000 seed 9 maxwit 3 t0 8 init terminal-subset audit 50000", **audit_summary("final_q25_k12.log")},
            "q27_k12": {"params": "sa 12 60 800000 seed 26 maxwit 3 t0 8 init terminal-subset audit 50000", **audit_summary("final_q27_k12.log")},
            "q27_k13_secondary": {"params": "sa 13 100 300000 seed 10 maxwit 3 t0 8 init terminal-subset audit 50000", **audit_summary("final_q27_k13.log")},
            "q32_k14": {"params": "sa 14 136 800000 seed 12 maxwit 3 t0 8 init terminal-subset audit 50000", **audit_summary("final_q32_k14.log")},
            "q32_k15_secondary": {"params": "sa 15 60 300000 seed 9 maxwit 3 t0 8 init terminal-subset audit 50000", **audit_summary("final_q32_k15.log")},
        },
        "heuristic_negative_search": HEURISTIC_NEG,
        "verification": {
            "implementations": ["gfcap.c census (C, precomputed MUL/ADD/SUB tables)", "gf_verify.py (Python, polynomial-class arithmetic)"],
            "witness_reports": readjson("verify_witnesses.json"),
            "calibration_vs_published": readjson("calibration.json"),
            "lemma_bounds": readjson("lemma_bounds.json"),
            "bugs_found_and_fixed": [
                "v1: GF(p^e) addition/subtraction implemented as integer mod q instead of digit-wise mod p (caught by full field selftest; would silently break line arithmetic for odd p)",
                "v2: line evaluation used y = m*x - b instead of y = m*x + b in the incremental updater (caught by calibration against published q7/11/13 witnesses; census line statistics were accidentally invariant because b ranges over the whole field)",
                "v3: SA unattacked counter initialized to 0 instead of the count of unattacked off-cap points (caught by a q7 k=6 sanity run against the known published witness)",
                "v4: terminal-subset SA initialization added each pair secant twice (caught by an explicit CNT-drift audit mode; produced false witnesses) - the audit mode (fresh recount vs incremental every N iterations) is now part of the tool and all published runs report AUDIT-OK with zero drift",
            ],
        },
        "exactness_caveat": "All bounds are rigorous: lower bounds from the field-free lemmas (K1410 A/B2/C, see PROOF.md), upper bounds from doubly-verified witnesses. The exact minima for q=25,27,32 remain open; the heuristic negative searches are not nonexistence claims.",
    }
    with open(os.path.join(OUT, "results.json"), "w") as f:
        json.dump(res, f, indent=1, sort_keys=True)
        f.write("\n")
    print("results.json written")

if __name__ == "__main__":
    main()
