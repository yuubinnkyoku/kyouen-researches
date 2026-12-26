# y23 universal proof: cand22 transcription + C2b-equivalent identity rows PASS (2026-12-26 22:31Z, long-lane)

## What was run
1. cand22 (Y=22 published closed form, from verify_y22_universal.py lines 390-466) transcribed to TS and raw-anchored: z=0..25, x=22..78, R=0..x+z+31, 140,049 pts vs canonical engine (1.64MiB packed).
2. y=23 C2b-equivalent: deep-tail identity rows z in {60,72,84,96,108,120,240,400}, x in 23..78 step 5, R=1..x+z+31, 21,984 pts. Each point checks mex(opts23) == cand23, where opts23 = [A-child, B-child, z-child]: A = cand22(z,23,R-1) on the x=23 merger row (multiset (22,23)==(23,22)), else cand23(z,x-1,R-1); B = cand22(z,x,R-1) (the PROVED y=22 form); z-child = 1^cand23(z-1,x,R-1). Tail rows R>=x+z+24 also checked against (x+23)%2 (K3487).

## Results (all gates PASS)
- cand22 raw anchor: 140,049 pts, bad 0, sum 81,588, hist {0:69485, 1:59540, 2:11024}.
- Identity rows: 21,984 pts, bad 0; tail 768 pts, bad 0.

## Transcription hazard record (recurring)
- The JS negative-modulo hazard struck again in cand22: Python `d % 2 == 1` is true for negative odd d, JS `d % 2 === 1` is not. First run produced exactly 26 false mismatches (first at (z,x,R)=(23,22,56), raw 0 vs cand 1: the odd-d base-row branch was skipped and the point fell through to b22||band||tail). Fixed with pmod-based isOdd() in the two odd-d branches of in_P22. All published y=2x verifiers must use pmod for any parity test on d = x - z.

## Significance
- K1258 (cand23) now survives its first large-scale structural identity check: at every tested point its value equals the mex of the PROVED y=22 B-child, its own A-child, and its own z-child, out to z=400. This is the strongest closed-form evidence for K1258 so far, but it is NOT the full machine battery: K1258 stays OBSERVED.
- 11x11 empty-board outcome: UNKNOWN.