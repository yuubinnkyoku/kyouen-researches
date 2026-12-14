# n11 pin-horizon forward side kit, batch 3 (1600z, 2026-12-14)

Third batch of the 1530z pin-horizon series (kits 2aa7bc5a,
23739adc). Early discharge of six more cheap future pin obligations
from the 1515z dup-audit pin-horizon decomposition (kit 454bcc55 /
addendum 49d56e5a). Each target row is the UNMEASURED member of an
exactly-2-member duplicate-key group of the pinned probe worklist
(sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`)
whose partner is already measured by a completed lane:

| row | partner | key | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|----------|-------|----------------------|----------------------|
| r21162 | r1668 | 1154047404513705984:71303168 | 540481 | 80 | 33069 | 16008 (171st) |
| r48489 | r2012 | 1155173304688971776:16 | 664453 | 96 | 20080 | 22637 (210th) |
| r3622 | r1185 | 1152921779484754945:70368744177664 | 224784 | 92 | 6547 | 34948 (163rd) |
| r52556 | r2109 | 1152921504673955840:16843776 | 763374 | 106 | 23961 | 23960 (212th) |
| r36048 | r953 | 1152925971641270272:16 | 750244 | 88 | 23337 | 23482 (154th) |
| r10164 | r768 | 1152925919833292832:0 | 348928 | 88 | 13616 | 10968 (153rd) |

## Result (PINHZ3_OK, 0 conflicts)

All six rows measured 15:49-15:55Z and every value reproduced the
partner ledger node-exactly (in-driver GATE_PARTNER_MATCH and
THIRD_PARTNER_MATCH on all 6 rows; verifier 405 checks BAD=0, two
runs byte-identical):

- r21162: gate 4/4 node-exact `80,0,15000000,2,1868186`; third pair
  result=2 nodes=2100283 secondary=1277709 ttOverwrites=2453 —
  identical to r1668 (171st-class16008 lane)
- r48489: gate 4/4 node-exact `96,0,15000000,2,1883580`; third pair
  result=2 nodes=2138153 secondary=1239545 ttOverwrites=1774 —
  identical to r2012 (210th-class22637 lane)
- r3622: gate 4/4 node-exact `92,0,15000000,2,1892047`; third pair
  result=2 nodes=2148485 secondary=1287969 ttOverwrites=1823 —
  identical to r1185 (163rd-class34948 lane)
- r52556: gate 4/4 node-exact `106,0,15000000,2,1916446`; third
  pair result=2 nodes=2163152 secondary=1287265 ttOverwrites=1996 —
  identical to r2109 (212th-class23960 lane)
- r36048: gate 4/4 node-exact `88,0,15000000,2,1917480`; third pair
  result=2 nodes=2174863 secondary=1285073 ttOverwrites=2875 —
  identical to r953 (154th-class23482 lane)
- r10164: gate 4/4 node-exact `88,0,15000000,2,1927245`; third pair
  result=2 nodes=2195092 secondary=1288862 ttOverwrites=4327 —
  identical to r768 (153rd-class10968 lane)

Effect on the dup-audit ledger (cumulative with the 1530z/1540z
batches): fifteen "partial" dup groups so far become fully
cross-checked groups; the future pin-obligation count 208 drops to
193 (obligations for r52025, r19133, r3625, r23952, r23933, r40461,
r34849, r30820, r31507, r21162, r48489, r3622, r52556, r36048,
r10164 discharged). No WIN/LOSS conflict, no node mismatch.

## Measurement design

Identical to the 1530z batch (see kit 2aa7bc5a): gate = 4
independent fresh-cold passes @15M node-exact on replay fields 4-8
(pinned host_bin `36542394eb3f7ab0...`); third = pinned third_impl.js
`08ea958f...` A/B pair @15M node-identical on fields 1-8,10- (wallS
excluded); caps match the partners' caps (15M/15M); HARDENED;
RESUME-SAFE. Source lane for the binaries:
`_n11-171st-class16008-lane` (a partner lane). Bank on the knowledge
mount: `_n11-pinhorizon-side-1600z-20261214-bank`. Claim-before-measure:
claim log published first (commit 4452ee77) with the expected partner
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
  container alongside lane5596 (fleet-wide 5 for ~7 minutes, nice
  19), back within the ~4-parallel guideline at completion.

## Reproduction

- `python3 scripts/verify_pinhz3.py <kit-dir>` — self-contained
  (no lane mount, no network); prints `PINHZ3_OK checks=405 BAD=0`.
  Verified byte-identical on two consecutive runs
  (`output/verify-run1.txt`, `output/verify-run2.txt`).
- The driver `scripts/measure_pinhz3.sh` is the exact script that
  ran (byte-identical copy; resume-safe re-run would SKIP all rows).

Claim log: `research/log/2026-12-14-n11-pinhorizon3-side-claim-1600z.md`.
