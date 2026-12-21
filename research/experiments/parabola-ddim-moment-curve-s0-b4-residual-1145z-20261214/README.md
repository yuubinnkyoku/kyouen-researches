# The FOUR-block census residual, structured: affine m-ray
# decomposition of the K2314 leftover (s0, 1145z)

Step 1 of the B4 lane: the 4-block layer of the census residual
on [1,110] (cap 20m, published BFS semantics), the remaining
unstructured block layer after K2314's six proved ladder families,
the K2313 anchor-push web, and DZ q=0 (K2328).  The 3-block
residue-67 side is closed and machine-audited; the >=5-block side
is structured by the parallel 1126z B5 kit.  This kit reproduces
the whole published 4-block accounting from scratch and then
decomposes the not-yet-family-ized leftover itself.

## What is proved here vs. reproduced

Reproduced from scratch (independent machinery, pinned published
blobs): the census total (C1), the K2310 four-block residual dump
via the ten published template solvers (C2), the K2314 six-family
coverage and the 10,419-state / 255-canon-group leftover (C3),
the K2313 anchor-ladder dump position (C4), the DZ q=0 natural
domain (C5).  No new family is proved in this kit; the six
families and K2313/K2328 are re-run through their pinned
machinery as coverage oracles.

New computed facts (this kit):

  * C5 position: BOTH cap-20m-visible DZ q=0 members
    (w,p) = (1,1) at m=2, inc=36 and (2,1) at m=5, inc=100 lie
    in the 4-block dump AND in the 10,419 leftover.  K2328/K2329
    fixed only the 3-block 67-side position (0 coverage there);
    the 4-block position is new.  Leftover states covered by NO
    proved family at all (six ladders, K2313, DZ q=0): 9,881.
  * C6, the core: the 255 leftover canon groups decompose into
    226 clean affine m-rays + 3 quasi rays (anomalous prefixes,
    3 members) + 0 non-affine multi-member groups + 26
    singletons.  Ray members 10,390; sporadics 29 (sporadic m in
    [1,36]); 3 m-holes inside ray spans.  Grammar form: 254/255
    are push-chains (i <= j <= i+2, i non-decreasing); the single
    violation is the grammar [(0,0),(0,2),(0,3)].  Each clean ray
    carries an affine schema (state endpoints and inc linear in
    m) fitted from the last two members and verified on ALL
    members.
  * C7: m-partition and depth histograms, at-cap counts (220),
    and the top groups with their grammar paths -- the direct
    input for the next L3-style family-ization pass.
  * C8: beyond-window probe.  Of the 229 rays, 83 are alive at
    m=110; at every m in [111,115] BFS finds each canon present
    and the in-window affine schema reproduces the state AND the
    inc exactly (pointwise).  No death, no mismatch: the affine
    extrapolation is not bounded by the window edge observed so
    far (a probe, NOT a universal claim).

## Disclosed accounting discrepancy (recorded, not resolved)

C4: the K2313 ladder points inside the dump number 1,500 here
(published K2313 P7 = 1,500 MATCH); the union with the six
families is 3,095.  The K2314 T6 union 3,097 used a ladder share
of 1,502; the 2-point difference at the domain edge is the
already-disclosed K2314-README discrepancy between the two ladder
enumerations.  No effect on either claim; both 3,095 and 3,097
are recorded.

Also recorded: the raw 3-block no-template residual at C2 is
2,529 (the input of the residue-67 pipeline); the published 173
arises only AFTER the proved L3 family coverage subtraction, not
at the dump stage.

## Machine checks (273 checks, two runs byte-identical, ~1.2 s)

  C1  census reproduction: BFS at cap 20m for every m in [1,110],
      total 26,954 (published B5 tie-in MATCH).
  C2  dump reproduction from scratch: every census state against
      the ten published template solvers; no-hit 4-block states
      exactly 12,978; per-block no-template profile
      {2:159, 3:2529, 4:12978, 5:8863, 6:784, 7:1}.
  C3  six-family coverage 2,559 (MATCH); leftover exactly 10,419
      states in 255 canon groups (MATCH).
  C4  K2313 points in dump 1,500 (P7 MATCH); union 3,095
      (disclosed 2-point difference); leftover ladders 536;
      leftover after K2313: 9,883.
  C5  DZ q=0: 376 members / 2 visible (MATCH); both visible
      members in dump and in leftover; combined uncovered
      leftover 9,881.
  C6  affine m-ray decomposition of all 255 groups (fit + verify
      on all members; quasi-prefix, sporadic, m-hole, push-chain
      accounting).
  C7  m-histogram, depth histogram, at-cap, inc/20m min 0.3000,
      top-10 groups with grammar paths and K2313 share.
  C8  beyond-window extension probe m in [111,115] for the 83
      rays alive at m=110: canon presence + exact affine schema
      (state and inc), pointwise.

All arithmetic exact (Python ints).  Deterministic; run twice,
byte-identical (md5 1e76e2eff8078f955f9d09abc85847fd).

## Reproduction

    python3 scripts/b4_build.py        # ~1.2 s; prints the check
                                      # log; writes
                                      # output/b4-log.json

Dependencies (pinned published blobs, see MANIFEST-sha256):
q20_extract.py and family_visibility.py from the 0930z kit,
residual_ladders.py from the 0545z kit (the K2313 anchor-ladder
closed forms are inlined verbatim from the pinned 0930z
anchor_ladders.py semantics).  The published 502KB dump JSON is
NOT used: the dump is rebuilt from the template solvers.

Output: output/b4-log.json (compact machine log; 67,071 bytes).

## Status of the 11x11 goal

No verdict on the 11x11 empty board is claimed or implied.  The
4-block leftover (10,419 states) remains UNSOLVED; this kit gives
its complete affine-ray skeleton as the substrate for the next
family-ization pass, not a coverage claim.

## Step 2 (1215z): family-template census + the death law
(b4_families.py, 12 checks, run twice byte-identical; input: the
step-1 b4-log.json, sha256-pinned below)

  D1  The 229 rays (226 clean + 3 quasi) collapse, by the pair
      sequence of their run-collapsed grammars, into 45 distinct
      FAMILY TEMPLATES (counts kept as parameters): 23 templates
      of 1 ray, and large ones -- ([0,0],[0,1],[1,1],[2,2]) with
      67 rays (inc slopes 8..34, even), ([0,0],[0,1],[1,1],
      [1,2],[1,1],[2,2]) with 30, ([0,0],[0,1],[1,1],[1,2]) with
      18, then 15, 12, 9, 7, 6...  The family-ization workload is
      therefore ~45 universal-template proofs, not 226 per-ray
      ones; the top 8 templates carry 164 of the 229 rays.
  D2  THE DEATH LAW HOLDS EXACTLY ON THE 4-BLOCK SIDE: of the
      229 rays, 83 are immortal (inc slope <= 20) and 146 are
      windowed (slope > 20); every one of the 146 windowed rays
      died at EXACTLY the K2330 R5 predicted point
      death_m = floor(-b/(a-20)) + 1 (146/146, 0 violations).
      Independent cross-validation of the B5 law from the
      4-block leftover side.
  D3  The dichotomy is total: alive at m=110 <=> immortal.  All
      83 rays alive at 110 have slope <= 20; 0 windowed rays
      survive to 110.  This explains C8 (the probe survivors are
      exactly the immortal rays) and matches the B5 census
      stabilization (K2330 R4, last death m=111).
  D4  The 26 singleton grammars form 16 templates; the 29
      sporadics reuse a ray template in 21 cases (quasi anomalous
      prefixes and in-window degenerates), non-template in 8.

Output: output/b4fam-log.json (31,395 bytes; template table with
member rays, slopes, count sets).

## Step 3 (1330z): parametric closed forms per template
(b4_paramfam.py, 297 checks, run twice byte-identical; input: the
step-1 b4-log.json, sha256-pinned below)

Model: within a family template (fixed collapsed pair sequence),
let the run-count positions that actually VARY among the
census-reachable members be the parameters.  Hypothesis (verified,
not assumed): every schema coefficient (state endpoint slopes and
intercepts) and the inc slope/intercept of every member ray is an
exact multilinear polynomial of degree <= 2 in the varying counts
-- the same shape as the published family closed forms (K2313 web
inc = (2a+6b+8)m + 2ab + 2a + 2b + 2; B_k inc = (2k+10)m - 2k^2
- 4k).

  F1  Per template: the varying-count positions, the fixed-count
      affine relations, and the AFFINE HULL of the reachable
      count vectors (the counts are usually affinely dependent,
      e.g. positions 1,3,5 always equal; fits are done in exact
      integer hull coordinates).
  F2  Per template: exact rational fit (Fraction arithmetic,
      overdetermined solve on ALL members, full verification on
      all members) of every coefficient on the degree-<=2
      multilinear basis, with fallback cascade deg2 -> deg2ns ->
      bilin -> lin.  RESULT: of the 44 clean-ray templates, 22
      admit an EXACT closed form (deg2: 11, deg2-loo: 1, deg2ns:
      8, lin: 2), covering 204 of the 226 clean-ray members; 22
      single-member templates; 0 with no exact form.  Example:
      the 67-member template ([0,0],[0,1],[1,1],[2,2]) with
      varying counts (b,d) at positions (1,3) has
      inc = (4+2b+2d)m + (-4-2b-6d-2bd-2d^2), verified on all 67
      members.
  F2-loo  The single template that resisted the plain cascade
      ([0,0],[0,1],[1,1],[1,2],[1,1],[1,2],[1,1],[1,2],[1,1],
      [2,2], 9 members) is resolved by LEAVE-ONE-OUT: exactly one
      member (all varying counts = 1) is a merge-degenerate
      anomaly at the domain edge (its block-2 hi endpoint is 1
      where the pattern gives f+3); the remaining 8 members fit
      an exact deg2 form (rank-deficient but consistent -- the
      kept members do not span all basis functions; the recorded
      coefficient vector is a valid non-unique certificate
      verified pointwise on all 8).
  F3  The closed-form coefficient tables for all 22 fitted
      templates are recorded in the machine log -- the direct
      targets for the symbolic grammar-replay proof pass.

NOT a universal claim: the closed forms are verified on the
census-reachable members only (m in [1,110] plus the C8 probe
range); universality in m and in the counts needs the symbolic
grammar-replay proof (future pass).

Output: output/b4fam3-log.json (16,369 bytes; class histogram,
hull dimensions, per-template coefficient tables, the anomalous
member).

## Step 4 (1445z): box verification of the closed forms by
direct grammar replay (b4_boxverify.py, 4,021,737 checks, run
twice byte-identical, ~35 s; inputs: the step-1 b4-log.json and
the step-3 b4fam3-log.json, sha256-pinned below)

The step-3 closed forms were fitted and verified on the
CENSUS-REACHABLE members only.  This step replays the grammars
(pair sequences applied to W(m) through the pinned sym_apply
semantics) far outside that domain and compares with the
closed-form predictions, in the same integer hull coordinates
as step 3.

  BV1  Full independent re-derivation of the C6 schemas: all
      226 clean rays replayed at every member m -- 10,087
      member states, every one reproducing its stored affine
      schema (state AND cumulative inc) exactly.  The C6
      schemas (fitted from the last two members) are re-proved
      from scratch, member by member.
  BV2  Box verification: each of the 22 fitted templates, every
      count vector of a box around the census points (each
      varying count in [1, max(12, census_max+4)], cap 20),
      every m in [1,150].  TOTAL: state-exact 144,986 replays,
      of which full (state+inc) 97,884 and inc-only 47,102;
      state mismatches 76,761 -- ALL against DEGENERATE
      predictions (a block lo > hi or blocks not
      sorted-disjoint: the affine forms undershoot their own
      domain at small m); HARD state mismatches (valid
      prediction, different state): 0.  Wherever the grammar
      replays onto the census block structure, the step-3
      STATE closed forms are exact -- counts far outside the
      reachable staircase, m far past the death points, inc
      past the cap.  Example: the 67-member template is
      state-exact on its whole box (26,028 replays, incl.
      inc), from m=8 up.
  BV2-INC  CORRECTION to the step-3 reading: the fitted INC
      polynomials are LATTICE-RESTRICTED certificates.  In
      47,102 box replays the state form is exact but the
      fitted inc is off (e.g. by 2 for the 9-member
      deg2-loo template at counts outside its reachable
      lattice): the reachable count vectors satisfy affine
      relations, and the degree-<=2 inc fit is only pinned
      on that lattice.  The TRUE universal inc is the state
      function inc = norm(state) - norm(W(m)) (each step's
      2(y-x)+2 telescopes), which the STATE forms give
      exactly wherever they apply.  The step-3 inc forms
      remain exact ON the census-reachable members (BV1
      re-proves this) and on every box point that lies on
      the reachable lattice.  Templates whose reachable
      lattice is full-dimensional in their varying counts
      (e.g. the 67-member deg2 template) extrapolate
      exactly on the whole box.
  BV3  New territory: 3,320 box replays are census-visible
      (inc <= 20m) at m in [111,150] -- beyond every
      published census window (K2333 reached [111,130] for
      the immortal rays); 2,880 are state-exact (2,800
      full), the remaining 440 are merge-degenerate
      structures at the domain edges, 0 hard mismatches.

NOT a universal claim: a finite box, not all counts; the
symbolic grammar-replay proof remains future work.  But the
box evidence sharpens its target: prove the STATE forms
symbolically and DERIVE the inc from them.

Output: output/b4fam4-log.json (20,206 bytes; per-template
statistics, inc-only and hard-mismatch examples).

## Step 5 (1530z): the natural-domain law (b4_domain.py,
399,952 checks, run twice byte-identical; inputs: the step-1
b4-log.json and the step-3 b4fam3-log.json, sha256-pinned)

BV2 (step 4) showed the STATE closed forms are exact wherever
they predict a non-degenerate sorted-disjoint configuration.
This step pins down that domain exactly:

  D1  per fitted template, per count vector of a box (varying
      counts in [1,6]), the minimal m in [1,121] with a non-
      degenerate prediction AND an exact replay match.
  D2  THE NATURAL-DOMAIN LAW: the boundary m0 is an EXACT
      LINEAR form in the varying counts for ALL 22 fitted
      templates, fitted by exact rational solve on all
      sampled vectors, 0 violations.  Examples: the 67-member
      template m >= b + 2d + 5; the 30-member template
      m >= 7 + 2b + 2d; the 18-member template m >= 5 + b + d.
  D3  THE CENSUS EDGE LAW: for every one of the 204 census
      member rays of the fitted templates, the ray's first
      member m (mlo) EQUALS the fitted m0 at the member's
      counts -- 204/204, 0 exceptions.  The census ray spans
      begin exactly at the natural domain boundary: the
      schema's validity domain [m0, inf) and the census
      visibility domain share their lower edge; the upper
      edge is the visibility death (step 2 D2).  The domain
      coefficients are small non-negative integers (0..4),
      suggesting a per-pair contribution rule -- the first
      lemma target for the symbolic grammar-replay proof.

NOT a universal claim: sampled boxes, m in [1,121]; the
symbolic proof of the domain law (and of the state forms on
m >= m0) is future work.

Output: output/b4fam5-log.json (8,951 bytes; per-template
domain forms, mlo cross-check table).
