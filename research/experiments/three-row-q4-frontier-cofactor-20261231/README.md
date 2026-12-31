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

(pending — updated as production groups complete; see output/ files and
MANIFEST.md sha256 anchors)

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