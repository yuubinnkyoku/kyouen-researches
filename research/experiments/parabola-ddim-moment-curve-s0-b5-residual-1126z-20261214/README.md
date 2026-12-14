# B5: the >=5-block census residual, its affine m-rays, and census
# stabilization beyond the published window (s0 fast lane, 1126z
# session, 2026-12-14)

## Claim packaged (COMPUTED; finite machine verification, no
## universal theorem)

The Addendum-17 declared next target "the 5-block residual list"
(census states with >= 5 blocks solve none of the published family
templates: every template solver, and every proved L3 family
final form, has 3 or 4 blocks) is attacked here for the first
time.  Setting and census semantics are exactly the published
ones: relative coords A=0, W = [0..m-1] u [m+1..4m], unit exchange
step inc 2(y-x)+2, census = BFS at cap 20m (q20_extract.bfs,
pinned 0930z kit).

## Scripts (all pure integer arithmetic; two runs byte-identical,
## output/run1.log vs output/run2.log)

  b5_build.py   the >=5-block residual lists on [1,110]:
                5-block 8,863 + 6-block 784 + 7-block 1, each
                MATCHING the published no-template counts
                (K2312-era family-visibility kit, quoted in the
                cross-walk log); classify() hits among them: 0;
                census total on [1,110]: 26,954 states; depth
                histograms; at-cap counts.  Writes the compact
                digest output/b5-digest.json (full lists
                regenerable via build_lists()).
  b5_rays.py    ray structure: every grammar (canonical parent
                path) has at most one state per m; 5-block: 391
                grammars = 273 rays (272 clean affine + 1 quasi
                with a disclosed anomalous prefix at m=11 and a
                merge hole at m=12) + 119 sporadics (118
                singletons + the quasi prefix), all sporadics at
                m in [8,32]; 6-block: 67 grammars = 53 clean rays
                + 14 sporadics (m in [12,24]); 7-block: 1
                sporadic (m=21, inc = 20m exactly, the cap
                frontier).  Every ray member state and inc is
                affine in m (fit from the last two members,
                verified on all).  ALL 391 grammars have push-
                chain form (i <= j <= i+2, i non-decreasing).
                Writes output/b5-rays.json.
  b5_extend.py  beyond the window [111,130]: E1 all 1,340 ray
                predictions confirmed (grammar replay from W(m)
                reproduces the affine state + inc, state in the
                census; 0 fails, 0 beyond-window merge holes);
                E2 all 1,340 census >=5-block states have KNOWN
                grammars with exact ray-schema match, 0 new
                grammars; E3 the census canon set changes exactly
                once in [110,130]: at m=111 the canon (0,0),
                (1,1)^10 dies (a genuine census event, see
                b5_stab S1/S2).  Writes output/b5-extend.json.
  b5_stab.py    census stabilization:
                S1 event profile [1,1000]: 78 canon-set change
                    events; 776 birth canons, 576 death canons;
                    LAST BIRTH at m=38, LAST DEATH at m=111;
                    0 events on [112,1000].
                S2 the census canon set is CONSTANT (exactly 207
                    canons) for every m in [111,1000]; census
                    block profile there: 1 two-block, 32
                    three-block, 107 four-block, 63 five-block,
                    4 six-block.
                S3 the 207 stabilized canons admit affine schemas
                    fitted at (111,112) that reproduce the FULL
                    census (states AND inc values, pointwise) at
                    EVERY m in [113,1000] and at sampled m =
                    2000, 5000, 10000, 100000, 1000000.  All 207
                    inc slopes are <= 20 (slopes: 0x1, 2x1, 4x2,
                    6x4, 8x6, 10x9, 12x16, 14x22, 16x33, 18x50,
                    20x63).
                S4 death law: every one of the 489 checkable
                    death canons (those with >= 2 alive census
                    points) has an inc form with slope > 20
                    fitted from its last two alive m, and the
                    predicted death point floor(-b/(a-20))+1
                    equals the observed death m.  0 violations.
                S5 the push-chain family (0,0),(1,1)^k: general
                    slice (m != 2k) inc = 2(k+1)(m-k) (2,118
                    replay points); degenerate slice m = 2k is a
                    4-block state with inc = 2k^2+16k, alive
                    exactly for k in [1,12] (the cap condition
                    2k^2+16k <= 40k); 0 violations.  Chains
                    k <= 9 are immortal (slope 2(k+1) <= 20);
                    chain k = 10 (inc = 22m-220) is census-
                    visible exactly for m <= 110 and DIES AT
                    m = 111 -- i.e. the published census window
                    boundary m = 110 is EXACTLY the life end of
                    the last finite-life census family.
                    Writes output/b5-stab.json (published as
                    parts, see RECONSTRUCTION).

## RECONSTRUCTION (split outputs)

output/b5-rays.json (95,690 bytes, sha256 77f05912def7596c770bb8
14f179f294501ccb73c507f989ea3237ce6a520254) and output/
b5-stab.json (105,064 bytes, sha256 433ee248e4f3b93d1de3aa2b073a
48bc7c632388acdb7a8ca14b5a8b7911c6df) exceed the single-file
push transport budget of this environment; they are published
byte-exactly as concatenation parts:

  cat output/parts/b5-rays.json.part-*  > output/b5-rays.json
  cat output/parts/b5-stab.json.part-*  > output/b5-stab.json

(each part is covered by MANIFEST-sha256; the assembled hashes
above were verified locally by cmp).  Rerunning the scripts
reproduces both files byte-identically (two-run check in
output/run1.log vs output/run2.log).

## Headline reframing

Within machine-verified scope: the published census window
[1,110] is precisely the maximal unstable prefix of the census;
from m = 111 on, the census is a FIXED set of 207 affine schemas
(states and incs linear in m), stable through m = 1000 pointwise
and identical (canon sets and schema evaluations) at sampled m up
to 10^6.  CONJECTURE (stated, not proved here): the census canon
set is constant for ALL m >= 111.  Supporting structure: every
census state carries an affine inc form (S3 + the published
X2/X3 schema machinery); slope <= 20 families are immortal, slope
> 20 families die at a computable point (S4); the deepest
finite-life family, chain k = 10, ends exactly at 110.  A full
proof would need an a-priori census-classification argument
(no new grammars for m > 1000), which is NOT provided here.

## Epistemic status

All results on this page are finite computations / finite
verifications (COMPUTED).  No universal reachability theorem is
claimed here.  The >=5-block ray grammars are BFS parent-tree
paths; their replay is exact arithmetic; ray AFFINE forms are
fitted and verified on every member in range.  11x11 empty
board: UNKNOWN, untouched; verdicts not consumed; check.py /
build.py not run (no repo checkout, fast-lane convention;
user's computer unreachable, scheduled task).

## Reproduction

  python3 scripts/b5_build.py    # ~10 s
  python3 scripts/b5_rays.py     # ~2 s
  python3 scripts/b5_extend.py   # ~10 s
  python3 scripts/b5_stab.py    # ~30 s

Requires the pinned sibling kit
parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214
(q20_extract.py, anchor_ladders.py) at ../.. relative layout.
