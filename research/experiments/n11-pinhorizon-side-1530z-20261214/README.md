# n11 pin-horizon forward side kit (1530z, 2026-12-14)

Long-term-lane session (1530z, same container as 1505z). Early
discharge of three cheap future pin obligations selected from the
1515z dup-audit pin-horizon decomposition (kit 454bcc55 / addendum
49d56e5a, `output/pin-horizon.json`). Each target row is the
UNMEASURED member of an exactly-2-member duplicate-key group of the
pinned probe worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`)
whose partner is already measured by a completed lane:

| row | partner | key | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|----------|-------|----------------------|----------------------|
| r52025 | r1065 | 1152921505143718016:1081344 | 903040 | 81 | 30563 | 30565 (160th) |
| r19133 | r1029 | 1153202980120428544:1081344 | 552626 | 82 | 16457 | 30565 (160th) |
| r3625 | r1416 | 6341068344057135104:65536 | 193734 | 84 | 9211 | 5160 (167th) |

r3625 is the third backward pin of class 9211 first enumerated by
the 1515z audit DOC-NOTE (alongside r3627==r2468 and r2580==r3646);
the future class-9211 lane pincheck must cover all three.

## Result (PINHZ_OK, 0 conflicts)

All three rows measured 15:33-15:36Z and every value reproduced the
partner ledger node-exactly (in-driver GATE_PARTNER_MATCH and
THIRD_PARTNER_MATCH on all 3 rows; verifier 213 checks BAD=0, two
runs byte-identical):

- r52025: gate 4/4 node-exact `81,0,15000000,2,791879`; third pair
  result=2 nodes=915860 secondary=486031 ttOverwrites=0 — identical
  to r1065 (160th-class30565 lane)
- r19133: gate 4/4 node-exact `82,0,15000000,2,546705`; third pair
  result=2 nodes=630003 secondary=342125 ttOverwrites=0 — identical
  to r1029 (160th-class30565 lane)
- r3625: gate 4/4 node-exact `84,0,15000000,1,4005442`; third pair
  result=1 nodes=4619627 secondary=2659785 ttOverwrites=647428 —
  identical to r1416 (167th-class5160 lane)

Effect on the dup-audit ledger: three "partial" dup groups (exactly
one decisive member) become fully cross-checked groups (both members
decisive, verdict agree AND node-exact agree on gate and third).
The 1515z audit's partial-group count 226 drops to 223; the future
pin-obligation count 208 drops to 205 (obligations for r52025,
r19133, r3625 discharged). No WIN/LOSS conflict, no node mismatch.

## Measurement design

Per row: gate = 4 independent fresh-cold passes @15M node-exact on
replay fields 4-8 (pinned host_bin `36542394eb3f7ab0...`); third =
pinned third_impl.js `08ea958f...` A/B pair @15M node-identical on
fields 1-8,10- (wallS excluded). Caps match the partners' caps
exactly (15M/15M). HARDENED (empty/short/corrupt output is a hard
error, never INDET) and RESUME-SAFE. Source lane for the binaries:
`_n11-160th-class30565-lane` (the partner lane itself). Bank on the
knowledge mount: `_n11-pinhorizon-side-1530z-20261214-bank`.
Claim-before-measure: claim log published first (commit b4e0172d)
with the expected partner ledgers pinned verbatim; the driver then
checked agreement IN-DRIVER and the verifier re-derives everything
from the kit files alone.

## Scope and limitations (disclosed)

- Verdicts are NOT consumed here; all rows remain adoption-pending
  scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2
  are per-row df-pn gate results, not board verdicts. Standard
  11x11 empty board remains UNKNOWN.
- The partner witnesses in `input/` are copies of the partner lanes'
  third raws re-read from the knowledge mount this session; the
  authoritative partner ledgers remain the lane outputs.
- CPU: the batch briefly ran a 2nd single-threaded process in its
  container alongside lane5596 (fleet-wide 5 for ~3 minutes, nice
  19), back within the ~4-parallel guideline at completion.

## Reproduction

- `python3 scripts/verify_pinhz.py <kit-dir>` — self-contained
  (no lane mount, no network); prints `PINHZ_OK checks=213 BAD=0`.
  Verified byte-identical on two consecutive runs
  (`output/verify-run1.txt`, `output/verify-run2.txt`).
- The driver `scripts/measure_pinhz.sh` is the exact script that
  ran (byte-identical copy; resume-safe re-run would SKIP all rows).

Claim log: `research/log/2026-12-14-n11-pinhorizon-side-claim-1530z.md`.
