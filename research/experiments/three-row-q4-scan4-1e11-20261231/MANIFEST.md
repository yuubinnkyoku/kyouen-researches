# MANIFEST — three-row-q4-scan4-1e11-20261231 (0950z fast lane)

Kit for scan_4@1e11: complete enumeration of all spans s <= 1e11 with a split
exponent maxf >= 4 (mult <= 200, D-cap 401). Extends the 1e10 kit
(three-row-q4-scan4-1e10-20261231, K8285) by one order of magnitude using a
single-line engine modification (TRIAL_BOUND 100000 -> 316300), with
equivalence evidence (selftest, pell60 MATCH-60/60, byte-identical 1e10 rerun).

## scripts/
- ladder_scan_1e11.js — engine = published ladder_scan.js
  (three-row-q4-absence-ladder-20261231) with the single change
  TRIAL_BOUND = 100000 -> 316300. Diff is exactly one line; all other code
  byte-identical. Usage: `node ladder_scan_1e11.js cands|run|finish|selftest|pell60 4 100000000000 ...`.
- gates_11.js — external gates: G5 census cross (29 first occurrences),
  G5b quantitative counts vs census multCounts, G3neg (maxf <= 9, Pell k<=14
  and s=1 absent), G7 (published 1e10 hits row-for-row subset), G8 (12 known
  FOs == min-hit), G6 (sortedness + target outcomes).
  Usage: `LADDER_WORK=. node gates_11.js` (requires ladder_scan_1e11.js
  in the same directory and hits_4_100000000000.txt in LADDER_WORK).
- combo_verify.js / first_occurrence.js used UNCHANGED from
  research/experiments/three-row-q4-mult-first-occurrence-20261231/scripts/.

## output/
- report_4_100000000000.txt — engine finish report (counts, mult histogram,
  engine gates G1-G4 ALL PASS).
- analysis_4_1e11.txt — derived statistics: maxf distribution
  (4:251707 5:15037 6:913 7:58 8:4), the four maxf=8 spans, per-mult counts
  split at 1e9/1e10/1e11, min-hit table, all rows of the 3 new mult classes
  (60: 70 spans, 120: 5, 160: 15).
- targets_4_1e11.txt — the 20 open K_min=4 mults: 16 absence bounds
  1e10 -> 1e11, 4 FOUND (60, 80, 120, 160).
- combo_verify_new3.txt — constructive verification of the 3 new first
  occurrences (combos/hits/selfConj = 120/60/0, 240/120/0, 320/160/0).
- gates_11_output.txt — external gates log (ALL PASS).
- engine_check_1e11.txt — modified-engine equivalence evidence.
- hits10_filter_1e11.txt — firsthand re-filter of published scan_10@1e17
  (blob c0155a1d...) for s <= 1e11: 0 rows, min row 2176072747695.
- cand_4_100000000000.meta.json — candidate generation metadata
  (pbound=316227, 6781 split primes, 2480107 candidates).
- repro_check.txt — fresh-directory rerun byte-identical (cands + hits),
  single 274.4s chunk, follow-up to the initial publication.

## full hits (NOT pushed; digest + recipe)
hits_4_100000000000.txt — 13,280,969 bytes, 267,719 data rows + 1 header,
all S=0, sorted by s:
sha256 24adf2424acf766cf3b66c79c21c0284ed2df4954129fcaef6b0ec213c77929b

Regeneration (deterministic, ~5 min total):
```
node scripts/ladder_scan_1e11.js cands 4 100000000000   # 2.9s
node scripts/ladder_scan_1e11.js run 4 100000000000 7200  # ~285s, DONE, 0 unresolved
sha256sum hits_4_100000000000.txt
```
The raw candidate file cand_4_100000000000.txt (29.5 MB) is also not pushed
(metadata only).

## checksums
sha256 0f468c8dce8c37bfcb1b90960edbe92327f01c785512c966713581dd0456bd18 README.md
sha256 567aa9bc4845cd80781e2de18e015ca43bc810c15d0efa0d76e62c4502e370ea scripts/gates_11.js
sha256 355a48d3bb556b1c31a82af4dadc564c8d22120cf013777e6f98683824add496 scripts/ladder_scan_1e11.js
sha256 e83cf4390b36146d45ef09ba09d008013295eb1e5fe6320a420466c7fbb20f63 output/analysis_4_1e11.txt
sha256 6f0928ed0dc7d9e9eadd377f92917df05fb3c896be6a8df3a55c67b9ef649158 output/cand_4_100000000000.meta.json
sha256 9d729744f40b594c03ffb6d4e8bae4f18d9520dc3235393cbe81875de3832060 output/combo_verify_new3.txt
sha256 7ad567043d66f5c537fc05a217426faaeee2626401bdc38a3942007b059f8a96 output/engine_check_1e11.txt
sha256 60ec3970fbc81b525dbc5e361b3cad16e2e1728139e0063780ae32b4742423f9 output/gates_11_output.txt
sha256 89b6cc79b8177e868c532200bbe67c74f0ab502faa07aa4c8be7f3a7981bf1a5 output/hits10_filter_1e11.txt
sha256 fbf805ac69d65f73386516a7b2b2560760095ad091443e01e5656327ce0ae398 output/report_4_100000000000.txt
sha256 acfea47fdadf60f6b879e04cca5934724a9f39a159c8ac6f363e93e5ca4463ab output/targets_4_1e11.txt
sha256 127d24c85fe8d57614e126213cdce211db608f61a0ed2ebf2388eb65f9ae3cb7 output/repro_check.txt

## provenance
- Declared in research/log/2026-12-31-0950z-fast-lane-scan4-1e11-declaration.md
  (commit 095f2920, publish-then-execute; K8286 reserved there).
- Engine base: ladder_scan.js from the absence-ladder kit (0510z lane, K8278),
  selftest input search11_dump.txt = search11_1000000000000000.txt from the
  K8270 kit (205 rows). pell60 published table from the same kit
  (regenerated table byte-identical, MATCH-60/60).
- 1e10 reference outputs: three-row-q4-scan4-1e10-20261231 (commit 925dea50,
  K8285); G7 subset check and the 1e10 equivalence rerun both used its
  published hits (blob 8b9d4ebd03df4a2536e431dab65a79b588385f7b).
- Census cross data: K8281 kit census_1e9.txt (independent root-sieve engine).
- scan_10@1e17 published hits (absence-ladder kit, blob c0155a1d4d645029279ff36b341faca937d60dfa)
  re-filtered in-session for s <= 1e11: 0 rows (exhaustive for maxf >= 10
  <= 1e17), giving the maxf <= 8 corollary together with this scan's maxf
  histogram.
