# X2 — external mutations (scratch copies, published kit untouched) — 3/3 kill

All mutations applied with sed to scratch copies under a separate directory;
the published kit files were never modified (post-run sha256 re-verified 3/3).

| mut | change | expected detection | observed |
|---|---|---|---|
| MUT-A | square budget 4 → 6 in CHK-THRESH-SQ | threshold flips | **kill**: `square threshold n0: got 158 expected 72` (CHK-THRESH-SQ FAIL, rc=1) |
| MUT-B | KP4 budget 4 → 4.1 (41/10) | KP4 pins break | **kill**: `KP4(140): got 113 expected 111` + chain `new up-set k=12: got 134 expected 133` (CHK-KP4-TABLE + CHK-LB3-UPSET FAIL) |
| MUT-C (own) | census budget 4(n−1) → 3(n−1) | 4-corner circles violate | **kill**: `square budget violations: got 4301 expected 0` (CHK-CENSUS-SMALL FAIL) |

MUT-A/MUT-B follow the kit README's own suggested external mutations; MUT-C is
this session's own (distinct from the 1720z set, whose MUT-C/D were a sqrtLo
off-by-one and an Lmax denominator change). The kit's internal CHK-MUT (3
mutations) runs in every X1 execution and passed 3/3.
