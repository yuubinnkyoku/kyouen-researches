# n11 pin-horizon forward side batch 5 kit (1620z, 2026-12-14)

Long-term-lane session (1620z). Early discharge of six cheap future
pin obligations selected from the 1515z dup-audit pin-horizon
decomposition (kit 454bcc55 / addendum 49d56e5a,
`output/pin-horizon.json`), continuing the 1530z/1540z/1545z/1600z
series (kits 2aa7bc5a / 23739adc / b27c5094+b79714e4 / 18763d70,
third-party xcheck cdf314d2) and excluding the 1615z batch-4 rows
(r9629/r15030/r8024/r16683/r54091, claim 1f1f2565). Each target row
is the UNMEASURED member of a duplicate-key group of the pinned
probe worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
re-verified this session) whose partner is already measured by a
completed lane:

| row | partner | key | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|-------|----------------------|----------------------|
| r24342 | r2173 | 1152921504741244928:0 | 86 | 919 | 1016 (172nd) |
| r32524 | r2198 | 1297071877054791808:8 | 94 | 1088 | 1016 (172nd) |
| r44971 | r2198 | 1297071877054791808:8 | 94 | 1054 | 1016 (172nd) |
| r40247 | r935 | 1152921573594759172:16 | 91 | 21857 | 23482 (154th) |
| r13404 | r2245 | 1152923737989840896:262272 | 86 | 9176 | 6203 (173rd) |
| r12655 | r2197 | 3602914886268485632:8 | 90 | 6503 | 1016 (172nd) |

NOTE: r32524, r44971 and r2198 share one key
(1297071877054791808:8) — a 3-member dup group, not exactly-2. Both
unmeasured members are measured here, making the group fully
cross-checked with three decisive members (verifier check S4c
additionally requires the two side-measured members to agree with
each other).

## Result (PINHZ5_OK, 0 conflicts)

All six rows measured 16:38-16:43Z and every value reproduced the
partner ledger node-exactly (in-driver GATE_PARTNER_MATCH and
THIRD_PARTNER_MATCH on all 6 rows; verifier 423 checks BAD=0, three
runs byte-identical):

- r24342: gate 4/4 node-exact `86,0,15000000,2,2280500`; third pair
  result=2 nodes=2577372 secondary=1541920 ttOverwrites=11796 —
  identical to r2173 (172nd-class1016 lane)
- r32524: gate 4/4 node-exact `94,0,15000000,2,2280500`; third pair
  result=2 nodes=2577372 secondary=1541920 ttOverwrites=11796 —
  identical to r2198 (172nd-class1016 lane)
- r44971: identical ledger to r32524 (same key/partner)
- r40247: gate 4/4 node-exact `91,0,15000000,2,2297984`; third pair
  result=2 nodes=2610112 secondary=1551887 ttOverwrites=12840 —
  identical to r935 (154th-class23482 lane)
- r13404: gate 4/4 node-exact `86,0,15000000,2,2300626`; third pair
  result=2 nodes=2597000 secondary=1536871 ttOverwrites=11404 —
  identical to r2245 (173rd-class6203 lane)
- r12655: gate 4/4 node-exact `90,0,15000000,2,2319350`; third pair
  result=2 nodes=2644378 secondary=1528750 ttOverwrites=12759 —
  identical to r2197 (172nd-class1016 lane)

Effect on the dup-audit ledger: five dup groups gain their
unmeasured member(s) measured with full node-exact agreement (one
of them, the 3-member key-1297071877054791808:8 group, gains two).
Counting rows, the future pin-obligation count drops by 6 (from 193
after the 1620z xcheck-batch discharge of 15 rows to 187); counting
groups, 5 groups move from partial to fully cross-checked. No
WIN/LOSS conflict, no node mismatch.

## Measurement design

Per row: gate = 4 independent fresh-cold passes @15M node-exact on
replay fields 4-8 (pinned host_bin `36542394eb3f7ab0...`); third =
pinned third_impl.js `08ea958f...` A/B pair @15M node-identical on
fields 1-8,10- (wallS excluded). Caps match the partners' caps
exactly (15M/15M). HARDENED (empty/short/corrupt output is a hard
error, never INDET) and RESUME-SAFE. Source lane for the binaries:
`_n11-172nd-class1016-lane` (a partner lane; both pins re-verified
byte-exact this session). Bank on the knowledge mount:
`_n11-pinhorizon-side-1620z-20261214-bank`. Claim-before-measure:
claim log published first (commit ece93268) with the expected
partner ledgers pinned verbatim; the driver then checked agreement
IN-DRIVER and the verifier re-derives everything from the kit files
alone. The published `output/measure.log` includes the resume-safe
re-run (6 SKIP lines + second PINHZ5_DONE) demonstrating that a
re-run skips all completed rows; the verifier's S6 requires the
pre-done section to be clean and the post-done tail to consist only
of that SKIP re-run.

## Scope and limitations (disclosed)

- Verdicts are NOT consumed here; all rows remain adoption-pending
  scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2
  are per-row df-pn gate results, not board verdicts. Standard
  11x11 empty board remains UNKNOWN.
- The partner witnesses in `input/` are copies of the partner
  lanes' third raws re-read from the knowledge mount this session;
  the authoritative partner ledgers remain the lane outputs.
- CPU: single-threaded, nice 19, ~4.5 minutes total (fleet-wide
  briefly 5 single-threaded processes including the 4 lane drivers
  in other containers), back within the ~4-parallel guideline at
  completion.

## Reproduction

- `python3 scripts/verify_pinhz5.py <kit-dir>` — self-contained
  (no lane mount, no network); prints `PINHZ5_OK checks=423 BAD=0`.
  Verified byte-identical on consecutive runs
  (`output/verify-run1.txt`, `output/verify-run2.txt`).
- The driver `scripts/measure_pinhz5.sh` is the exact script that
  ran (byte-identical copy; resume-safe re-run SKIPs all rows, as
  recorded in the published measure.log tail).

Claim log: `research/log/2026-12-14-n11-pinhorizon-side-claim-1620z.md`.
