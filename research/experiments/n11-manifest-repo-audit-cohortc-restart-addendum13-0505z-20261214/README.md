# cohort C manifest-repo audit — restart addendum 13 (0505Z, 2026-12-14, long-term lane)

Same-session continuation of addendum 12 (commit de3a59c2). This
stretch closed four more scopes (idx 190-193) in the e12/e13/e14 kit
family: two by the standard runner, two by manual variant-A /
inputs-section closure with verification transfer.

**Standard 11x11 empty board: UNKNOWN. This audit is kit-transport
integrity verification only; it re-runs no search, consumes no
verdicts; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. nodes are df-pn ledger counts,
not win/loss distance.**

## idx 190 (e12-lmm-realization-second-host-reexec-0345z-20261210) — closed, clean

Runner: 6 rows, 6 OK.

## idx 191 (e13-constructive-points-20261210) — closed, manual variant-A + transfer

- Same manifest family as idx 187/189 (path-first, title header,
  inputs section "identical to e11 + e12", trailing annotation).
- 6 kit rows fetched directly this session: 6/6 OK.
  scripts/e11_corelock.js transfers from idx 187 (identical pin
  41291ee2...). The 9 input rows transfer: 8 from the idx 187
  inputs audit (e10.log via idx 185; 7 e3 referents fetched
  directly) and e12.log from idx 189 (identical pin f13a903a...).
- Result: **16 OK + 3 BENIGN-UNPARSED** (title, inputs header,
  trailing note). No defects.

## idx 192 (e13-constructive-points-second-host-reexec-0440z-20261210) — closed, clean

Runner: 6 rows, 6 OK.

## idx 193 (e14-primitive-criterion-20261210) — closed, mixed standard + inputs section

- Mixed manifest: the 8 kit rows (scripts, output/run1+run2,
  README.md) are standard-format and were verified OK by the
  runner (8/8). The 9 "inputs (pinned in script S0/S7pre)" rows
  are external-referent pins the runner records as kit-relative
  MISSING; all 9 are already verified by transfer (8 via the
  idx 187 inputs audit, e12.log via idx 189 — identical pins).
- Result: **17 OK + 4 BENIGN-UNPARSED** (title, inputs header,
  2-line trailing annotation). No defects.

## Files

- `output/audit-rows-idx190-193.jsonl` — four final records
  (190/192 runner finals; 191/193 manual closures with
  variantReaudit provenance).
- `output/variant-rows-idx191-va.json` — idx 191 resolved rows.
- `output/variant-rows-idx191-direct.json` — the 6 direct kit
  fetches (idx 191).
- `output/variant-rows-idx193-va.json` — idx 193 resolved rows
  (kit rows + input pins with transfer evidence).
- `output/state-cohortc-v2-0520z.txt` — done idx list (161),
  heavy list (33). Resume point: idx 194 fresh.

done 161/309, heavy 33 deferred.
