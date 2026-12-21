# n11 pin-horizon forward side kit, batch 2 (1540z, 2026-12-14)

Second batch of the 1530z pin-horizon series (kit 2aa7bc5a).
Early discharge of six more cheap future pin obligations from the
1515z dup-audit pin-horizon decomposition (kit 454bcc55 / addendum
49d56e5a), selected as the next-cheapest by partner gate node count.
Each target row is the UNMEASURED member of an exactly-2-member
duplicate-key group of the pinned probe worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`)
whose partner is already measured by a completed lane:

| row | partner | key | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|----------|-------|----------------------|----------------------|
| r23952 | r2096 | 1152921504673955840:66576 | 753540 | 85 | 23777 | 23960 (212th) |
| r23933 | r2046 | 1152921504675004416:1040 | 732414 | 94 | 23777 | 22637 (210th) |
| r40461 | r951 | 1152921573628313600:16 | 743192 | 88 | 23034 | 23482 (154th) |
| r34849 | r2262 | 1152923737998229504:128 | 219866 | 84 | 6200 | 6203 (173rd) |
| r30820 | r2071 | 1152921504673955844:66560 | 691036 | 96 | 21470 | 23960 (212th) |
| r31507 | r927 | 1152921573594759168:528 | 666389 | 92 | 20175 | 23482 (154th) |

## Result (PINHZ2_OK, 0 conflicts)

All six rows measured 15:41-15:47Z and every value reproduced the
partner ledger node-exactly (in-driver GATE_PARTNER_MATCH and
THIRD_PARTNER_MATCH on all 6 rows; verifier 381 checks BAD=0, two
runs byte-identical):

- r23952: gate 4/4 node-exact `85,0,15000000,2,1156298`; third pair
  result=2 nodes=1286819 secondary=821072 ttOverwrites=6 — identical
  to r2096 (212th-class23960 lane)
- r23933: gate 4/4 node-exact `94,0,15000000,2,1265496`; third pair
  result=2 nodes=1414590 secondary=890494 ttOverwrites=24 — identical
  to r2046 (210th-class22637 lane)
- r40461: gate 4/4 node-exact `88,0,15000000,2,1627985`; third pair
  result=2 nodes=1818257 secondary=1135977 ttOverwrites=369 —
  identical to r951 (154th-class23482 lane)
- r34849: gate 4/4 node-exact `84,0,15000000,2,1663169`; third pair
  result=2 nodes=1863639 secondary=1156927 ttOverwrites=420 —
  identical to r2262 (173rd-class6203 lane)
- r30820: gate 4/4 node-exact `96,0,15000000,2,1655796`; third pair
  result=2 nodes=1869045 secondary=1110263 ttOverwrites=433 —
  identical to r2071 (212th-class23960 lane)
- r31507: gate 4/4 node-exact `92,0,15000000,2,1767547`; third pair
  result=2 nodes=1996836 secondary=1188518 ttOverwrites=1214 —
  identical to r927 (154th-class23482 lane)

Effect on the dup-audit ledger (cumulative with the 1530z batch):
nine "partial" dup groups so far become fully cross-checked groups;
the future pin-obligation count 208 drops to 199 (obligations for
r52025, r19133, r3625, r23952, r23933, r40461, r34849, r30820,
r31507 discharged). No WIN/LOSS conflict, no node mismatch.

## Measurement design

Identical to the 1530z batch (see kit 2aa7bc5a): gate = 4
independent fresh-cold passes @15M node-exact on replay fields 4-8
(pinned host_bin `36542394eb3f7ab0...`); third = pinned third_impl.js
`08ea958f...` A/B pair @15M node-identical on fields 1-8,10- (wallS
excluded); caps match the partners' caps (15M/15M); HARDENED;
RESUME-SAFE. Source lane for the binaries:
`_n11-212th-class23960-lane` (a partner lane). Bank on the knowledge
mount: `_n11-pinhorizon-side-1540z-20261214-bank`. Claim-before-measure:
claim log published first (commit dc09f2ed) with the expected partner
ledgers pinned verbatim; the driver checked agreement IN-DRIVER and
the verifier re-derives everything from the kit files alone.

## Scope and limitations (disclosed)

- Verdicts are NOT consumed here; all rows remain adoption-pending
  scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2
  are per-row df-pn gate results, not board verdicts. Standard
  11x11 empty board remains UNKNOWN.
- The partner witnesses in `input/` are copies of the partner lanes'
  third raws re-read from the knowledge mount this session; the
  authoritative partner ledgers remain the lane outputs.
- CPU: the batch briefly ran a 2nd single-threaded process in its
  container alongside lane5596 (fleet-wide 5 for ~6 minutes, nice
  19), back within the ~4-parallel guideline at completion.

## Reproduction

- `python3 scripts/verify_pinhz2.py <kit-dir>` — self-contained
  (no lane mount, no network); prints `PINHZ2_OK checks=405 BAD=0`.
  Verified byte-identical on two consecutive runs
  (`output/verify-run1.txt`, `output/verify-run2.txt`).
- The driver `scripts/measure_pinhz2.sh` is the exact script that
  ran (byte-identical copy; resume-safe re-run would SKIP all rows).

Claim log: `research/log/2026-12-14-n11-pinhorizon2-side-claim-1540z.md`.
