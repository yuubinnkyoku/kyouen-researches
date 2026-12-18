# claim (1605z): class-20421 next-bracket battery — 47 direct S5-key measurements

- Target: class 20421 (viable_rank 1 under ifadopted_r5, unknown_now 47,
  first_group_first 37, groups_served 3) — the head of the published
  next-bracket worklist
  (`n11-ifadopted-r5-reprojection-1300z-20261218/output/next-bracket-children-r5-u56.csv`,
  sha256 `196eca6318174c3796c896c09ad54f2047d420e6e937d821ca9e4a8eb87b07db`).
  All 47 serving keys have serves_count 1 (class 20421 only), priorities
  540..1683, legal 66..91.
- Engines (sandbox disclosure, same as the 1300z 5-key kit): primary
  `jsreplay.js` sha256 `845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df`
  (published node-exact replica of the cpp exact-replay path; no C/C++
  compiler in this sandbox, host bin 36542394eb3f7ab0 not rebuildable),
  third `third_impl.js` sha256
  `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`
  (byte-identical to the lane pin).
- Protocol (lane convention, unchanged): k18cal bracket before and after
  the battery (gate `88,0,15000000,2,2794769` 2 passes node-exact; third
  `third,k18cal,5,88,88,2,3206199,1825665` node-exact incl
  ttOverwrites=66792); per key: legal probe, gate 4 fresh-cold passes
  @15M node-exact, 4/4 INDET -> 30M battery (4 passes), third A/B pair
  at the resolving cap, node-identical (wallS excluded).
- Resume-safe: per-key markers + append-only raw transcripts; the driver
  is re-invoked in foreground slices (this host kills background
  processes between tool calls; 1300z lesson). Checkpoint after every
  key; partial completion is publishable as-is.
- claim-before-battery; a parallel long-lane session seeing this claim
  should pick a different bracket class (16757@48 is the next head if
  20421 is taken). Verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication chain-owner only; 11x11 UNKNOWN.

## Closure (1600z session, same claimant; published ~16:5xZ)

Battery HALTED at 3/47 keys completed; the claim is closed without
further measurement. Reason: a source-discipline audit
(`n11-next-bracket-chain-head-coverage-1600z-20261218`, published on
main) discovered that ALL 47 class-20421 children are already rows of
the November canonical chain head of record (k20 adoption 2026-11-29,
6,928 rows, sha256 a6dfdd15...), 6 of them WIN -- the class is
excluded-under-head-adoption regardless of any further measurement, so
the remaining 44 keys have near-zero frontier value.

Completed keys (standard protocol, gate 4-pass node-exact + third A/B
node-identical, k18cal both pins reproduced):

- 38215 (1155173304554754048:131072, legal 77): LOSS(2), gate 879,510 /
  third 977,037 -- node-exact vs the head row.
- 197253 (3461016313634230272:131072, legal 73): WIN(1), gate
  5,359,994 / third 6,144,044 -- node-exact vs the head row (one of the
  6 head WIN children).
- 259023 (1155173579298443264:131072, legal 86): LOSS(2), gate
  2,113,678 / third 2,402,323 -- node-exact vs the head row.
- 300778: legal probe only (legal 86); halted before gate passes.

The battery's residual value is the independent cross-check: the same
engine pair reproduces the November head rows node-exactly in this
environment (audit A5, 3/3). Verdicts NOT consumed; adoption-pending;
chain-owner adjudication only; 11x11 UNKNOWN. Next-session guidance:
the fail-closed measurement queue now starts at 5343@46 (then 13342@50,
5473/16957@51, 34911@53, 15601/30131@54, 56-band), and the higher-value
structural item is the chain-owner annex decision on the November head
plus the full frontier re-projection with the head as a fifth source.
