# n11 5160 dup-rows assembly: results-gate-5160.csv (1 dup row) + two-way 55-row published-record agreement (0800z long-lane, 2026-12-18)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** The 1 assembled row is
  adoption-pending scratch. WIN/LOSS adjudication is chain-owner only.
- `verdict` values (1/2) are **per-row df-pn engine results at a cap**,
  NOT board verdicts. 1 = WIN, 2 = LOSS.
- **No new measurements.** Assembly + audits only, from data already
  published on public main. check.py / build.py NOT run (no repo
  checkout; convention disclosure). PC unreachable (scheduled task):
  no mount, no bank, no measurement runs.

## What this is

The completed class-5160 lane (167th lane, `LANE5160_DONE`
2026-12-09T10:10:31Z, 55/55 rows r1396-r1450, gate 41 WIN / 14 LOSS /
0 INDET, third 40 WIN / 13 LOSS / 2 INDET, two-impl closed 53/53
resolved-third rows, closeout preverify 174 OK / 0 BAD) published its
raws only on the mount. No `results-gate-5160.csv` exists on public
main (search_code 0-hit confirmed at fetch time), so class 5160 sat
**fully `unmeasured` (0/55)** in the refreshed public ledger (0520z
and 0700z editions) despite being completely measured -- the same
assembly gap class 8583 was in before the 0650z dup-rows kit (commit
014263af).

This kit closes the gap for the **1 dup-key row whose partner is now
measured**: r1415 == r2558 (class 8247). The partner was measured by
the 222nd class-8247 lane harvest kit (1420z 2026-12-16), which itself
discharged the r1415 backward-pin obligation with **PIN_CHECK PASS=10
BAD=0** (`scripts/check_r2558_pin.sh`, `output/pin_run1.txt`). The
preverify S8 byte-check obligation ("activates upon partner
measurement") is therefore **discharged with zero conflict**: the two
independent measurements agree node-exact on gate and third.

The other 2 dup rows (r1416 == r3625, r1430 == r2464) have partners
still **UNMEASURED** in the 0700z ledger, and the remaining 52 rows
have worklist-unique keys that exist only in the mount-side
probe-worklist (sha256 202992f5...). Both groups are **disclosed as
not-assemblable from public main** (`output/not-assemblable-disclosure.txt`).
A mount-access session publishing a rows-facts file for rows
r1396-r1450 would close the remaining 54.

## Headline results

- **`output/results-gate-5160.csv`**: 1 row, standard schema
  `row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,third_cap,third_pair`:
  `1415,1153485897669279744:0,86,15000000,1,4318696,1,5010375,15000000,identical`
  (WIN, two-impl closed, pair-identical thirds).
- **Two-way published-record agreement, all 55 rows**: the closeout
  preverify transcript (1025z 2026-12-09, 174 OK, sha256 d7af017c...)
  and the 0830Z planalign census snapshot's 5160 lane section (55 gate
  + 55 third .done markers) agree **55/55 on gate (verdict, nodes,
  cap) and third (verdict, nodes, cap, pair-state)** -- recorded per
  row in `output/two-way-55rows.txt`. Whole-class published-data
  consistency, beyond the 1 assembled row.
- **Node-exact partner cross-check**: 5160's r1415 (preverify +
  census) == 8247's r2558 (results-gate-8247.csv, sha256 1c8dfa43...)
  on gate (1 @ 4,318,696 @ 15M) and third (1 @ 5,010,375 @ 15M,
  pair-identical/identical -- same state, vocabulary mapped
  explicitly in the audit). **Zero WIN/LOSS conflicts.**
- **Published backward-pin discharge consumed**: the 8247 harvest
  kit's `pin_run1.txt` (PASS=10 BAD=0) and `check_r2558_pin.sh`
  header pin (key 1153485897669279744:0, legal 86) independently
  establish the key/legal and the full-line third identity
  (quads=95670, ttOverwrites=938372, memoPower=22, memo hits
  2,788,918).
- **Audit battery: 49 PASS / 0 FAIL, exit 0, byte-deterministic**
  (three runs byte-identical). Every consumed input sha256-verified
  against its publishing kit's MANIFEST-sha256 (A0, 13/13).
- **Ledger projection** (for the next refresh, not applied here):
  class 5160 unmeasured -> win_hit with 1/55 rows measured (1W/0L);
  measured rows 3,197 -> 3,198.

## Inputs (all sha256-pinned in the script, A0)

- 5160 closeout preverify kit (`n11-5160-closeout-preverify-20261209`):
  preverify-output.txt d7af017c...
- 0830Z planalign census snapshot parts 1-6 (same pins as the 0650z
  8583 kit): 08547d4d... / e6cdfedd... / 17fb6869... / 35ed2112... /
  79b7bdf2... / 2ea80d0a...
- 8247 lane harvest kit (`n11-8247-lane-harvest-1420z-20261216`):
  results-gate-8247.csv 1c8dfa43..., pin_run1.txt 0c6f4816...,
  check_r2558_pin.sh a18cdd3c...
- 0700z ledger refresh kit (this session, commits 285c0772 + 739e8f54):
  ledger-measured-rows.csv 6a677b06... (3,197 rows),
  class-health-refresh.csv 6308d881...
- class-planner.csv 73d89c3b... (CRLF blob; tile audit only)

## Own-bugs (audit-code only, fixed pre-publication, disclosed)

All 5 were caught by the audit battery itself or by crashes before any
passing run; the assembled row value was pinned byte-exact by audit
A7 from the first run and never changed:

1. census-snapshot.part6of6 pin transcription typo (caught by the A0
   sha mismatch check working as designed);
2. ledger `sources` field index off-by-one (IndexError crash, not
   silent);
3. ledger `decisive_cap` index pointed at `serving_class` in the A5
   gate comparison (crashed upstream before any comparison ran);
4. class-health regex group count 12 -> 11 (row-not-found, not a
   false pass);
5. third pair-state vocabulary (`pair-identical` in 5160-side records
   vs `identical` in the results-gate/ledger schema) needed an
   explicit map, not a naive equality.

## Resume notes

- r1416 == r3625 and r1430 == r2464 assemble the moment their
  partners' classes publish measurements (preverify S8 pins:
  r1416 gate `1 4005442 15000000`, r1430 gate `1 3826299 15000000`).
- The 52 worklist-unique rows need a mount-side rows-facts publication
  (the `rows7781-7839-facts.txt` pattern).
- r1399 / r1449 thirds are INDET at the 30M protocol cap (gate-decided
  rows); high-cap battery is chain-owner work.
- The next public ledger refresh consumes results-gate-5160.csv
  automatically (59th source).
