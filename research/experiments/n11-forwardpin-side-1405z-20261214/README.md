# n11 forward-pin side measurement (2026-12-14 1405z, 1230z session addendum)

Early discharge, by side measurement, of the two ARMED forward dup
pins of the completed 224th-class7791 lane. Direction note: unlike
this session's backward-pin kits (staged lane row measured against
a completed lane's ledger), here the PARTNER rows (r2504/r2549)
were measured by the completed lane7791, and the side-measured rows
(r3550/r7149) belong to lanes (6372/9330) that are NOT YET STAGED:

1. **r3550 == r2504** — class-6372 lane's forward pin (partner
   class 7791, key 1152921780575272960:128, legal 84, s5_index
   221590). Pin ARMED at lane7791 completion (r2504 measured).
2. **r7149 == r2549** — class-9330 lane's forward pin (partner
   class 7791, key 1152921780575272960:262144, legal 88, s5_index
   281367; 1200z erratum class 9330 confirmed). Pin ARMED at
   lane7791 completion (r2549 measured).

Claim published BEFORE measurement start:
`research/log/2026-12-14-n11-forwardpin-side-claim-1405z.md`
(commit f2b7bf15).

## Result (all machine-checked)

| row | gate fields 4-8 (4/4 node-exact @15M) | third pair @30M | partner ledger |
|-----|--------------------------------------|-----------------|----------------|
| r3550 | `84,0,15000000,2,2589016` | result=2 nodes=2,964,101, sec 1,689,276, ttOw 33,933, clean | r2504 identical |
| r7149 | `88,0,15000000,2,3322371` | result=2 nodes=3,804,910, sec 2,195,223, ttOw 204,958, clean | r2549 identical |

**WIN/LOSS conflict: 0** across both pins. Both dup groups are
FULLY-VERIFIED (two-implementation, two-context: gate replay vs
third_impl.js, lane7791 context vs this side context). The third
cap is 30M here, matching the partner's lane7791 third (unlike the
1345z backward batch's 15M). When the 6372/9330 lanes are staged
and run, their own measurements of r3550/r7149 must reproduce these
values (pin obligation; r2312 precedent; this is the second
independent context, the future lane battery is the third).

## Incident record (honest)

The first driver invocation exceeded the 300s bash-call budget
(r3550 complete, r7149 gate passes complete) and was stopped; the
resume-safe driver re-invocation skipped r3550 (done marker) and
the completed r7149 gate passes, then finished r7149's third. Both
invocations are recorded in `output/measure.log` (two FWDPIN_START
lines, one SKIP line). Raws were written directly to the knowledge
mount bank throughout, so no completed work was at risk.

## Method

Per row: gate 4 independent fresh-cold passes @15M node-exact on
replay fields 4-8; third pinned third_impl.js A/B pair @30M
node-identical on fields 1-8,10- (wallS excluded). Binaries pinned:
host_bin 36542394eb3f7ab0..., third_impl.js 08ea958ff59c3234...
(re-verified at run time by the driver). Inputs derived from the
pinned worklist (sha256 202992f5434aeeaa...).

## Verification

`scripts/verify_fwdpin.py <kit-dir>` re-derives every claim from
the kit's own files (no lane mount, no network): dup-key identity
from the pinned worklist lines, gate 4-pass node-exactness, third
A/B pair identity, cross-row third ledger agreement with the
partner witnesses, done markers, log hygiene, driver disclosure.
Expected output: `FWDPIN_OK checks=138 BAD=0` (run twice,
byte-identical; outputs in `output/verify-run1.txt` /
`output/verify-run2.txt`).

## Epistemic state

Standard 11x11 empty board UNKNOWN. Per-row df-pn gate results
only; nodes are ledger counts, not distances; all rows
adoption-pending scratch; verdicts NOT consumed; WIN/LOSS
adjudication chain-owner only. check.py/build.py not run (no repo
checkout in sandbox; n11-lane convention). User's computer
unreachable (scheduled task run).
