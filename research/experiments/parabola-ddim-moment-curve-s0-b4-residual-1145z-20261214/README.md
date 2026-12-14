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
