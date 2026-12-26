# y23 universal proof: C1b-equivalent raw anchors PASS (2026-12-26 22:42Z, long-lane)

## What was run
y=23 machine's C1b, mirroring the y=22 machine's structure with the family index shifted by one:
- (i) single_token closed form (K0832) vs raw canonical engine (H(x,0,z,R) == H_canonical(R,(x,),z)): z=0..20, x=1..20, R=0..x+z+20.
- (ii) cand22 (the PROVED y=22 form, B-child of every y=23 point) raw-anchored: z=0..24, x=22..35, R=0..x+z+36.
- (iii) x=23 multiset merger: H(22,23,z,R-1) == H(23,22,z,R-1) == cand22(z,23,R-1), z=0..30, R=1..z+50 (the y=22 machine's (21,22)/(22,21) merger with index shifted).

## Results (all gates PASS)
- (i) 17,430 pts bad 0; (ii) 27,125 pts bad 0; (iii) 2,015 pts bad 0. Total 46,570 pts bad 0.

## Engine hazard record
- (iii) first run used makePackedCanonical(23,22,...) while querying state (22,23): b=23 exceeds BM=22, so the flat index (a*B1+b) collides with a different state. Produced 176 false mismatches (first at z=1,R=26: a=2 vs b=0). Root cause: engine dims, not the forms. Rule: when querying non-canonical (a,b) pairs, BM must cover max b even if the canonical form never visits it. Fixed with BM=23.

## Status
- K1258 stays OBSERVED. 11x11 empty-board outcome: UNKNOWN.