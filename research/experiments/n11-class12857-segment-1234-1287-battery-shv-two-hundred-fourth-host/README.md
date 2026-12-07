# n11 204th host: second-host verification of the 193rd kit (class-12857 segment 1234-1287 battery)

Experiment date: 2026-12-07 (~16:15-16:5xZ session). The 193rd kit
(published by the 193rd-host session, commits `abf259eb` / `4eaf1622`
/ `652c7ead`) measured probe-worklist rows 1234..1287 (54 rows, all
serving_class 12857) with 4 fresh-cold gate passes per row at 15M
(4/4 INDET escalating to 30M) and a pinned third_impl A/B pair at the
resolving cap, resolving 53/54 rows (5 WIN r1234/r1272/r1275/r1278/
r1282, 48 LOSS, r1254 fully-INDET at the lane caps). This kit
re-verifies that publication on an independent host without
re-running any search: every published aggregate is re-derived from
the raw transcripts in a byte-exact mirror of the 193rd kit.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (12857
included) are UNKNOWN at all times. No verdict is consumed by this
verification; all rows remain adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.**

## Mirror intake (zero manual transcription)

- All 69 kit files fetched from live main via the GitHub App
  connector and written through a sentinel-delimited pipe (no manual
  retyping). `MANIFEST-sha256`: 68/68 file hashes exact, README pinned
  hash exact; MANIFEST self-hash pinned
  `90ee21c58e78aaf5309d2987b623411fbd8c30058009548cf58d4464a293eb53`.
- Working directory staged under the persistent knowledge mount from
  the start (the ~15:54Z environment reset destroyed an earlier
  non-persistent mirror for the 202nd kit; lesson applied here).

## Re-derivation from raw transcripts (19 gates, ALL PASS)

- k18cal: 2 passes node-exact `88,0,15000000,2,2794769`, third
  prefix `third,k18cal,5,88,88,2,3206199,1825665`, k18 input pin
  exact.
- Gate transcripts: 896 tagged lines; per row a 15M block of 4
  node-exact passes; the two 15M-INDET rows (r1234, r1254) carry an
  additional 30M block of 4 node-exact passes; keys/legal vs facts
  54/54; INDET replays have result=0 and nodes=budget.
- Third transcripts: 110 tagged lines; 53 resolving A/B pairs
  node-identical on all fields except the A/B tag and wallS; INDET
  probes carry `runlimit:cap`; r1248 is the third-only escalation
  (gate resolved at 15M, third pair resolved at 30M); r1254 has
  A-only INDET probes at both caps and no resolving pair.
- Two-implementation agreement 53/53 (gate verdict == third verdict;
  r1254 excluded exactly as the kit report states).
- `results-gate-12857.csv` re-derived line-by-line from the
  transcripts + facts and compared byte-exact (55 lines; r1254's
  None fields reproduced).
- `verify-report-12857.txt` re-derived field-exact: win=5 loss=48
  indef=1, win_rows=[1234, 1272, 1275, 1278, 1282],
  indef_rows=[1254], two_impl 53/53, BAD=0.
- WIN rows: list pinned; r1234 node-exact vs the published values
  (gate 16,188,689 @ 30M, third 18,925,573 @ 30M).
- r1254 fully-INDET record re-checked: gate 4/4 INDET at 15M and 30M
  (nodes=budget), third A-only INDET at both caps, no B lines, CSV
  None fields. (Its 100M resolution belongs to the 194th kit and is
  out of scope for this kit's records.)
- Cross-segment duplicate rows re-measured fresh and node-exact vs
  the README pins: r1264=r560 (third 2,611,493 / expansions
  1,564,870 / ttOverwrites 12270), r1271=r613 (third 2,052,695 /
  expansions 1,176,321 / ttOverwrites 1302).
- Lane log: exactly 4 LANE12857_START banners (pids 3653 / 6448 /
  403 / 12496, pins on every banner), 52 "15M 4/4 node-exact" lines
  + 1 "30M 4/4 node-exact" line each matching the transcripts, 2
  escalation lines (r1234, r1254), 1 gate-indef-30m line (r1254),
  53 third-pair lines + 1 third-INDET line, 54 row START lines (57
  total, 3 restart duplicates) matching the facts keys/legal, 70
  SKIP lines, LANE12857_DONE 13:41:50Z.
- queue.txt = rows 1234..1287 in order; facts file 54 rows; all 54
  per-row input CSVs key/legal-consistent with the facts.
- README protocol pins present (gate binary, third_impl, worklist).
- Re-derivation record shipped as
  `output/rederivation-data.json` (per-row caps/verdicts/nodes,
  counts, escalation inventory; deterministic JSON) and compared
  byte-exact on every verification run (gate 4.1).

## Tamper controls (live-measured, then pinned)

Each control mutates a copy of the mirror; the listed gates FAIL
(rc=1, fail-closed, no false PASS observed):

- T1 MANIFEST hash bump (queue.txt entry): {1.2, 1.3, 4.1}
- T2 append of a byte-identical duplicate of an existing gate line
  (semantically inert for derived values; disclosed): {1.2, 2.2}
- T2b interior gate node bump (r1240 pp1): {1.2, 2.2, 2.5, 3.1, 4.1}
- T3 third B line dropped (r1240): {1.2, 2.3, 2.4, 2.5, 2.6, 4.1}
- T3b third A node bump (r1240): {1.2, 2.3, 2.5, 3.1, 4.1}
- T4 results CSV verdict flip (r1240): {1.2, 2.5}
- T5 verify-report win=5 -> win=6: {1.2, 2.6}
- T5b verify-report line dropped: {1.2, 2.6}
- T6 lane log gate-line node tamper (r1240): {1.2, 3.1}
- T7 facts legal bump (r1240): {1.2, 2.2, 2.3, 2.5, 3.1, 3.2, 4.1}
- T8 per-row input CSV legal bump (r1240): {1.2, 3.2}
- T9 README worklist pin changed: {1.2, 3.3}
- T10 rederivation-data.json node bump: {4.1}
- T11 r1254 30M gate result 0 -> 2 (INDET record tamper):
  {1.2, 2.2, 2.6, 2.8, 3.1, 4.1}
- T12 r1254 third-INDET log line removed: {1.2, 3.1}

## Reproduction

```
python3 scripts/verify-12857-battery-shv-two-hundred-fourth-host.py <mirror-193>
```

`<mirror-193>` is a byte-exact mirror of
`research/experiments/n11-class12857-segment-1234-1287-battery-one-hundred-ninety-third-host/`
(69 files; gates 1.2/1.3 enforce the published MANIFEST). The shipped
capture is `output/second-host-verification.txt` (stdout + rc line,
3 runs byte-identical).

## Epistemic state (unchanged)

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and all closure classes (12857 included)
UNKNOWN at all times. All rows adoption-pending scratch; verdicts NOT
consumed; WIN/LOSS adjudication is chain-owner only; nodes/wall_s are
df-pn bookkeeping. This kit is a reproducibility verification only;
no verdict follows from it. check.py/build.py not run (sandbox has no
repo clone; customary disclosure).
