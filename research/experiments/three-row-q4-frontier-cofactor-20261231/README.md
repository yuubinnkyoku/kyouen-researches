# three-row-q4-frontier-cofactor-20261231 (1440z fast lane, takeover of 1000z scope A+B)

3xM q=4: cofactor-filter first-occurrence / absence-bound runs for the 21 mult
values declared by the 1000z frontier lane (e68e5917, 09:48:55Z) and taken over
by this lane per the 2-hour bar convention. Declaration:
`research/log/2026-12-31-1440z-fast-lane-frontier-mults-cofactor-takeover-declaration.md`
(commit f17136cd).

**Status: EXECUTION IN PROGRESS.** This kit is published incrementally
(publish-then-execute, reset-resilient): controls and scripts first, then each
production output as it completes. The results table below is updated as
groups land. The engine is the published cofactor-filter engine v2
(`three-row-q4-cofactor-filter-20261231/scripts/engine.js`,
sha256 3f4183c32b551711e03dba1f3b6639669bc215e156df000aaae25a738ab218cc),
used unmodified; it is NOT republished here. The kit scripts reused for
constructive verification (`combo_verify.js`, `first_occurrence.js`) are the
published ones in `../three-row-q4-mult-first-occurrence-20261231/scripts/`.

## Scope (from the 1000z declaration; caps identical)

| mult | K_min | cap | ladder row at declaration |
|-----:|------:|----:|--------------------------|
| 49 | 6 | 1e20 | absent<=1e15 (scan_6@1e15) |
| 98 | 6 | 1e20 | absent<=1e15 (scan_6@1e15) |
| 196 | 6 | 1e20 | absent<=1e15 (scan_6@1e15) |
| 55 | 10 | 1e21 | absent<=1e17 (scan_10) |
| 77 | 10 | 1e24 | absent<=1e17 (scan_10) |
| 65 | 12 | 1e23 | absent<=1e19 (scan_12) |
| 175 | 6 (table) | 1e23 | absent<=1e15 (scan_6@1e15) |
| 91 | 12 | 1e27 | absent<=1e19 (scan_12) |
| 51, 85, 102, 119, 153, 170 | 16 | 1e25 | absent<=1e20 (scan_16) |
| 57, 95, 114, 133, 171, 190 | 18 | 1e27 | absent<=1e21 (scan_18) |
| 152 | 18 | 1e27 | absent<=1e22 (scan_18) |

Method: per-mult complete enumeration with the cofactor-filter engine
(equivalent coverage of all s <= cap for the target mult; see the 1135z kit
README for the ordering-fold bound proof sketch). scan side-products (first
occurrences of non-target mults) are out of scope.

## Results

| mult | cap | result |
|-----:|----:|--------|
| 98 | 1e20 | **FOUND s = 995791058272539819** (first occurrence; 142 occurrences <= 1e20) |
| 196 | 1e20 | **FOUND s = 307855245026559045** (first occurrence; 57 occurrences <= 1e20) |
| 55 | 1e21 | **FOUND s = 36613305735431928987** (first occurrence; 29 occurrences <= 1e21) |
| 77 | 1e24 | **FOUND s = 5414778898720711103496** (first occurrence; 14 occurrences <= 1e24) |
| 65 | 1e23 | **FOUND s = 17053537514644568138013** (first occurrence; 9 occurrences <= 1e23) |
| 91 | 1e27 | **FOUND s = 34623309731414550746819031** (first occurrence; 34 occurrences <= 1e27) |

All six are new first occurrences: each previous ladder bound (absent <= 1e15
for 98/196, 1e17 for 55/77, 1e19 for 65/91) is below the winner, and the
engine enumeration is complete for s <= cap. Winner factorizations (of s^2+8):

- mult 98: 17^6 · 41^6 · 11622353 · 744124688737  (D = 196, S = 0)
- mult 196: 17^6 · 41^6 · 313 · 1042849 · 2532390521  (D = 392, S = 0)
- mult 55: 17^10 · 41^4 · 235316967819434216993  (D = 110, S = 0)
- mult 77: 2^3 · 17^10 · 41^6 · 382718199223720821817  (D = 154, S = 0)
- mult 65: 17^12 · 41^4 · 176647086310364110938737  (D = 130, S = 0)
- mult 91: 17^12 · 41^6 · 433158623413591938097427369  (D = 182, S = 0)

Run stats (output/prod_g1_98_196_55_77_65_91.txt): 55 groups, 926,221 tuples,
3,728,367 candidates, 6,778 fully factored, 285 hits; ~7 min wall.

Three-way verification of all six winners (output/verify_fo_g1.txt,
output/verify_sympy_g1.txt): engine closed form; sympy factorint
independent factorization + closed-form recomputation (all D/S/mult match);
constructive spanCombosBig verification with G1-G4 gates (combos = D,
hits = mult, selfConj = S, canonical equation + bounds + distinctness for
every hit) — all PASS.

Remaining scope (49 @ 1e20; B: 51/85/102/119/153/170 @ 1e25,
57/95/114/133/152/171/190 @ 1e27; 175 @ 1e23): executing, results appended
here as groups complete.

## Verification gates

1. `engine.js selftest`: 35 checks PASS (re-verified on the local execution
   copy, byte-identical to the published engine by sha256).
2. **Negative control** (output/control_neg_21mult.txt, full file published):
   all 21 mults at their current ladder bounds (49/98/196/175@1e15,
   55/77@1e17, 65/91@1e19, 51/85/102/119/153/170@1e20, 57/95/114/133/171/190@1e21,
   152@1e22) → 0 hits, all ABSENT, consistent with the ladder.
3. **Positive control** (output/control_pos_s0only_extract.txt; full file
   sha256 2a9f24e9f06b878fb106100eea3b3b2637cdc146625752cc1beefa02c4db7957,
   s0only mode): 8/8 known first occurrences reproduced exactly —
   22@70399707668469, 26@6469164347693595, 33@28822504715872107,
   35@674227909592904, 42@158512925985, 56@9098353151, 70@303986011051617,
   126@73279847655963. 2m16s wall.
4. Reproducibility: engine is deterministic; each production output is
   re-executed and checked byte-identical before its rows are promoted.
5. Any new first occurrence gets three-way independent verification:
   engine closed form; sympy `factorint` recomputation; constructive
   `spanCombosBig` verification via scripts/verify_fo_frontier.js
   (G1-G4 input gates + combo gates). Smoke-tested on the published
   mult=105 winner (constructive re-verification PASS).

## Generated areas

README.md / research/knowledge/generated/ not edited. check.py / build.py
not run (PC unreachable, standard disclosure).