# n11 pin-horizon forward side batch 6 kit (1620z, 2026-12-14)

Long-term-lane session (1620z). Early discharge of six cheap future
pin obligations selected from the 1515z dup-audit pin-horizon
decomposition (kit 454bcc55 / addendum 49d56e5a,
`output/pin-horizon.json`), continuing the 1530z/1540z/1545z/1600z
series (kits 2aa7bc5a / 23739adc / b27c5094+b79714e4 / 18763d70,
third-party xcheck cdf314d2), the 1615z batch-4 rows
(r9629/r15030/r8024/r16683/r54091, claim 1f1f2565, kit 0b1639c8) and
the 1620z batch-5 rows (r24342/r32524/r44971/r40247/r13404/r12655,
claim ece93268, kit 2e592f10+dd6f50d1). Each target row is the
UNMEASURED member of a duplicate-key group of the pinned probe
worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
re-verified this session) whose partner is already measured by a
completed lane:

| row | partner | key | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|-------|----------------------|----------------------|
| r15133 | r712 | 1152921505160495104:33024 | 78 | 16795 | 31600 (150th) |
| r54009 | r956 | 1161928772849500160:16 | 101 | 23737 | 23482 (154th) |
| r17691 | r2275 | 1152923737989906432:128 | 90 | 11038 | 6203 (173rd) |
| r40571 | r963 | 1152922604185583616:33555456 | 97 | 23962 | 23482 (154th) |
| r15111 | r1030 | 1152921505143717888:1081600 | 82 | 16795 | 30565 (160th) |
| r40913 | r2175 | 1152921504749617152:0 | 95 | 1018 | 1016 (172nd) |

NOTE: all six groups are exactly-2-member (worklist grep re-verified
this session, 2 hits per key, no third member); unlike batch 5 there
is no 3-member group in this batch.

## Result (PINHZ6_OK, 0 conflicts)

All six rows measured 16:58-17:03Z and every value reproduced the
partner ledger node-exactly (in-driver GATE_PARTNER_MATCH and
THIRD_PARTNER_MATCH on all 6 rows; verifier checks BAD=0, two runs
byte-identical):

- r15133: gate 4/4 node-exact `78,0,15000000,1,2362436`; third pair
  result=1 nodes=2717466 secondary=1489580 ttOverwrites=15260 —
  identical to r712 (150th-class31600 lane)
- r54009: gate 4/4 node-exact `101,0,15000000,2,2372640`; third pair
  result=2 nodes=2713559 secondary=1538916 ttOverwrites=18681 —
  identical to r956 (154th-class23482 lane)
- r17691: gate 4/4 node-exact `90,0,15000000,2,2455385`; third pair
  result=2 nodes=2780365 secondary=1644245 ttOverwrites=19598 —
  identical to r2275 (173rd-class6203 lane)
- r40571: gate 4/4 node-exact `97,0,15000000,2,2515599`; third pair
  result=2 nodes=2868450 secondary=1646082 ttOverwrites=28075 —
  identical to r963 (154th-class23482 lane)
- r15111: gate 4/4 node-exact `82,0,15000000,1,2550656`; third pair
  result=1 nodes=2957622 secondary=1556350 ttOverwrites=31574 —
  identical to r1030 (160th-class30565 lane)
- r40913: gate 4/4 node-exact `95,0,15000000,2,2578893`; third pair
  result=2 nodes=2936119 secondary=1710590 ttOverwrites=36383 —
  identical to r2175 (172nd-class1016 lane)

Effect on the dup-audit ledger: six dup groups gain their unmeasured
member measured with full node-exact agreement. Counting rows, the
future pin-obligation count drops by 6 (from 187 after the batch-5
discharge to 181); counting groups, 6 groups move from partial to
fully cross-checked. No WIN/LOSS conflict, no node mismatch.

## Measurement design

Per row: gate = 4 independent fresh-cold passes @15M node-exact on
replay fields 4-8 (pinned host_bin `36542394eb3f7ab0...`); third =
pinned third_impl.js `08ea958f...` A/B pair @15M node-identical on
fields 1-8,10- (wallS excluded). Caps match the partners' caps
exactly (15M/15M). HARDENED (empty/short/corrupt output is a hard
error, never INDET) and RESUME-SAFE. Source lane for the binaries:
`_n11-172nd-class1016-lane` (a partner lane; both pins re-verified
byte-exact this session). Bank on the knowledge mount:
`_n11-pinhorizon6-side-1620z-20261214-bank`. Claim-before-measure:
claim log published first (commit 93d9fe5f) with the expected
partner ledgers pinned verbatim; the driver then checked agreement
IN-DRIVER and the verifier re-derives everything from the kit files
alone.

## Resume re-run and a disclosed mount anomaly

The published `output/measure.log` includes two resume-safe re-runs
after the measurement DONE. The second re-run shows the expected
picture: six SKIP lines, one per row, then DONE. The FIRST re-run
shows an environment fact (disclosed): five SKIP lines, with the
r54009 SKIP line missing and a 10-second stall in its place. No
bank file was touched during that window (every file mtime predates
the re-run) and no re-measurement occurred (no gate/third log
lines, no raw rewritten), so the driver did append the SKIP line
and the knowledge mount did not persist it — the same class of
append-loss already recorded for this mount in earlier sessions.
The verifier's S6 is adapted to this reality: the post-done tail
must consist only of SKIP/DONE lines, at most two re-runs may be
appended, and every row must appear as SKIP at least once in the
tail (r54009 appears in the second re-run).

## Scope and limitations (disclosed)

- Verdicts are NOT consumed here; all rows remain adoption-pending
  scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2
  are per-row df-pn gate results, not board verdicts. Standard
  11x11 empty board remains UNKNOWN.
- The partner witnesses in `input/` are copies of the partner
  lanes' third raws re-read from the knowledge mount this session;
  the authoritative partner ledgers remain the lane outputs.
- CPU: single-threaded, nice 19, ~4.6 minutes total (fleet-wide
  briefly 5 single-threaded processes including the 4 lane drivers
  in other containers), back within the ~4-parallel guideline at
  completion.

## Reproduction

- `python3 scripts/verify_pinhz6.py <kit-dir>` — self-contained
  (no lane mount, no network); prints `PINHZ6_OK checks=<n> BAD=0`.
  Verified byte-identical on consecutive runs
  (`output/verify-run1.txt`, `output/verify-run2.txt`).
- The driver `scripts/measure_pinhz6.sh` is the exact script that
  ran (byte-identical copy; resume-safe re-run SKIPs all rows, as
  recorded in the published measure.log tail).

Claim log: `research/log/2026-12-14-n11-pinhorizon6-side-claim-1620z.md`.
