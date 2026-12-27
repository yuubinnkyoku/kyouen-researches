#!/usr/bin/env python3
"""One-off scratch adapter: retarget the copied round34 report renderer to round35/a15."""
import sys
from pathlib import Path

p = Path(__file__).resolve().parent / "render_reports_round35.py"
text = p.read_text(encoding="utf-8")
marker = "# ------------------------------------------------------------------ README"
i = text.index(marker)
head, tail = text[:i], text[i:]
log = []


def rep(old, new, count=None):
    global tail
    c = tail.count(old)
    if c == 0 or (count is not None and c != count):
        raise SystemExit("BAD COUNT %d (want %r) for: %r" % (c, count, old[:140]))
    tail = tail.replace(old, new)
    log.append((c, old[:70].replace("\n", "\\n")))


# ---- mechanical renames in the report text/code only (not the audited assertion head)
for old, new in [
    ("Round34", "Round35"),
    ("task-162", "task-166"),
    ("scratch/drat-a16-round34", "scratch/drat-a15-round35"),
    ("a16_idx", "a15_idx"),
    ("a16 additions-only", "a15 additions-only"),
    ("postaudit_round34", "postaudit_round35"),
    ("preflight_round34", "preflight_round35"),
    ("render_reports_round34", "render_reports_round35"),
]:
    rep(old, new)

# ---- README: title / provenance / encoding
rep('w("# Round35 a16 DRAT: all 16,807 normalized partial-spread a=16 tuples machine-checked UNSAT")',
    'w("# Round35 a15 DRAT: all 16,807 normalized partial-spread a=15 tuples machine-checked UNSAT")')
rep('w("Generalized the corrected tracked round33 target17 encoder (`w37-drat-a17-round33-20261227`) to target **a=16** (fixed tuple map and variable layout unchanged; target17 retained and byte-regressed; targets18-24 retained). Fixed tuple K=(1,13,19,a,b,c,d,e) is the same 16,807 crossers as rounds23-33. Let Skew0 be the 343 lines skew to line0 and C12 the m lines skew to line0 and every crosser (m=|C12| in {%s})." % m_list_text)',
    'w("Generalized the corrected tracked round34 target16 encoder (`w37-drat-a16-round34-20261227`) to target **a=15** (fixed tuple map and variable layout unchanged; target16 retained and byte-regressed; targets17-24 retained). Fixed tuple K=(1,13,19,a,b,c,d,e) is the same 16,807 crossers as rounds23-34. Let Skew0 be the 343 lines skew to line0 and C12 the m lines skew to line0 and every crosser (m=|C12| in {%s})." % m_list_text)')
rep("**exact cardinality 15 = a-1 = target-1** (fresh PySAT mtotalizer, bound 15, aux %s, %s clauses, top %s).",
    "**exact cardinality 14 = a-1 = target-1** (fresh PySAT mtotalizer, bound 14, aux %s, %s clauses, top %s).")
rep("**exact cardinality 8 = a-8 = target-8** (fresh mtotalizer bound 8 per m; aux %s..%s, clauses %s..%s).",
    "**exact cardinality 7 = a-8 = target-8** (fresh mtotalizer bound 7 per m; aux %s..%s, clauses %s..%s).")
rep("**B** exact x count 15; ", "**B** exact x count 14; ")
rep("**E** exact y count 8, redundant", "**E** exact y count 7, redundant")
rep('w("- P={line0} union x and N=K union y then have **1+15=16** and **8+8=16** lines respectively. The general direct-selection correspondence (round22-32 reports; round33 a17 report; normalization WLOG for every partial-spread trade with a>=8, tracked round25 normalization audit) applies verbatim with target parameter 16. The equivalence is a mathematical argument plus this round\'s finite audits and SAT controls, not Lean-formalized.")',
    'w("- P={line0} union x and N=K union y then have **1+14=15** and **8+7=15** lines respectively. The general direct-selection correspondence (round22-33 reports; round34 a16 report; normalization WLOG for every partial-spread trade with a>=8, tracked round25 normalization audit) applies verbatim with target parameter 15. The equivalence is a mathematical argument plus this round\'s finite audits and SAT controls, not Lean-formalized.")')

# ---- README: control bullet
rep('"target17 vs tracked round33 encoder; target18 vs tracked round32 encoder; target19 vs tracked round31 encoder; target23 and target24 vs tracked round27 encoder; target22 vs tracked round28 encoder; target20 vs corrected tracked round29 encoder. "',
    '"target16 vs tracked round34 encoder; target17 vs tracked round33 encoder; target18 vs tracked round32 encoder; target19 vs tracked round31 encoder; target23 and target24 vs tracked round27 encoder; target22 vs tracked round28 encoder; target20 vs corrected tracked round29 encoder. "')
rep('"For target16 at all ten m values (representative tuples 16,8,3,1,4,56,0,60,632,9219): actual x block equals fresh `CardEnc.equals(bound=15)` mtotalizer, y block equals fresh `CardEnc.equals(bound=8)`; "',
    '"For target15 at all ten m values (representative tuples 16,8,3,1,4,56,0,60,632,9219): actual x block equals fresh `CardEnc.equals(bound=14)` mtotalizer, y block equals fresh `CardEnc.equals(bound=7)`; "')
rep('"**x count 15 SAT, counts 14 and 16 UNSAT** (three selections each); **y count 8 SAT, counts 7 and 9 UNSAT** (three selections each); joint cardinality blocks accept only (15,8) and reject (14,8),(16,8),(15,7),(15,9) in first/spread patterns. "',
    '"**x count 14 SAT, counts 13 and 15 UNSAT** (three selections each); **y count 7 SAT, counts 6 and 8 UNSAT** (three selections each); joint cardinality blocks accept only (14,7) and reject (13,7),(15,7),(14,6),(14,8) in first/spread patterns. "')
rep('"Fresh x blocks for target16 bound15, target17 bound16 and target18 bound17 all have 3,692 auxiliaries and 20,705 clauses with top4035 but differ pairwise in content. "',
    '"Fresh x blocks for target15 bound14, target16 bound15, target17 bound16 and target18 bound17 all have 3,692 auxiliaries and 20,705 clauses with top4035 but differ pairwise in content. "')
rep('"As extra regressions, target17 semantic controls at all ten m pass with fresh bounds x=16 (16 SAT,15/17 UNSAT) and y=9 (9 SAT,8/10 UNSAT), joint (16,9) only, and target18 semantic controls at all ten m pass with fresh bounds x=17 (17 SAT,16/18 UNSAT) and y=10 (10 SAT,9/11 UNSAT), joint (17,10) only. "',
    '"As extra regressions, target16 semantic controls at all ten m pass with fresh bounds x=15 (15 SAT,14/16 UNSAT) and y=8 (8 SAT,7/9 UNSAT), joint (15,8) only; target17 semantic controls at all ten m pass with fresh bounds x=16 (16 SAT,15/17 UNSAT) and y=9 (9 SAT,8/10 UNSAT), joint (16,9) only; and target18 semantic controls at all ten m pass with fresh bounds x=17 (17 SAT,16/18 UNSAT) and y=10 (10 SAT,9/11 UNSAT), joint (17,10) only. "')
rep('"Base clauses A,C,D are identical across targets16/17/18/19/20/22/23/24; for every m the target16 x and y blocks differ from each of the seven other targets, and likewise for the target17 and target18 regression samples."',
    '"Base clauses A,C,D are identical across targets15/16/17/18/19/20/22/23/24; for every m the target15 x and y blocks differ from each of the eight other targets, and likewise for the target16, target17 and target18 regression samples."')
rep('"No target16 forced-projection positive witness is claimed: none is known (and all 16,807 target16 instances are the UNSAT claim); the positive satisfiability control is target24."',
    '"No target15 forced-projection positive witness is claimed: none is known (and all 16,807 target15 instances are the UNSAT claim); the positive satisfiability control is target24."')
rep("freshly computed target16 mtotalizer totals", "freshly computed target15 mtotalizer totals")

# ---- README: checker provenance and scope
rep("`drat-trim.c` is a copy of the tracked round33 source (SHA256 `%s`), equal to tracked vendor `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c`. ",
    "`drat-trim.c` is a copy of the tracked round34 source (SHA256 `%s`), equal to the tracked round33 `drat-trim.c` and to tracked vendor `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c`. ")
rep("All claims use this binary on every target16 proof plus the fresh sample.",
    "All claims use this binary on every target15 proof plus the fresh sample.")
rep("This is machine-checked DRAT for all 16,807 exact target16 CNFs: each fixed-tuple encoding is UNSAT, and under the direct-selection correspondence no normalized partial-spread trade of size a=16 exists. ",
    "This is machine-checked DRAT for all 16,807 exact target15 CNFs: each fixed-tuple encoding is UNSAT, and under the direct-selection correspondence no normalized partial-spread trade of size a=15 exists. ")
rep("nor the already tracked a23 DRAT result, round32's a18 DRAT run or round33's a17 DRAT run; it adds machine-checked DRAT coverage for a=16 and does not improve",
    "nor the already tracked a16,a17,a18,a19,a20,a21,a22 and a23 DRAT results (rounds27-34, including round34's a16 run); it adds machine-checked DRAT coverage for a=15 and does not improve")

# ---- REPORT: section 1 and 2
rep('r("# Round35 report: machine-checked DRAT for all 16,807 target16 partial-spread tuple encodings")',
    'r("# Round35 report: machine-checked DRAT for all 16,807 target15 partial-spread tuple encodings")')
rep("For **all 16,807** normalized crosser tuples `idx=0..16806` (same tuple ordering as tracked rounds23-33), the fixed-tuple direct CNF for target **a=16** ",
    "For **all 16,807** normalized crosser tuples `idx=0..16806` (same tuple ordering as tracked rounds23-34), the fixed-tuple direct CNF for target **a=15** ")
rep("with exact x-cardinality bound **a-1=15** over the 343 lines skew to line0 and exact y-cardinality bound **a-8=8** over the tuple's m C12 lines was solved **UNSAT**",
    "with exact x-cardinality bound **a-1=14** over the 343 lines skew to line0 and exact y-cardinality bound **a-8=7** over the tuple's m C12 lines was solved **UNSAT**")
rep('r("## 2. Target16 encoding and why it corresponds to a=16 trades")',
    'r("## 2. Target15 encoding and why it corresponds to a=14/7 encoding and why it corresponds to a=15 trades")')
# fix the heading to the clean intended text (the above guard verifies the old value existed)
rep("## 2. Target15 encoding and why it corresponds to a=14/7 encoding and why it corresponds to a=15 trades",
    "## 2. Target15 encoding and why it corresponds to a=15 trades")
rep("imported from tracked `w37-quotient-exact-20261207/quotient.py` exactly as in rounds23-33. ",
    "imported from tracked `w37-quotient-exact-20261207/quotient.py` exactly as in rounds23-34. ")
rep("Clauses of `encode.build_instance(16, idx)`:",
    "Clauses of `encode.build_instance(15, idx)`:")
rep("| B | fresh `CardEnc.equals(x_1..x_343, bound=15, top_id=343, mtotalizer)` | exact x count a-1=15 |",
    "| B | fresh `CardEnc.equals(x_1..x_343, bound=14, top_id=343, mtotalizer)` | exact x count a-1=14 |")
rep("| E | fresh `CardEnc.equals(y_l : l in C12, bound=8, top_id=4035+m, mtotalizer)` | exact y count a-8=8 (redundant consequence of A-D, kept as propagation aid) |",
    "| E | fresh `CardEnc.equals(y_l : l in C12, bound=7, top_id=4035+m, mtotalizer)` | exact y count a-8=7 (redundant consequence of A-D, kept as propagation aid) |")
rep("B and E give |P|=1+15=16 and |N|=8+8=16.",
    "B and E give |P|=1+14=15 and |N|=8+7=15.")
rep("In a normalized partial-spread trade (line0 in P, |P|=|N|=16, pairwise skew within each side, equal point incidence, N crossing line0 exactly in K),",
    "In a normalized partial-spread trade (line0 in P, |P|=|N|=15, pairwise skew within each side, equal point incidence, N crossing line0 exactly in K),")
rep("(A); |P|-1=15 gives B. ", "(A); |P|-1=14 gives B. ")
rep("and |N|-8=8 gives E.", "and |N|-8=7 gives E.")
rep("Any assignment satisfying A-D with E defines P,N of size16 by B,E.",
    "Any assignment satisfying A-D with E defines P,N of size15 by B,E.")
rep("E is even redundant: summing outside-point incidences gives 8|y|=8*15-56=120-56=64=8*8, but bound8 is retained explicitly as a propagation aid.",
    "E is even redundant: summing outside-point incidences gives 8|y|=8*14-56=112-56=56=8*7, but bound7 is retained explicitly as a propagation aid.")
rep("For a=16 the numbers are 1+15=16 and 8+8=16 lines; this is the general direct-selection correspondence proved in prior round reports with parameter a, specialized to one x-line and one y-line fewer than target17. The equivalence is a paper argument plus finite audits/controls on the actual target16 CNF, not a proof-assistant formalization.",
    "For a=15 the numbers are 1+14=15 and 8+7=15 lines; this is the general direct-selection correspondence proved in prior round reports with parameter a, specialized to one x-line and one y-line fewer than target16 (two fewer than target17). The equivalence is a paper argument plus finite audits/controls on the actual target15 CNF, not a proof-assistant formalization.")
rep("and concludes WLOG for every partial-spread trade with a>=8; a=16 meets this precondition.",
    "and concludes WLOG for every partial-spread trade with a>=8; a=15 meets this precondition.")

# ---- REPORT: section 3.1 / 3.2
rep("target17 equals tracked round33 `encode.py` (the immediately prior run); target18 equals tracked round32 `encode.py`; target19 equals tracked round31 `encode.py`; target23 and target24 equal tracked round27 `encode.py`; target22 equals tracked round28; target20 equals corrected tracked round29. Each of the 35 target/sample regression comparisons records identical clauses, identical metadata and equal CNF SHA256. ",
    "target16 equals tracked round34 `encode.py` (the immediately prior round); target17 equals tracked round33 `encode.py`; target18 equals tracked round32 `encode.py`; target19 equals tracked round31 `encode.py`; target23 and target24 equal tracked round27 `encode.py`; target22 equals tracked round28; target20 equals corrected tracked round29. Each of the 40 target/sample regression comparisons records identical clauses, identical metadata and equal CNF SHA256. ")
rep("The round34 fenced bounds are `x_bound=target-1=15`, `y_bound=target-8=8`, while regression targets retain their prior values (17:16/9, 18:17/10, 19:18/11, 20:19/12, 22:21/14, 23/24:22/15).",
    "The round35 fenced bounds are `x_bound=target-1=14`, `y_bound=target-8=7`, while regression targets retain their prior values (16:15/8, 17:16/9, 18:17/10, 19:18/11, 20:19/12, 22:21/14, 23/24:22/15).")
rep('r("### 3.2 Target16 cardinality blocks and semantics across all ten m values")',
    'r("### 3.2 Target15 cardinality blocks and semantics across all ten m values")')
rep("For each m the target16 CNF was rebuilt, its x block compared literally with a fresh `CardEnc.equals(bound=15)` mtotalizer on literals 1..343 and its y block with a fresh `CardEnc.equals(bound=8)` mtotalizer on that tuple's m sorted C12 variables. ",
    "For each m the target15 CNF was rebuilt, its x block compared literally with a fresh `CardEnc.equals(bound=14)` mtotalizer on literals 1..343 and its y block with a fresh `CardEnc.equals(bound=7)` mtotalizer on that tuple's m sorted C12 variables. ")
rep("Solving the extracted x block under complete x assignments: every one of 3 selections of size 15 is SAT with model x-count 15; every one of 3 selections of size 14 and 3 of size 16 is UNSAT. ",
    "Solving the extracted x block under complete x assignments: every one of 3 selections of size 14 is SAT with model x-count 14; every one of 3 selections of size 13 and 3 of size 15 is UNSAT. ")
rep("On the extracted y block: 3 selections of size 8 are SAT with model count 8; 3 of size 7 and 3 of size 9 are UNSAT. ",
    "On the extracted y block: 3 selections of size 7 are SAT with model count 7; 3 of size 6 and 3 of size 8 are UNSAT. ")
rep("On the joint x+y blocks, (15,8) in two selection patterns is SAT with exact model counts (15,8); (14,8),(16,8),(15,7),(15,9) in two patterns are UNSAT. ",
    "On the joint x+y blocks, (14,7) in two selection patterns is SAT with exact model counts (14,7); (13,7),(15,7),(14,6),(14,8) in two patterns are UNSAT. ")
rep("Base clauses A,C,D are identical across targets16,17,18,19,20,22,23,24 for each tuple while target16 x/y blocks differ from each of the seven other targets. ",
    "Base clauses A,C,D are identical across targets15,16,17,18,19,20,22,23,24 for each tuple while target15 x/y blocks differ from each of the eight other targets. ")
rep("Fresh x blocks for target16 bound15, target17 bound16 and target18 bound17 all have 3,692 auxiliaries, 20,705 clauses and top4035 but differ pairwise in content (`target16_x_block_differs_from_target17=true`, `target16_x_block_differs_from_target18=true`, `target17_x_block_differs_from_target18=true`).",
    "Fresh x blocks for target15 bound14, target16 bound15, target17 bound16 and target18 bound17 all have 3,692 auxiliaries, 20,705 clauses and top4035 but differ pairwise in content (`target15_x_block_differs_from_target16=true`, `target15_x_block_differs_from_target17=true`, `target15_x_block_differs_from_target18=true`, `target16_x_block_differs_from_target17=true`, `target16_x_block_differs_from_target18=true`, `target17_x_block_differs_from_target18=true`).")
rep('r("| m | idx | nv | clauses | base clauses | x aux (3,692) / x clauses (20,705) | y aux | y clauses | x15/y8 | x14,16 / y7,9 |")',
    'r("| m | idx | nv | clauses | base clauses | x aux (3,692) / x clauses (20,705) | y aux | y clauses | x14/y7 | x13,15 / y6,8 |")')
rep("r(sample16_table)", "r(sample15_table)")
rep('r("| m | idx | crossers | target16 nv | nclauses | base clauses | base identical targets16-20,22-24 |")',
    'r("| m | idx | crossers | target15 nv | nclauses | base clauses | base identical targets15-20,22-24 |")')
rep('r("As additional regressions against the immediately prior encoders, the **target17** CNF was independently rebuilt at all ten m values with fresh bounds x=16 and y=9: every x block equals fresh bound16, every y block equals fresh bound9, x16 is SAT while x15/x17 are UNSAT, y9 is SAT while y8/y10 are UNSAT, and joint (16,9) is accepted while (15,9),(17,9),(16,8),(16,10) are rejected (10 controls in `control_audit.json` under `target17_regression_samples`). "',
    'r("As additional regressions against the prior encoders, the **target16** CNF was rebuilt at all ten m values with fresh bounds x=15 and y=8: every x block equals fresh bound15, every y block equals fresh bound8, x15 is SAT while x14/x16 are UNSAT, y8 is SAT while y7/y9 are UNSAT, and joint (15,8) is accepted while (14,8),(16,8),(15,7),(15,9) are rejected (10 controls in `control_audit.json` under `target16_regression_samples`). "\n    "Likewise the **target17** CNF was independently rebuilt at all ten m values with fresh bounds x=16 and y=9: every x block equals fresh bound16, every y block equals fresh bound9, x16 is SAT while x15/x17 are UNSAT, y9 is SAT while y8/y10 are UNSAT, and joint (16,9) is accepted while (15,9),(17,9),(16,8),(16,10) are rejected (10 controls under `target17_regression_samples`). "')

# ---- REPORT: section 3.3 / 3.5 / 4 / 5 / 6 / 7
rep("No target16 forced-projection positive test was performed because no a16 SAT witness is known or expected: the full-run claim is that all 16,807 target16 instances are UNSAT. The satisfiability direction of the generalized encoder is exercised by target24 (both a fresh SAT model and a forced known witness). Explicitly recorded in `control_audit.json` as `target16_forced_projection.available = false`.",
    "No target15 forced-projection positive test was performed because no a15 SAT witness is known or expected: the full-run claim is that all 16,807 target15 instances are UNSAT. The satisfiability direction of the generalized encoder is exercised by target24 (both a fresh SAT model and a forced known witness). Explicitly recorded in `control_audit.json` as `target15_forced_projection.available = false`.")
rep("Fresh PySAT mtotalizer reference totals: x bound15 on 343 lits `top_id=343`: aux3692, clauses20,705, xtop4035. For each m, y bound8 on m lits `top_id=4035+m`:",
    "Fresh PySAT mtotalizer reference totals: x bound14 on 343 lits `top_id=343`: aux3692, clauses20,705, xtop4035. For each m, y bound7 on m lits `top_id=4035+m`:")
rep("Runner `run_all.py` (generalized from corrected tracked round33): each worker builds `encode.build_instance(16, idx)`, calls `Cadical195(bootstrap_with=clauses, with_proof=True)`,",
    "Runner `run_all.py` (generalized from corrected tracked round34): each worker builds `encode.build_instance(15, idx)`, calls `Cadical195(bootstrap_with=clauses, with_proof=True)`,")
rep("For each it regenerates the target16 CNF from `encode.py`, checks SHA256 equals worker `cnf_sha256`,",
    "For each it regenerates the target15 CNF from `encode.py`, checks SHA256 equals worker `cnf_sha256`,")
rep("outputs on the tracked round27 pilot smoke and all 16,807 target16 proofs plus the fresh sample.",
    "outputs on the tracked round27 pilot smoke and all 16,807 target15 proofs plus the fresh sample.")
rep("That tracked CNF is target23-shaped, not target16; it only smoke-tests the compiled checker. The target16 idx0 pilot is separately recorded in `full/run_pilot_idx0.log`.",
    "That tracked CNF is target23-shaped, not target15; it only smoke-tests the compiled checker. The target15 idx0 pilot is separately recorded in `full/run_pilot_idx0.log`.")
rep("What is certified: for each of the 16,807 tuples, the exact target16 CNF listed by `encode.py` is UNSAT by a CaDiCaL proof checked independently by drat-trim. What bridges to mathematics: (i) tracked round22-25 WLOG normalization for partial-spread trades with a>=8 and the tracked round23 exhaustive tuple-map/sound-mix certificate; (ii) the direct-selection correspondence between target16 models and normalized partial-spread trades of size16; (iii) correctness of the tuple map/geometry (audited all16,807); (iv) PySAT mtotalizer semantics (fresh-block checks and SAT/UNSAT boundary tests across all m, for target16 and target17/target18 regression), CaDiCaL, proof conversion, xz integrity and drat-trim. ",
    "What is certified: for each of the 16,807 tuples, the exact target15 CNF listed by `encode.py` is UNSAT by a CaDiCaL proof checked independently by drat-trim. What bridges to mathematics: (i) tracked round22-25 WLOG normalization for partial-spread trades with a>=8 and the tracked round23 exhaustive tuple-map/sound-mix certificate; (ii) the direct-selection correspondence between target15 models and normalized partial-spread trades of size15; (iii) correctness of the tuple map/geometry (audited all16,807); (iv) PySAT mtotalizer semantics (fresh-block checks and SAT/UNSAT boundary tests across all m, for target15 and target16/target17/target18 regression), CaDiCaL, proof conversion, xz integrity and drat-trim. ")
rep("Items (i),(ii),(iv) are trusted/paper-level, not machine-formalized. Consequently no normalized partial-spread trade with a=16 exists, conditional on this base. This round extends machine-checked DRAT coverage to a=16 (alongside the already tracked a17, a18, a19, a20, a21, a22 and a23 DRAT results); it does not change the existing conditional minimum trade size (a24 example),",
    "Items (i),(ii),(iv) are trusted/paper-level, not machine-formalized. Consequently no normalized partial-spread trade with a=15 exists, conditional on this base. This round extends machine-checked DRAT coverage to a=15 (alongside the already tracked a16, a17, a18, a19, a20, a21, a22 and a23 DRAT results, including round34's a16 run); it does not change the existing conditional minimum trade size (a24 example),")

# report section 3.1 diagnostic uses "tracked round33 `drat-trim.c`" elsewhere? leave vendor/upstream facts.
# Report provenance paragraph marker for drat-trim source: update copied-source wording.
rep("Source copied from tracked round33 `drat-trim.c`, SHA256 `%s`, equal to tracked vendor",
    "Source copied from tracked round34 `drat-trim.c`, SHA256 `%s`, identical to tracked round33 `drat-trim.c` and equal to tracked vendor")
# README pilot says full run rewrote; fine.

p.write_text(head + tail, encoding="utf-8", newline="\n")
print("applied", len(log), "replacements; total occurrences", sum(c for c, _ in log))
for c, s in log:
    if c != 1:
        print("multi %d: %s" % (c, s))
