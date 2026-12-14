# cohort C manifest-repo audit — restart addendum 12 (0505Z, 2026-12-14, long-term lane)

Same-session continuation of addendum 11 (commit 44929b60). This
stretch closed five scopes (idx 185-189): three by the standard
runner (e10/e11 second-host reexec kits, all clean) and two by a
manual variant-A closure with external-inputs verification
(e11-corelock-realization, e12-lmm-realization).

**Standard 11x11 empty board: UNKNOWN. This audit is kit-transport
integrity verification only; it re-runs no search, consumes no
verdicts; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. nodes are df-pn ledger counts,
not win/loss distance.**

## idx 185 (e10-census-closedform-20261210) — closed, clean

Runner: 6 rows, 6 OK.

## idx 186 (e10-census-closedform-second-host-reexec-0120z-20261210) — closed, clean

Runner: 6 rows, 6 OK (includes verify/input-pins-verified.txt and
verify/determinism-check.txt).

## idx 187 (e11-corelock-realization-20261210) — closed, manual variant-A + inputs

- Manifest is path-first (VARIANT-A) with a title header: the
  standard runner records all 13 rows UNPARSED; the variant-A
  re-audit verified the 3 kit rows OK (kit-relative fetch).
- The 8 "inputs (pinned in script S0)" rows are external-referent
  pins, not kit files. Resolution: e10.log transfers from idx 185
  (identical pin b464a9b9..., both e10.log rows verified OK there);
  the 7 e3 inputs (branches_110.txt, e3_analysis.log,
  e3_search-1..5.log) were located via the second-host kit's
  published verify/input-pins-verified.txt (idx 186, itself
  pin-verified OK) in the e3-neither-patterns kit and fetched
  directly: 7/7 OK.
- Result: **11 OK + 2 BENIGN-UNPARSED** (title header, inputs
  section header). No defects.

## idx 188 (e11-corelock-second-host-reexec-0158z-20261210) — closed, clean

Runner: 6 rows, 6 OK.

## idx 189 (e12-lmm-realization-20261210) — closed, manual variant-A + inputs transfer

- Same manifest family as idx 187 (path-first, title header,
  inputs section "identical to e11", trailing annotation line).
- 5 kit rows fetched directly this session: 5/5 OK.
  scripts/e11_corelock.js transfers from idx 187 (identical pin
  41291ee2..., verified OK there). The 8 input rows transfer from
  the idx 187 inputs audit (identical pins).
- Result: **14 OK + 3 BENIGN-UNPARSED** (title, inputs header,
  trailing note). No defects.

## Notes

- New manifest sub-form recorded: VARIANT-A with an external
  "inputs (pinned in script S0)" section whose pins refer to files
  in other kits (e3/e10). The input pins are reproducibility
  pins, not kit-content claims; they were verified against their
  referents this session.
- The second-host kits publish their own input-pin verification
  (verify/input-pins-verified.txt), which independently documents
  the same pins (and the e9.log char-vs-byte em-dash note).

## Files

- `output/audit-rows-idx185-189.jsonl` — five final records
  (185/186/188 runner finals; 187/189 manual closures with
  variantReaudit provenance).
- `output/variant-rows-idx187-va.json` — idx 187 resolved rows
  (kit rows + input pins with referents).
- `output/variant-rows-idx187-inputs.json` — the 7 e3 referent
  fetches.
- `output/variant-rows-idx189-va.json` — idx 189 resolved rows.
- `output/variant-rows-idx189-direct.json` — the 5 direct kit
  fetches.
- `output/state-cohortc-v2-0505z.txt` — done idx list (157),
  heavy list (33). Resume point: idx 190 fresh.

done 157/309, heavy 33 deferred.
