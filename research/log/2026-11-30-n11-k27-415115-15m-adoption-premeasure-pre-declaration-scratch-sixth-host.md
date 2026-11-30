# n11 k27 415115 15M adoption-premeasure PRE-DECLARATION SCRATCH sixth host (2026-11-30)

Sixth-host pre-declaration scratch for the k27 415115 15M
adoption premeasure (the worklist-head LOSS pinned by the k27
reescalation scratch 0e4b4a41), prepared while the k21 adoption Part
is still unpublished by its owner (single-owner sequencing holds; the
k22 adoption Part belongs to this lane and stays gated; NOTHING here
adopts a row, consumes a verdict, or claims a board outcome).

## Situation at HEAD

Latest main re-fetched before this scratch and again before the push
(HEAD 0e4b4a41 = this session's own second push, fetch-back verified;
no foreign commits in between; the k21 415109 15M adoption Part is
still NOT published).  This scratch extends the pre-declaration
chain (k24 premeasure 40fd6451, k25 premeasure 580e0a08, k26
premeasure 0e4b4a41).

## k27 SCEN candidate (hand-merge chain, machine-typed)

The k27 SCEN candidate = the k26 SCEN candidate b5ed6863... (6,934
rows WIN 234 / LOSS 6,700) sort-inserted with the single k27 LOSS row
`s5verdict,1152921504606848033,64,5,2,2073418` (the GATE-PASS
77,15000000,2,2073418 row pinned by the published k27 reescalation
scratch): (lo,hi)-ordered insert at row-pos 0-based 106, giving
6,935 rows WIN 234 / LOSS 6,701, sha256
7a457795831f65a25edd70a1123394d7339913e390702558ebac7bfb8f9c3c00.
Twelve-step hand-merge calibration state: the first eleven steps
(k16..k26 SCEN) reproduce published pins byte-exactly (re-verified
this session against the same-session k26 premeasure assets), the
twelfth step is this new candidate.

## k27 premeasure clone (three-region byte-clone)

refresh-premeasure-k27-415115.py sha256
7973ced75bc1bfa4a323e4576ed263b554a8931353904f20de4f6ada78495ae7:
a three-region byte-clone of the published k22 refresh f306885e...
(docstring, CACHE path, expected cache sha); the computation region
is machine-verified byte-identical by reverting the three regions.
Run 3x from cold: all outputs BYTE-IDENTICAL across the three runs
(refresh-summary 2637a400..., closure-classes 1ec38081...,
per-root-coverage a27babc5..., probe-worklist 24b17533...
3,712,587 B).

## MEASURED pre-registered deltas (vs the sixth-host k26 premeasure baseline)

- census: ZERO flips (unknown 34,334 / excluded_now 186 / free_now
  39 / excluded 390 identical on both sides; the measurer definition
  recount agrees with the refresh census on both sides).
- ladder: 796 rows STAY, membership churn ZERO, SINGLE-cell churn:
  the serving class 12264 rank 1 unknown_now 15 -> 14 via its OWN
  row; NO rank churn anywhere else, NO tie-crossing (the k23/k24/k26
  pattern, unlike k22/k25).
- **MEASURED owner union of s5 415115 = [12264, 12322, 12336,
  15587]** - all four are immediate direct-superset owner
  descendants of the adopted row (the k20..k26 pattern); co-owners
  12322, 12336 and 15587 are ALL OFF-LADDER (absent from
  closure-classes.csv).  Method: graph s4_cost membership of the
  adopted s5 index, calibrated in the same-session k25/k26
  premeasure scratches by reproducing the published k20/k21/k22/
  k23/k24/k25/k26 unions and all their published dual frames (28
  cost + 28 direct pairs) exactly; all seven calibration entries
  PASS this session.
- dual frame (is_direct = mask-contained, cbits+1 stones, the
  published k20 measurer e4a38925 definition): cost frames 12264
  15 -> 14, 12322 108 -> 107, 12336 101 -> 100, 15587 99 -> 98;
  direct frames 12264 15 -> 14, **12322 56 -> 56 NO DROP (the FIRST
  observed direct-frame non-drop of the whole chain, disclosed)**,
  12336 65 -> 64, 15587 70 -> 69.
- update8 resolved 320 -> 321 (remaining_now 31,321 unchanged,
  groups_free_now 131 unchanged, win_hit_groups 40 unchanged with
  the identical group list).
- **joint greedy 43,217 -> 43,216 (-1)** (unique_groups 2,115
  unchanged) - the FIRST DECREASE of the chain (k25 +54 first
  increase, k26 zero-change, k27 first decrease; disclosed as a
  measurement, no interpretation).
- root 5 single reroute 2,847 -> 2,846 (the ONLY per-root greedy
  churn; free_thirds_now churn ZERO on all 20 roots).
- group_best_options_nonfree 2,076 unchanged.
- worklist 64,218 -> 64,217 (-1, the adopted row 415115 is listed
  ONCE in the baseline probe-worklist, probe_order 1 serving 12264,
  single-serving like k26, unlike k22/k25): new head **k28 = s5
  415116, key 1152921504606848033:8, legal 91, serving class 12264
  unknown_now 14**; second s5 415117 key
  1152921504606848033:33554432 legal 91; third s5 415118 key
  1152921504606848033:67108864 legal 79.
- inputs 6,934 -> 6,935; cache_rows_in_universe 1,090 -> 1,091;
  known_universe_indices 1,113 -> 1,114.

## VOID clause

This scratch assumes the k21..k26 adoption merged heads will be
byte-identical to the SCEN candidates 30db3ff3... / f8691176... /
18c12d75... / f2db44e2... / 887ba409... / b5ed6863... respectively,
and the worklist head at the k27 selection equal to s5 415115.  If
any adoption Part produces a different merged head, or if the
worklist head at the actual k27 selection differs, this scratch is
VOID as a pre-registration and the formal k27 premeasure must
re-derive everything fresh (the SCEN candidate, clone and outputs
remain reusable as experiment facts).

## Semantics (no verdict consumed)

A LOSS row is an experiment fact about ONE s5 position.  It is NOT a
verdict for the serving class 12264, NOT a win-hit, NOT a coverage
event, and NOT an adoption.  Nothing was adopted in this scratch.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every closure
class (12264 and all co-owners): UNKNOWN.  Nodes and wall_s are
bookkeeping, never verdicts.

## Reproducibility notes for the next session

- The premeasure clone needs ONLY the published k22 refresh
  f306885e..., the k27 SCEN candidate (regenerable from the k26 SCEN
  b5ed6863 + the k27 LOSS row), the dependency graph, update8 json,
  board source, policy and quarantine files (all sha-pinned inside
  the clone).
- Working tree /home/user/lane66/ may be lost to env reset; every
  artifact above is reconstructible from published bytes using this
  log and the same-session k28 reescalation scratch.
- Re-fetch latest main before any further step (hourly parallel
  runs; the k22 adoption Part stays gated on the owner's k21
  adoption Part).
