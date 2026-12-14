# n11 r2499==r2560 mutual-pair side measurement (2026-12-14 1425z, 1230z session addendum)

Early discharge, by side measurement, of one side of the
**r2499 == r2560 mutual dup pair** (the pair closure was flagged
"expected" in this session's lane8247 launch claim b30c025a):

1. **r2499** — last row of the 221st-class6239 lane (rows 2444-2499,
   launched this session, claim 6214c086; the driver was at ~r2450,
   so r2499 was NOT yet lane-measured when this kit ran).
2. **r2560** — 5th row of the 222nd-class8247 lane (rows 2556-2611,
   launched this session, claim b30c025a); measured by the lane
   driver at 14:21-14:22Z.

Dup identity (pinned worklist 202992f5434aeeaa..., lines 2500/2561,
verified both directions): s5_index 220830, key
1152922947715858432:128, legal 88; serving classes 6239 / 8247.

Claim published BEFORE measurement start:
`research/log/2026-12-14-n11-r2499-mutual-side-claim-1425z.md`
(commit 7c68acfb).

## Result (all machine-checked)

| row | gate fields 4-8 (4/4 node-exact @15M) | third pair @15M | partner ledger |
|-----|--------------------------------------|-----------------|----------------|
| r2499 | `88,0,15000000,1,4220602` | result=1 nodes=4,836,443, sec 2,741,194, ttOw 802,800, clean | r2560 identical |

**WIN/LOSS conflict: 0.** The dup group is FULLY-VERIFIED
(two-implementation, two-context: gate replay vs third_impl.js,
running-lane8247 context vs this side context). When the lane6239
driver reaches r2499 (its last row), its own battery must reproduce
these values, completing the mutual pair closure from a third
independent context.

## Incident record (honest)

The first driver invocation exceeded the 300s bash-call budget
(gate 4/4 complete, third A in progress) and was stopped; the
resume-safe driver re-invocation skipped the completed gate passes
(replay_done markers) and finished the third pair. Both invocations
are recorded in `output/measure.log` (two R2499MUT_START lines; the
resume re-verifies and re-logs the gate line). Raws were written
directly to the knowledge mount bank throughout.

## Method

Gate 4 independent fresh-cold passes @15M node-exact on replay
fields 4-8; third pinned third_impl.js A/B pair @15M
node-identical on fields 1-8,10- (wallS excluded; 15M matches the
partner lane8247 third). Binaries pinned: host_bin
36542394eb3f7ab0..., third_impl.js 08ea958ff59c3234...
(re-verified at run time by the driver). Input derived from the
pinned worklist: `target,0,5,1152922947715858432,128,88,0,0,0,0,0`.

## Verification

`scripts/verify_r2499.py <kit-dir>` re-derives every claim from
the kit's own files (no lane mount, no network). Expected output:
`R2499MUT_OK checks=77 BAD=0` (run twice, byte-identical; outputs
in `output/verify-run1.txt` / `output/verify-run2.txt`).

## Epistemic state

Standard 11x11 empty board UNKNOWN. Per-row df-pn gate results
only; nodes are ledger counts, not distances; all rows
adoption-pending scratch; verdicts NOT consumed; WIN/LOSS
adjudication chain-owner only. check.py/build.py not run (no repo
checkout in sandbox; n11-lane convention). User's computer
unreachable (scheduled task run).
