# cohort C manifest-repo audit — restart addendum 14 (0510Z, 2026-12-14, long-term lane)

Same-session continuation of addendum 13 (commit 84078478). This
stretch closed idx 194 and idx 195 (e14 cross-session / second-host
reexec kits).

**Standard 11x11 empty board: UNKNOWN. This audit is kit-transport
integrity verification only; it re-runs no search, consumes no
verdicts; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. nodes are df-pn ledger counts,
not win/loss distance.**

## idx 194 (e14-primitive-criterion-cross-session-reexec-0550z-20261210) — closed, full transfer

- Mixed manifest (26 rows): 6 standard kit rows verified OK by the
  runner (6/6, including verify/input-pins-verified.txt and
  verify/determinism-check.txt); a "Re-executed kit" section of 7
  indented+annotated rows pinning the ORIGINAL e14 kit files with
  pins identical to idx 193's verified kit rows (transfer); the 9
  external input rows (same pins as idx 193/187/185/189, transfer);
  4 header/annotation rows (benign).
- Result: **22 OK + 4 BENIGN-UNPARSED**. No defects; zero
  additional fetches for the transferred rows.

## idx 195 (e14-primitive-criterion-second-host-reexec-0535z-20261210) — closed, clean

- Runner: 9 rows = 6 OK + 3 UNPARSED; the 3 UNPARSED rows are the
  title header and two annotation lines carrying no pins (benign).

## Files

- `output/audit-rows-idx194-195.jsonl` — two final records (194
  manual transfer closure; 195 runner final).
- `output/variant-rows-idx194-va.json` — idx 194 resolved rows
  (kit rows + reexec rows + input pins with transfer evidence).
- `output/state-cohortc-v2-0510z.txt` — done idx list (163),
  heavy list (33). Resume point: idx 196 fresh.

done 163/309, heavy 33 deferred.
