# n11 k26 415114 15M adoption-premeasure PRE-DECLARATION SCRATCH (2026-11-30)

Sixth-host pre-declaration scratch for the k26 415114 15M canonical
LOSS-row ADOPTION PREMEASURE, prepared while the k21 adoption Part is
still unpublished by its owner (single-owner sequencing holds: the k22
adoption Part belongs to this lane and remains gated on the owner's
k21 adoption Part; NOTHING here adopts a row, consumes a verdict, or
claims a board outcome).  This scratch extends the same-session k25
premeasure and k26 reescalation scratches (commit 580e0a08) with the
FULL k26 adoption-premeasure measurement (three-region clone of the
published k22 refresh, three byte-identical runs) and the
pre-registered k26 deltas, plus the k27 415115 15M reescalation
pre-declaration scratch published separately in the same push.

## Situation at HEAD

Latest main re-fetched before this scratch and again before the push
(HEAD 580e0a08 = this session's own first push; no foreign commits in
between; the k21 415109 15M adoption Part is still NOT published).
The k22..k26 adoption Parts are all pending in sequence.

## Environment

Identical sixth-host environment as the same-session k25 premeasure
scratch (gate sources 154f3b7a trio sha-verified, zig 0.13.0
d45312e6, host binary ee968589..., k18 calibration raw byte-exact
04975a19... INCLUDING wall_s 5; five pinned refresh inputs
54f9c364/b658290a/954d3a10/78655e94/81d23160 sha-verified; k16..k20
head caches and k17..k20 increments sha-verified; the ten-step
hand-merge calibration through the k25 SCEN candidate 887ba409...
all byte-exact, per the same-session k25 premeasure scratch).

## k26 SCEN candidate

k25SCEN + the measured k26 LOSS row
`s5verdict,1152956688978936865,0,5,2,3481602` (pinned by the
same-session k26 reescalation scratch, GATE-PASS
85,15000000,2,3481602) gives the **k26 SCEN candidate
b5ed68637ee829327c820ceae9b4fe1bb187ed9b279e025e636fe4cc1bfaa5d2
(6,934 rows WIN 234 / LOSS 6,700, insert row-pos 0-based 1159)**.

## k26 premeasure clone (three regions, pre-registered measurements)

- Clone refresh-premeasure-k26-415114.py (sha256
  94a2fd519a5438a032713b8c1e9e779f356001954a4cac929fe9e89252cdaff2)
  = machine byte-clone of the published k22 refresh f306885e
  differing in EXACTLY the three regions (docstring, CACHE path ->
  n11-k26-415114-15m-adoption-premeasure-20261129/scen/...,
  expected cache sha -> b5ed6863...); the computation region is
  byte-identical (machine-verified by reverting the three regions and
  comparing bytes).  Run 3x against the k26 SCEN candidate: all three
  runs BYTE-IDENTICAL:
  summary 8a128acc0817b45fcb0f789c3f4d69a21876398b9f20d2af882eb3e334b89ea7,
  closure-classes 40dbd5f7933bce17b4afa34f856cec29d594c6bbbfd849839e9c92abf5497a32,
  per-root-coverage 4d25d0d93e2e5508fa42ef32ab84489295cbaf8755b648c17164eada28e2379c,
  probe-worklist a4f665c364b8df5b7ba655cd779a38d3c9a23d9e5208fcea63f3be8408b07b3d
  (3,712,641 B; size-policy non-public, regenerable).
- MEASURED k26 premeasure deltas (pre-registration for the later k26
  adoption premeasure/reaudit, all measured at the k26 SCEN candidate
  against the sixth-host k25 premeasure baseline):
  - census: ZERO flips (unknown 34,334 / excluded_now 186 / free_now
    39 / excluded 390 identical on both sides).
  - ladder: 796 rows STAY, membership churn ZERO, SINGLE-cell churn:
    the serving class 12264 rank 1 unknown_now 16 -> 15 via its OWN
    row; NO rank churn anywhere else, NO tie-crossing (the k23/k24
    pattern, unlike k22/k25).
  - **MEASURED owner union of s5 415114 = [12264, 12295, 12296,
    24706]** - all four are immediate direct-superset owner
    descendants of the adopted row (the k20..k25 pattern); co-owners
    12295, 12296 and 24706 are ALL OFF-LADDER (absent from
    closure-classes.csv).  Method: graph s4_cost membership of the
    adopted s5 index, calibrated in the same-session k25 premeasure
    scratch by reproducing the published k20/k21/k22/k23/k24 unions
    and all their published dual frames (20 cost + 20 direct pairs)
    exactly.
  - dual frame (is_direct = mask-contained, cbits+1 stones, the
    published k20 measurer e4a38925 definition): cost frames 12264
    16 -> 15, 12295 104 -> 103, 12296 106 -> 105, 24706 112 -> 111;
    direct frames 12264 16 -> 15, 12295 42 -> 41, 12296 71 -> 70,
    24706 75 -> 74.  ALL FOUR direct frames drop (the k20 pattern).
  - update8 resolved 319 -> 320 (remaining_now 31,321 unchanged,
    groups_free_now 131 unchanged, win_hit_groups 40 unchanged with
    the identical group list).
  - joint greedy 43,217 UNCHANGED (unique_groups 2,115 unchanged) -
    the first zero-change joint-greedy step AFTER the k25 +54 change
    (the first non-zero change of the chain, same-session k25
    premeasure scratch).
  - root 5 single reroute 2,848 -> 2,847 (the ONLY per-root greedy
    churn; free_thirds_now churn ZERO on all 20 roots).
  - group_best_options_nonfree 2,076 unchanged.
  - worklist 64,219 -> 64,218 (-1, the adopted row 415114 is listed
    ONCE in the baseline probe-worklist, probe_order 1 serving 12264,
    single-serving unlike k22/k25): new head **k27 = s5 415115, key
    1152921504606848033:64, legal 77, serving class 12264
    unknown_now 15**; second s5 415116 key
    1152921504606848033:8 legal 91; third s5 415117 key
    1152921504606848033:33554432 legal 91.
  - inputs 6,933 -> 6,934; cache_rows_in_universe 1,089 -> 1,090;
    known_universe_indices 1,112 -> 1,113.

## VOID clause

The gate replay rows are self-contained (row key + budget fully
determine the search), but the SELECTION context is not: this
scratch assumes the k21/k22/k23/k24 adoption merged heads will be
byte-identical to 30db3ff3... / f8691176... / 18c12d75... /
f2db44e2..., the k25 adoption merged head byte-identical to the k25
SCEN candidate 887ba409..., and the worklist head at the k26
selection equal to s5 415114.  If any adoption Part produces a
different merged head, or if the worklist head at the actual k26
selection differs, this scratch is VOID as a pre-registration and the
formal k26 reescalation and premeasure must re-derive and re-run
everything fresh (the gate row result stands as an experiment fact
about one s5 position either way; the hand-merge, clone-construction
and measurement procedures remain reusable).

## Semantics (no verdict consumed)

A LOSS row is an experiment fact about ONE s5 position.  It is NOT a
verdict for the serving class 12264, NOT a win-hit, NOT a coverage
event, and NOT an adoption.  Nothing was adopted in this scratch and
no canonical adoption effect is asserted; the deltas above are
MEASUREMENTS of the premeasure mechanism at the SCEN candidate,
pre-registered for the later fail-closed reaudit.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every closure
class (12264, 12295, 12296, 24706 and all co-owners): UNKNOWN.
Nodes and wall_s are bookkeeping, never verdicts.

## Reproducibility notes for the next session

- The premeasure clone needs ONLY the five pinned refresh inputs +
  the k26 SCEN (= the published k20 head of record a6dfdd15... + the
  k21..k26 verdict rows, hand-merge calibrated as above; the k25/k26
  rows are pinned by the same-session k25 premeasure and k26
  reescalation scratches).
- Working tree /home/user/lane66/ may be lost to env reset; every
  artifact above is reconstructible from published bytes using this
  log plus the same-session k25 premeasure scratch and the published
  k24/k25 scratches 40fd6451 / 9d7b9b1a.
- Re-fetch latest main before any further step (hourly parallel
  runs; this lane's k22 adoption Part is gated on the owner's k21
  adoption Part).
