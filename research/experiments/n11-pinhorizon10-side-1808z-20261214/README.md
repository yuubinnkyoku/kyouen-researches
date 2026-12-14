# n11 pin-horizon forward side kit, batch 10 (1808z, 2026-12-14)

Tenth batch of the 1530z pin-horizon series (kits 2aa7bc5a, 23739adc,
18763d70, 0b1639c87, 2e592f10, 3bcbf3b7, batch 8 8437110dc + 8f428802d,
batch 9 3fcd7e1d + 074cbf8c; batch 7 reclaim in progress by 1744z,
claim 765beff53). Early discharge of six more cheap future pin
obligations from the 1515z dup-audit pin-horizon decomposition (kit
454bcc55 / addendum 49d56e5a), selected as the next-cheapest by
partner gate node count among the not-yet-discharged obligations
(after batch 9 the 220-row obligation map was at 170 undischarged;
this batch takes it to 164). Each target row is the UNMEASURED
member of an exactly-2-member duplicate-key group of the pinned
probe worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`)
whose partner is already measured by a completed lane:

| row | partner | key | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|----------|-------|----------------------|----------------------|
| r54440 | r2093 | 1152921513263890432:66560 | 749777 | 107 | 23283 | 23960 (212th) |
| r56425 | r2077 | 1152921504673956352:66560 | 709161 | 108 | 21934 | 23960 (212th) |
| r54236 | r2106 | 1157425172953694210:268435456 | 763370 | 104 | 23965 | 23960 (212th) |
| r9030 | r1613 | 1153202979583557888:4311744512 | 521190 | 88 | 34306 | 15453 (170th) |
| r44425 | r2080 | 1152921504673964032:66560 | 719300 | 103 | 22239 | 23960 (212th) |
| r48495 | r926 | 1155173373408444416:16 | 664704 | 96 | 20080 | 23482 (154th) |

Group structure: all six groups are exactly-2-member, re-derived
this session by exact string grep on the pinned worklist (per the
1731z awk-precision erratum 83cf1608).

## Result (PINHZ10_OK, 0 conflicts)

All six rows measured 18:20:57-18:26:59Z by the 1808z session and
every value reproduced the partner ledger node-exactly (in-driver
GATE_PARTNER_MATCH and THIRD_PARTNER_MATCH on all 6 rows; verifier
437 checks BAD=0, two runs byte-identical):

- r54440: gate 4/4 node-exact `107,0,15000000,2,2915752`; third pair
  result=2 nodes=3327426 secondary=1901285 ttOverwrites=88620 — identical
  to r2093 (212th-class23960 lane)
- r56425: gate 4/4 node-exact `108,0,15000000,2,2929917`; third pair
  result=2 nodes=3354211 secondary=1912806 ttOverwrites=93078 — identical
  to r2077 (212th-class23960 lane)
- r54236: gate 4/4 node-exact `104,0,15000000,2,2975005`; third pair
  result=2 nodes=3398943 secondary=1937457 ttOverwrites=96596 — identical
  to r2106 (212th-class23960 lane)
- r9030: gate 4/4 node-exact `88,0,15000000,1,2985233`; third pair
  result=1 nodes=3434613 secondary=1897423 ttOverwrites=99264 — identical
  to r1613 (170th-class15453 lane)
- r44425: gate 4/4 node-exact `103,0,15000000,2,2991377`; third pair
  result=2 nodes=3401547 secondary=1968255 ttOverwrites=96068 — identical
  to r2080 (212th-class23960 lane)
- r48495: gate 4/4 node-exact `96,0,15000000,2,3007142`; third pair
  result=2 nodes=3452407 secondary=1948523 ttOverwrites=115566 — identical
  to r926 (154th-class23482 lane)

Five rows are LOSS-form (result=2); r9030 is WIN-form (result=1),
matching its WIN-form partner r1613. No WIN/LOSS conflict, no node
mismatch. Effect on the dup-audit ledger (cumulative with batches
1-9): six more "partial" dup groups become fully cross-checked
groups; the future pin-obligation count drops from 170 to 164 (map
rows).

## INCIDENT (wrong-bank, fully disclosed, no data invalidation)

The first driver invocation (18:20:57Z) ran with a BANK path
constant that still pointed at the batch-9 bank: the driver was
derived from the batch-9 driver by sed substitution
(`pinhz9`->`pinhz10`), which does not match `pinhorizon9` inside
the path constant, and the pre-run slip grep checked row labels
but not path constants. Effect: file LOCATION only — every raw
was produced by the pinned binaries (sha256-verified in-driver)
against the correct per-row inputs, and the in-driver partner
comparison ran normally. The 300 s bash budget killed the first
invocation at ~18:25:32Z during r48495's third pass (5 rows
complete + r48495 gate complete at that point).

Recovery (same session, before publication): the six rows' files
were moved from the batch-9 bank to the correct batch-10 bank; the
measure.log was split at the PINHZ10_START marker; the batch-9
bank was restored to byte-identity with the already-published
batch-9 kit (machine-verified with cmp against the published
output/measure.log and the 79-file set; the batch-9 kit itself
was fetch-back verified before the contamination and is
unaffected); the driver BANK line was fixed; the resume-safe
driver then completed r48495's third pair from the existing gate
raws (per-pass skip; no gate re-measurement — the r48495 gate log
line appears twice, once from the first invocation and once from
the resume re-parse; the verifier's S6 enforces this exact
disclosed log shape). The pre-fix driver variant is shipped as
`scripts/measure_pinhz10-prefix-bankbug.sh`; the verifier checks
that it differs from the shipped driver only in the BANK line.

Lesson (recorded for future drivers): when deriving a driver by
sed substitution, the pre-run slip grep must include the BANK and
WORK path constants, not only row labels and banner strings.

## Provenance

The measurement was executed by this session per its claim log
(commit 46db306a, published strictly before PINHZ9_START — the
batch-10 PINHZ10_START — at 18:20:57Z; claim-before-measure
holds). `output/` is a byte-exact copy of the durable bank
`_n11-pinhorizon10-side-1808z-20261214-bank` on the knowledge
mount (79 files); the driver copy
`_n11-pinhorizon10-side-1808z-20261214-bank-measure.sh` sits next
to the bank and is shipped here as `scripts/measure_pinhz10.sh`.
`input/` files are re-derived this session from the pinned
worklist and the partner lane raws (witnesses are byte-exact
copies of the partner third.A raws). One final resume re-run was
performed after completion (18:27:19-18:27:20Z, all six rows SKIP,
no append loss, no re-measurement).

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
6 rows; zero PINHZ10_CONFLICT).

## Scope and limitations (disclosed)

- Verdicts are NOT consumed here; all rows remain adoption-pending
  scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2
  are per-row df-pn gate results, not board verdicts. Standard
  11x11 empty board remains UNKNOWN.
- The partner witnesses in `input/` are copies of the partner lanes'
  third raws re-read from the knowledge mount this session; the
  authoritative partner ledgers remain the lane outputs.
- CPU: a single single-threaded nice-19 process for the batch
  duration (~6 minutes across the two invocations), within the
  ~4-parallel fleet guideline.
- MANIFEST-sha256 is machine-generated from the published bytes at
  staging time (lesson from the 1545z stale-pin FINDING, 392db783).

## Reproduction

- `python3 scripts/verify_pinhz10.py <kit-dir>` — self-contained
  (no lane mount, no network); prints `PINHZ10_OK checks=437 BAD=0`.
  Verified byte-identical on two consecutive runs
  (`output/verify-run1.txt`, `output/verify-run2.txt`).

Claim log: `research/log/2026-12-14-n11-pinhorizon10-side-claim-1808z.md`
(commit 46db306a).
