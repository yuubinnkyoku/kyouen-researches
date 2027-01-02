# 2027-01-02 0245z fast lane: caps m4 T33-EXACT kit + K8488

Session deliverable of the 0245z fast-lane run (caps m4 row),
resuming from the 0215z->0300z session's T32-EXACT (K8487,
commit 91cf02b0) next-resume point (1) T33-EXACT.  Before
starting, latest main was re-probed: the only newer commit was
e9bfe05a (0130z long-term lane, T31 third-party xcheck kit - no
T33 claim, no K-number consumption), so this session's T33
claim is not a duplicate; a repo-wide search confirmed no
T33-EXACT / t33exact publication and that the new depth-3 pin
value was previously unpublished anywhere in the repo.

## Deliverable: Theorem T33-EXACT (K8488)

d_33(0)|(a,v) complete zero set (universal, hand proof): for all
integers a >= 34, v >= 0, d_33(0)|(a,v) = 0 iff
0 <= v <= (a-34)//33; strictly positive outside for a >= 41,
with EXACTLY SEVEN exception rows a = 34..40 fully
characterized (a=34 v in {1,2,3} - the THIRD EVER
three-negative row; a=35..37 v in {1,2}; a=38..40 v=1 - a=40
the SECOND EVER a=k+7 exception row; a=41 clean).  w(33) = 7,
the SECOND seven-row band (bandwidth law floor(96/13) = 7,
39f5f3b2 peek forecast confirmed universally); the interior
shape repeats k=31/32 a THIRD time (depth-3 head + three-row
depth-2 block + three single-negative rows), and the k=34
finite scan repeats it again - the w=7 shape is STABLE across
four consecutive k.  This closes the t=0 column at k <= 33.

New pin: d_33(34,3) =
-655760850402115976331106139849389352567709121527152640000000
- the THIRD EVER depth-3 value (after d_31(32,3) and
d_32(33,3)), repo-wide unpublished before this commit,
two-path verified in G5 (engine NumL sums vs W*Q polynomial
evaluation), sign independently re-derived by the G6 off=4
shift certificate (the THIRD EVER off=4 slice).

Structural facts established (all machine-verified inside the
kit):

- BASE a0(33) = 114 (THRESH-FLIP 26th consumption; A=113 fails
  cond2; base list a0(5..33) now 29 consecutive predictive
  hits), N = 81 = a0(33)-33 EXACTLY minimal (E_N scan at base
  112, rows 0..32, N=55..81; minimality pattern CONTINUES).
- E_N failure table: N=80 fails ONLY on row 32 ({32: 3}) - the
  k=32 degenerate same-row PAIR (N=77/76 both {31:3}) does NOT
  repeat; N=79 is already {31:4, 32:3} (strict staircase
  back); N=78 {30:5, 31:4, 32:3}; N=55 rows 15..32 with
  staircase count(i) = 35-i (20, 19, ..., 3 over 18 rows, 207
  negatives).  Full table in output/t33_verification.json.
- B33 (BRACKET-DECOMP 27th consumption) is the FIRST bracket
  containing d_31 (528 d_31 + 10912 d_30 + ... + 1023 d_1);
  d_31 re-tie a >= 38 per K8486.  The explicit B32 list (30
  values) is published here for the FIRST time (K8487
  published only the closed formula); the kit literals were
  machine-generated from the formula.
- S-side convention 5th consumption: mult power 32 = divisor
  k-1 = deg(Q_33), both sides s-degree 32 (33 coefficients
  each, fifth consecutive k aligned); bivariate 34x33 grid
  zero mismatches on the first run.
- Grid sizes RE-DERIVED from degrees and confirmed by
  measurement: the handoff memo's agrid=range(34,67) (33 pts)
  / apts=range(45,78) (33 pts) / spts=range(45,77) (32 pts)
  were EACH ONE ENDPOINT SHORT - the correct grids are
  range(34,68) (34 pts, deg_a <= 33), range(45,79) (34 pts),
  range(45,78) (33 pts, deg_a <= 32); the short grids produce
  5/5/10 family-validation mismatches at the probe stage.
  Lesson re-confirmed: derive grid sizes from the degree and
  verify by measurement, do not trust handoff endpoints.
- Slices: 80 small-a slices (a=34..113, counts 77 -> 80),
  FOURTEEN band-2 slices a=100..113 (matching the K8487
  outlook exactly), regime (ii) first nonempty at a=65,
  off plan 34->4 / 35..37->3 / 38..40->2 / 41..66->1 /
  67..99->2 / 100..113->3 (all 80 shift certificates pass).
- M33 drift (finite observation): top slice a=113 opens at
  v=326 - the series k=26..33 is 1986, 452, 251, 173, 542,
  254, 1214, 326: the opening FALLS BACK INSIDE the [200,700]
  window, so k=32's clean-top-slice was a ONE-OFF; fully
  dirty a=34..112 (79 rows), a=113 PARTIAL 375/501.

## Kit

`research/experiments/caps-m4row-t33exact-20270102/`: fresh
from-first-principles verifier (no literal object tables; all
objects recomputed at run time), stdlib only, deterministic,
fail-closed.  8 gates ALL PASS: 65,053 checks in ~61 s;
output md5 58b5f23bae9119ae1f898d5d03aa77d3, byte-identical
rerun.  Tamper battery 10/10 detected (band, q33lead, engine,
a0, nexp, excpin1, excpin2, r32p, bcoeff, pair).

Machine-splice discipline: NO pin table was hand-typed.  The
95 lineage pins were machine-spliced from the published T32
kit source (91cf02b0) and the 16 k=33 pins machine-extracted
from the published peek log 39f5f3b2 (regex over the exact
values section); the builder cross-checked all 111 against
the engine before writing the kit, and the first G5 run was
CLEAN (vs k=28/29/32's hand-typing slip history).  The only
newly typed literal is the new pin d_33(34,3).

## T34 outlook (exact integer checks run in this session)

a0(34) = 119 (A=118 fails cond2; matches 5c54cac8), NEXP
expected 85, band-2 slices a=103..118 (SIXTEEN, band_34 =
(a-35)//34, endpoints evaluated directly per the c6440a81
lesson), w(34) = 7 same shape (finite scan: 3-neg at 35,
2-neg 36..38, single 39..41, clean 42 - third consecutive
seven-row band), regime (ii) at a=67, B34 first bracket with
d_32 (re-tie a >= 40 per K8487's a=33..39), S-side mult power
33, E_N scan base 117, a0(35)=123 / a0(36)=128 watch
continuing.  The k=34 peek pins (16 values, a=35..42) are
published in 39f5f3b2 and ready for the T34 kit's G5.

11x11 empty board: UNKNOWN.  Verdicts NOT consumed.  WIN/LOSS
adjudication is the chain owner's prerogative.  check.py /
build.py not run (PC unreachable, scheduled task).
