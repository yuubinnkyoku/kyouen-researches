"""End-to-end re-verification of the delivered artifacts (no solving, ~1 s)."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
from satcore import CLASSES, SPREAD  # noqa: E402
from gq import verify_blocking, NP, NL  # noqa: E402

ok = True


def chk(cond, msg):
    global ok
    ok = ok and bool(cond)
    print(("PASS  " if cond else "FAIL  ") + msg)


res = json.loads((HERE / "result.json").read_text(encoding="utf-8"))
orb = json.loads((HERE / "my_orbits.json").read_text(encoding="utf-8"))
rep = json.loads((HERE / "reps_result.json").read_text(encoding="utf-8"))
ctl = json.loads((HERE / "controls.json").read_text(encoding="utf-8"))

chk(res["spread"]["lines"] == SPREAD, "result.json spread lines == gq.build_spread()")
chk(res["spread"]["classes"] == CLASSES, "result.json spread classes == satcore.CLASSES")
chk(len(SPREAD) == 26 and len({p for c in CLASSES for p in c}) == 156,
    "26 spread classes, 156 distinct points covered")
chk(len({frozenset(L) for L in [tuple(c) for c in CLASSES]}) == 26, "classes are 26 distinct lines")

# orbit reduction
chk(orb["n_orbits"] == 7, "7 pair orbits")
chk(sum(orb["orbit_sizes"]) == 12090, f"orbit sizes sum to 12090 (got {sum(orb['orbit_sizes'])})")
chk(orb["generators_are_automorphisms"] and orb["generators_preserve_spread"],
    "all 12 generators are automorphisms preserving the spread")
chk(orb["B_zero_iff_collinear_mismatches"] == 0, "board == symplectic model (B=0 <-> collinear)")
chk([tuple(r) for r in orb["representatives"]] == [tuple(r) for r in rep["representatives"]],
    "reps in my_orbits.json == reps actually solved")

# decisive solves
chk(len(rep["results"]) == 14, "14 decisive solves (7 reps x 2 encodings)")
chk(all(r["status"] == "UNSAT" for r in rep["results"]), "all 14 UNSAT (no timeouts, no SAT)")
chk(rep["unsat_counts"] == {"relaxed": 7, "strict": 7}, "unsat counts 7 relaxed + 7 strict")
chk(rep["verdict"].startswith("EXHAUSTIVE-UNSAT"), "verdict EXHAUSTIVE-UNSAT")

# controls
c0 = ctl["controls"]["0_extras_26set_must_be_UNSAT"]
c3 = ctl["controls"]["3_extras_W29_must_be_SAT"]
chk(c0["result"] == "UNSAT", "control: 0 extras UNSAT (no ovoid)")
chk(c3["result"] == "SAT" and c3["model_size"] == 29 and c3["model_blocking"]
    and c3["model_contains_extras"], "control: 3 extras of W29 SAT, model is a 29-set, blocking")
chk(c3["model_line_histogram"] == {"1": 145, "2": 5, "3": 5, "4": 1},
    "control model histogram == known W29 profile {1:145, 2:5, 3:5, 4:1}")

# W(3,5) sanity + the 29-witness
W29 = [1, 7, 14, 19, 20, 24, 35, 39, 44, 47, 49, 57, 62, 67, 69, 72, 73, 85,
       90, 95, 99, 103, 108, 112, 113, 123, 125, 131, 141]
b, miss = verify_blocking(W29)
chk(b and len(W29) == 29, "W29 is a 29-point blocking set (tau <= 29)")
chk(NP == 156 and NL == 156, "board 156 points / 156 lines")

# no stray SAT witnesses anywhere
for f in ("sweep_sample.jsonl",):
    recs = [json.loads(l) for l in (HERE / f).read_text(encoding="utf-8").splitlines() if l.strip()]
    chk(all(r["status"] == "UNSAT" for r in recs), f"{f}: all {len(recs)} records UNSAT")

print()
print("ALL CHECKS PASS" if ok else "SOME CHECKS FAILED")
sys.exit(0 if ok else 1)
