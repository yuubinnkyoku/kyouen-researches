# n11 pin-horizon forward side kit, batch 12 (1808z, 2026-12-14)

Twelfth batch of the 1530z pin-horizon series (kits 2aa7bc5a, 23739adc,
18763d70, 0b1639c87, 2e592f10, 3bcbf3b7, batch 8 8437110dc + 8f428802d,
batch 9 3fcd7e1d + 074cbf8c, batch 10 2f75d82c + b3d100af, batch 11
e155d8c1 + 355789fa; batch 7 reclaim by 1744z, claim 765beff53).
Early discharge of six more cheap future pin obligations.

SELECTION BASIS (disclosed): the obligation set was RE-DERIVED this
session from primary sources — all duplicate-key groups of the pinned
probe worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
exact string key comparison per the 1731z awk-precision erratum
83cf1608) crossed against a full index of measured-row ledgers (all
lane outputs + all side-measurement banks) on the knowledge mount.
Cheapest six by partner gate node count among groups with exactly
one lane-measured member and far (non-host-era, row > 544)
unmeasured members. The re-derivation also captures groups whose
partners completed AFTER the 1515z audit (not present in the 220-row
map); those are the same class of future pin obligation and are
discharged here with the same protocol. Host-era rows (<= 544) are
excluded per the 1515z map convention. Each target row is the
UNMEASURED member of an exactly-2-member duplicate-key group whose
partner is already measured by a completed lane:

| row | partner | key | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|----------|-------|----------------------|----------------------|
| r28821 | r2199 | 1153062242229583872:0 | 49195 | 86 | 1044 | 1016 (172nd) |
| r21098 | r1623 | 1153202979583819777:16384 | 494418 | 82 | 32518 | 16008 (171st) |
| r11633 | r977 | 1153202979583692800:8 | 527836 | 82 | 15909 | 25835 (156th) |
| r54112 | r2070 | 1152921504673955842:66560 | 687686 | 108 | 21387 | 23960 (212th) |
| r17434 | r2207 | 5908757895482179584:8 | 49203 | 96 | 9463 | 1016 (172nd) |
| r54518 | r937 | 1152921573596856320:16 | 713721 | 101 | 22095 | 23482 (154th) |

Group structure: all six groups are exactly-2-member, re-derived
this session by exact string grep on the pinned worklist.

## Result (PINHZ12_OK, 0 conflicts)

All six rows measured 18:55:17-19:00:47Z by the 1808z session and
every value reproduced the partner ledger node-exactly (in-driver
GATE_PARTNER_MATCH and THIRD_PARTNER_MATCH on all 6 rows; verifier
434 checks BAD=0, two runs byte-identical):

- r28821: gate 4/4 node-exact `86,0,15000000,2,3007948`; third pair
  result=2 nodes=3417997 secondary=2005944 ttOverwrites=107829 — identical
  to r2199 (172nd-class1016 lane)
- r21098: gate 4/4 node-exact `82,0,15000000,2,3087508`; third pair
  result=2 nodes=3527188 secondary=2033797 ttOverwrites=137052 — identical
  to r1623 (171st-class16008 lane)
- r11633: gate 4/4 node-exact `82,0,15000000,1,3157804`; third pair
  result=1 nodes=3668297 secondary=1944342 ttOverwrites=172250 — identical
  to r977 (156th-class25835 lane)
- r54112: gate 4/4 node-exact `108,0,15000000,2,3195178`; third pair
  result=2 nodes=3662200 secondary=2088259 ttOverwrites=165570 — identical
  to r2070 (212th-class23960 lane)
- r17434: gate 4/4 node-exact `96,0,15000000,2,3262380`; third pair
  result=2 nodes=3732428 secondary=2105305 ttOverwrites=191353 — identical
  to r2207 (172nd-class1016 lane)
- r54518: gate 4/4 node-exact `101,0,15000000,2,3312058`; third pair
  result=2 nodes=3825570 secondary=2098702 ttOverwrites=217565 — identical
  to r937 (154th-class23482 lane)

Five rows are LOSS-form (result=2); r11633 is WIN-form (result=1),
matching its WIN-form partner r977. No WIN/LOSS conflict, no node
mismatch. Effect on the dup-audit ledger (cumulative with batches
1-11): six more "partial" dup groups become fully cross-checked
groups. Relative to the 1515z 220-row map (which does not contain
the post-1515z groups), the re-derived remaining obligation count
drops from 172 to 166 unmeasured rows (168 partial groups before
this batch; 162 after).

## Provenance

The measurement was executed by this session per its claim log
(commit 5b95f633, published 18:54Z, strictly before PINHZ12_START
18:55:17Z; claim-before-measure holds) and completed at 19:00:47Z
(PINHZ12_DONE 6 rows). `output/` is a byte-exact copy of the durable
bank `_n11-pinhorizon12-side-1808z-20261214-bank` on the knowledge
mount (79 files); the driver copy
`_n11-pinhorizon12-side-1808z-20261214-bank-measure.sh` sits next to
the bank and is shipped here as `scripts/measure_pinhz12.sh`.
`input/` files are re-derived this session from the pinned worklist
and the partner lane raws (witnesses are byte-exact copies of the
partner third.A raws). One resume-safe re-run was performed after
completion (19:01:21-19:01:22Z, all six rows SKIP, no append loss,
no re-measurement); the re-run tail is disclosed in the verifier's
S6 hygiene check.

## Measurement design (identical to the series)

Per row: gate = 4 independent fresh-cold passes @15M node-exact on
replay fields 4-8 (pinned host_bin `36542394eb3f7ab0...`); third =
pinned third_impl.js `08ea958f...` A/B pair @15M node-identical on
fields 1-8,10- (wallS excluded). Caps match the partners' caps
(15M/15M). HARDENED (empty/short/corrupt output is a hard error,
never INDET) and RESUME-SAFE. Source lane for the binaries:
`_n11-154th-class23482-lane` (a partner lane; pins re-verified
byte-exact this session). Expected partner ledgers were pinned
verbatim in the claim (published before measurement) and checked
IN-DRIVER (GATE_PARTNER_MATCH / THIRD_PARTNER_MATCH, logged for all
6 rows; zero PINHZ12_CONFLICT).

Driver-derivation note (batch-10 lesson applied, as in batch 11):
the driver was derived from the batch-11 driver by scripted
substitution covering BOTH the banner tokens AND the BANK/WORK path
constants, and the pre-run slip grep explicitly included the
BANK/WORK/SRC path constant lines (zero stale batch-11 references
confirmed before launch).

## Scope and limitations (disclosed)

- Verdicts are NOT consumed here; all rows remain adoption-pending
  scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2
  are per-row df-pn gate results, not board verdicts. Standard
  11x11 empty board remains UNKNOWN.
- The partner witnesses in `input/` are copies of the partner lanes'
  third raws re-read from the knowledge mount this session; the
  authoritative partner ledgers remain the lane outputs.
- CPU: a single single-threaded nice-19 process for the batch
  duration (~5.5 minutes), within the ~4-parallel fleet guideline.
- MANIFEST-sha256 is machine-generated from the published bytes at
  staging time (lesson from the 1545z stale-pin FINDING, 392db783).

## Reproduction

- `python3 scripts/verify_pinhz12.py <kit-dir>` — self-contained
  (no lane mount, no network); prints `PINHZ12_OK checks=434 BAD=0`.
  Verified byte-identical on two consecutive runs
  (`output/verify-run1.txt`, `output/verify-run2.txt`).

Claim log: `research/log/2026-12-14-n11-pinhorizon12-side-claim-1808z.md`
(commit 5b95f633).
