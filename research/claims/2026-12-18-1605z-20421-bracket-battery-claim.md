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
