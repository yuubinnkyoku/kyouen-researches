# MANIFEST — three-row-q4-scan4-fo112-20261231 (0950z fast lane continuation)

Kit for scan_4@211953503751: complete enumeration of all spans s <= 211,953,503,751
with a split exponent maxf >= 4 (mult <= 200, D-cap 401). Smax is exactly the
search6@1e13 witness for mult=112, which pins the exact FO(112) together with
the completeness of this scan. Resolves 3 of the 16 open K_min=4 mults
(45, 90, 112) and updates the absence bound of the remaining 13 to 2.1195e11.

## scripts/
- ladder_scan_461k.js — engine = published ladder_scan.js
  (three-row-q4-absence-ladder-20261231) with the single change
  TRIAL_BOUND = 100000 -> 461000 (pbound(4, 211953503751) = 460,384).
  Usage: `node ladder_scan_461k.js cands|run|finish|selftest 4 211953503751 ...`.
- combo_verify.js / first_occurrence.js used UNCHANGED from
  research/experiments/three-row-q4-mult-first-occurrence-20261231/scripts/.

## output/
- report_4_211953503751.txt — engine finish report (counts, mult histogram,
  engine gates G1-G4 ALL PASS).
- analysis_4_112fo.txt — derived statistics: maxf distribution
  (4:522564 5:31289 6:1882 7:126 8:9), the nine maxf=8 spans, min-hit table,
  target outcome table (3 FOUND / 13 ABSENT), all rows of mults
  42/45/64/90/112/144 (1 span each).
- combo_verify_fo3.txt — constructive verification of FO(45), FO(90),
  FO(112) (combos/hits/selfConj = 90/45/0, 180/90/0, 224/112/0).
- engine_check_461k.txt — modified-engine evidence: selftest PASS, 1e10
  equivalence (byte-identical, in-session), witness re-factorization,
  quantitative cross-checks vs published 1e10/1e11 histograms.
- cand_4_211953503751.meta.json — candidate generation metadata
  (pbound=460384, 9567 split primes, 5256691 candidates).
- repro_check_fo112.txt — fresh-directory rerun byte-identical (cands + hits),
  3 chunks, follow-up to the initial publication.

## full hits (NOT pushed; digest + recipe)
hits_4_211953503751.txt — 28,309,582 bytes, 555,870 data rows + 1 header,
all S=0, sorted by s:
sha256 ca51bd4e3d76743a4e3c65b249bfe1174c13c454bfc372eaa9f1b51332aa9edd

Regeneration (deterministic, ~15 min total):
```
node scripts/ladder_scan_461k.js cands 4 211953503751   # 8.1s
node scripts/ladder_scan_461k.js run 4 211953503751 275  # 3 chunks, DONE, 0 unresolved
sha256sum hits_4_211953503751.txt
```
The raw candidate file cand_4_211953503751.txt (60 MB) is also not pushed
(metadata only).

## checksums
sha256 188b3ddf9e9c768bb65fe2b696ffeaaa04b3ebbb5fced06623ad99d8fdd64615 README.md
sha256 417506ad8aa59cdd3ac87ac58913920e3ac9914f436d281addbe0ca4eb97f975 scripts/ladder_scan_461k.js
sha256 21967459f919026dc68abf39b333404f4572eb2fe58304d8ad1c8fa1c1436729 output/analysis_4_112fo.txt
sha256 2e05ff55a9af63a8ca3154bdb77a7ce66475aaffa8ed2387677d541f1d5df661 output/cand_4_211953503751.meta.json
sha256 b8a4fd80c4b0270eec9ece5917d0b8837cb472cf1f08f68aa681c9620082d20f output/combo_verify_fo3.txt
sha256 6cf7c12907cd012a08aac1cee761bf23ddc2ca8dbc9cca4911e95a8f64ed6210 output/engine_check_461k.txt
sha256 45b11bd1f7f198c79eba83274b87f9e98a15f4ee891c581d3704408ee89f54cd output/report_4_211953503751.txt
sha256 3aa771ec887a5620afed0a59bec2fc1cc949a5b2b01e57920569e6d3b0194793 output/repro_check_fo112.txt

## provenance
- Continuation of the 0950z fast lane (scan_4@1e11, K8286, commits ce00ccba +
  9dd53a17). Smax chosen as the mult=112 witness recorded in the published
  search6@1e13 report (three-row-q4-mult-first-occurrence-20261231,
  output/search6_1e13_report.txt, "112@211953503751").
- Engine base: ladder_scan.js from the absence-ladder kit (0510z lane, K8278),
  re-fetched from the published path after an environment reset mid-session;
  selftest input search11_dump.txt = search11_1000000000000000.txt from the
  K8270 kit (205 rows).
- Reference histograms for the quantitative cross-checks: 1e10 kit
  (commit 925dea50, K8285) and 1e11 kit (commit ce00ccba, K8286).
- maxf >= 10 absence below Smax: published scan_10@1e17 smallest row
  2,176,072,747,695 > 211,953,503,751 (firsthand filter this session,
  recorded in the 1e11 kit output/hits10_filter_1e11.txt).
