# n11 20418 lane completion kit: third-party full-face xcheck (1435Z), 2026-12-13

Independent third-party verification of the class-20418 lane completion kit
(`n11-20418-lane-completion-1410z-20261213`, commits d33022bd + 9a628240,
published 14:12Z by the 1230z owner session). Verifier: 1435z long-term-lane
session, independent container. The lane container / knowledge mount were NOT
reachable (scheduled task, no desktop app): every check below derives from
the published repo files alone, which is exactly what the in-repo gather
(16513 kit pattern) was designed to enable.

## Method

- All 17 kit files fetched via GitHub API; **git blob SHA-1 17/17 byte-exact**
  against the repo tree listing before any parsing.
- `scripts/xcheck_20418.py <kit-dir>` (this kit) re-derives everything from
  the kit's own files and prints the transcript in `output/`.
- Partner pin values are the in-repo 1100z 7pins kit values
  (`n11-20418-7pins-partner-verify-thirdparty-1100z-20261213`), themselves
  verified there against partner lane raws.

## Result: 27/27 PASS

- **V0** gather parse walk: 728 sections, declared sizes exact, no
  gaps/trailing bytes, sorted + unique; lane output dir reconstructed.
- **V1** MANIFEST-sha256 16/16.
- **V2** the kit's own `verify_gather_parse_exact.py` re-run:
  PARSE_EXACT_OK 728.
- **V3** consolidate re-derivation (own implementation, from per-pass
  sections): raw-gate-passes (84,940 B), raw-third (16,594 B), raw-k18cal
  (862 B) all byte-identical to the published outputs AND to the same-named
  gather sections.
- **V4** independent from-scratch assembler: results-gate-20418.csv
  **byte-identity** (5,046 B); win=2 (r8203, r8238) loss=57 indef=0;
  two-impl agreement 59/59; key/legal re-derived from third lines.
- **V5** invariants: .done/.third.done markers 59/59 match the CSV;
  **r8216 15M-INDET -> 30M escalation** decisive (30M 4/4 LOSS @17,588,878,
  third pair @60M @20,812,524, log escalation line present); all other 58
  rows decisive at 15M; all 242 .err files empty; k18cal pins
  gate pp1/pp2 `88,0,15000000,2,2794769` + third `2,3206199,1825665`;
  log START key/legal vs third-derived 59/59; log gate/third node lines
  59/59 (escalation-aware); DONE banner 14:10:42Z; initial START banner
  10:07:28Z with pinned bins; 5 START banners (pids 414/997/393/2268/1122);
  134 SKIP re-scan lines; **seven pins discharge node-exact** vs the 1100z
  partner values (r8203=r817, r8205=r1997, r8225=r6715, r8232=r6832,
  r8238=r907, r8248=r6894, r8252=r6952 forward anchor to the 20423 lane).
- **V6** the kit's own assembler and consolidate scripts re-run (paths
  patched, facts synthesized from gather third lines): CSV byte-identity,
  verify-report BAD=0, raws byte-identity.

## Errata / observations (kit files unchanged)

1. **"restarts=5" prose (README + commit messages)**: the lane log has 5
   `LANE20418_START` banners = 1 initial launch + 4 restarts
   (11:16 / 12:07 / 12:40 / 13:31). The count "5" evidently counts starts,
   not restarts. Machine outputs unaffected.
2. **r8216 escalation not called out in README prose**: "59 rows all
   15M gate 4/4 node-exact" is literally true (r8216's four 15M passes are
   node-exact INDET), but r8216 in fact resolved only at the 30M gate
   (cap=30000000 in the CSV, escalation line in the log). The CSV/log/
   gather record it correctly; only the README summary sentence does not
   mention it. Documentation completeness note, not a value error.

## Reproduce

```sh
git clone <repo> && cd kyouen-researches
python3 research/experiments/n11-20418-completion-xcheck-thirdparty-1435z-20261213/scripts/xcheck_20418.py \
  research/experiments/n11-20418-lane-completion-1410z-20261213
# expect: TOTAL: 27/27 PASS
```

## Addendum (same session): partner-CSV cross-check, 3/7 pins upgraded to fully in-repo

`scripts/partner_csv_crosscheck.py` re-derives 3 of the 7 pin pairs from
the in-repo partner lane completion CSVs (themselves dual-assembler
byte-identity-verified artifacts) instead of the 1100z kit constants:

- r8252=r6952 vs `n11-20423-lane-completion-1000z` CSV: ALL MATCH
  (key 1155173304437309441:131072, legal 102, LOSS(2) gate @6,857,128,
  third 2 @8,107,003) -- the 20423 forward anchor is now closed from
  in-repo data on BOTH sides.
- r8248=r6894 vs `n11-20417-lane-completion-0815z` CSV: ALL MATCH
  (LOSS(2) gate @7,381,639, third 2 @8,632,350).
- r8232=r6832 vs `n11-19299-lane-completion-0758z` CSV: ALL MATCH
  (LOSS(2) gate @5,752,841, third 2 @6,767,729).

In all three the duplicate keys are identical on both sides, and the only
field that differs is third_cap (fresh pair at 2x the gate-resolving cap
per noderatio-v3; result/nodes identical either way). The remaining 4
pins (r817/r1997/r6715/r907, classes 16901/16686/18683/19749) have no
in-repo partner CSVs (pre-raw-publication lanes) and stay covered by the
1100z kit's partner-raws verification record. Transcript:
`output/partner-csv-crosscheck-1435z.txt` (3/3 ALL MATCH).

## Epistemic state

Standard 11x11 empty board remains **UNKNOWN**. No verdicts consumed; all 59
rows adoption-pending scratch; WIN/LOSS adjudication is chain-owner only.
Nodes are df-pn ledger counts, not distances. This xcheck verifies kit
integrity, internal consistency and reproducibility; it does not re-run the
search (pinned binaries and the probe worklist are outside the repo).
check.py/build.py not run (no repo checkout; n11-lane convention).
