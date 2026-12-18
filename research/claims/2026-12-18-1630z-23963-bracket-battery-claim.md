# claim (1630z): class-23963 next-bracket battery — 48 direct S5-key measurements

- Target: class 23963 (viable rank 30 under ifadopted_r5, unknown_now 48,
  the next unclaimed head of the published next-bracket worklist after
  1605z claimed 20421 and 1615z claimed 16757
  (`n11-ifadopted-r5-reprojection-1300z-20261218/output/next-bracket-children-r5-u56.csv`,
  sha256 `196eca6318174c3796c896c09ad54f2047d420e6e937d821ca9e4a8eb87b07db`).
  47 of the 48 serving keys are class-23963-only (serves_count 1, legal
  66-91, mean 83.2); 1 key is shared with 23101 (s5_index 745458,
  priority 2, legal 66, serves 23101@52 + 23963@48) and is included in
  this battery. Zero overlap with the 8816/20421/16757 key sets
  (machine-checked).
- Engines (sandbox disclosure, same as the 1300z 5-key kit and the
  1605z/1615z claims): primary `jsreplay.js` sha256
  `845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df`
  (published node-exact replica of the cpp exact-replay path; no C/C++
  compiler in this sandbox, host bin 36542394eb3f7ab0 not rebuildable),
  third `third_impl.js` sha256
  `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`
  (byte-identical to the lane pin). Both sha256-verified in this sandbox.
- Protocol (lane convention, unchanged): k18cal bracket before and after
  the battery (gate `88,0,15000000,2,2794769` 2 passes node-exact; third
  `third,k18cal,5,88,88,2,3206199,1825665` node-exact incl
  ttOverwrites=66792); per key: legal probe, gate 4 fresh-cold passes
  @15M node-exact, 4/4 INDET -> 30M battery (4 passes), third A/B pair
  at the resolving cap, node-identical (wallS excluded).
- Resume-safe: per-pass atomic raw files + per-key done markers; the
  driver is re-invoked in foreground slices (this host kills background
  processes between tool calls AND can reset the scratch filesystem
  mid-session; 1500z lesson). Checkpoint pushes after every few keys;
  partial completion is publishable as-is. Stop-at-first-WIN policy:
  a WIN cost child excludes the class under the ifadopted_r5-family
  projection (8816 precedent, this session), so the battery terminates
  at the first WIN and the remaining keys are left unmeasured.
- claim-before-battery; a parallel long-lane session seeing this claim
  should pick a different bracket class (16371@49 is the next head if
  20421/16757/23963 are taken). Verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication chain-owner only;
  11x11 UNKNOWN.
