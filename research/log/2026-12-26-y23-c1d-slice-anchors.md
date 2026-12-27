# y23 universal proof: C1d published slice anchors PASS (2026-12-26 21:57Z, long-lane)

## What was run
Check C1d of the y=23 universal proof declaration, executed in the sandbox (run_typescript, 16MiB-class) and published as a single-file verifier `verify_y23_c1d.js` (node-re-runnable, fail-closed).

Scope (y=23 rows of the published uniform slice forms, verbatim TS transcription from verify_y22_universal.py lines 544-772, incl. _od/_ev):
- Anchor box: z0 in {8,9,10,15,16,17} (A8u K0999/K1000, A9u K1001, A10u K1002/K1011, A15u K1065, A16u K1077, A17u K1087), x=23..159, r=1..x+61.
- 3-way check: raw canonical engine H(x,23,z0,r) == A-form == cand23 transcription, on the FULL anchor box (124,944 pts). This extends the y=22 machine's own process (raw preflight on sub-box only) to full-scope raw anchoring. Engine: makePackedCanonical(159,23,19,220), NS=16,972,800, 2-bit packed ~4.25MB.
- Preflight sub-box (x=23..48, R<=x+z0+30): per-z point counts must equal the declaration exactly: [1911, 1937, 1963, 2093, 2119, 2145] (arithmetic-verified: 1703+26*z0), raw-vs-A bad 0 each.
- lowR reduction: z0 in {15,16,17}, x=23..159, R=1..z0+6, cand23(z0,x,R) vs single-token reference, 9,042 pts.

## Results (all gates PASS)
- raw vs A-forms: 124,944 pts, bad 0. Per-z 20,824 each (declaration-exact).
- A-forms vs cand23: 124,944 pts, bad 0.
- Preflight sub-box: pts [1911,1937,1963,2093,2119,2145] declaration-exact, bad 0 each.
- lowR: 9,042 pts, bad 0.

## Honest deviations from the y=22 machine spec
- lowR reference: the y=22 machine used its closed-form single_token(x,z,R) function (line 217). Here the K0832 single-token GAME engine S(x+23,z0,R) (makeSinglePacked(182,17,23)) is used instead. Game-level equivalent evidence; the closed-form transcription remains future work.
- Raw anchoring at full scope is STRONGER than the y=22 machine's sub-box preflight, not weaker.

## Status
- K1258 (y=23 candidate closed form) stays OBSERVED. Promotion requires the full machine battery (overall PASS, bad 0, 3x byte-identical, fail-closed tamper battery).
- 11x11 empty-board outcome: UNKNOWN. No verdict is claimed from these checks.