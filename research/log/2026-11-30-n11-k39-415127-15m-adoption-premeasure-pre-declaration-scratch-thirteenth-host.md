# n11 k39 415127 15M adoption-premeasure PRE-DECLARATION SCRATCH thirteenth host (2026-11-30)

Thirteenth-host pre-declaration scratch for the k39 415127 15M
adoption premeasure (the LOSS worklist head pinned by the published
k39 415127 15M reescalation scratch), run in the same lane session
and same host environment as the k38 premeasure + k39 reescalation
scratches (HEAD 1d4dc47d...), while the k21 adoption Part is still
unpublished by its owner and the formal k33 WIN-row treatment
(WIN-stop rule) is still pending with the chain owner (single-owner
sequencing holds; NOTHING here adopts a row, consumes a verdict, or
claims a board outcome).

## Situation at HEAD

Latest main re-fetched before this scratch via the GitHub API (HEAD
1d4dc47d... = the k38 premeasure + k39 reescalation scratches of
this host).  This scratch pre-measures the successor worklist head
k39 selected by the k38 premeasure.

## k39 SCEN candidate (machine-typed)

The k39 SCEN candidate = the k38 SCEN candidate ee8f01a7...
(6,946 rows WIN 235 / LOSS 6,711) sort-inserted with the single k39
LOSS row `s5verdict,1152921504606848033,549755813888,5,2,3312626`
(the GATE-PASS 91,15000000,2,3312626 row pinned by the published k39
reescalation scratch): (lo,hi)-ordered insert at row-pos 0-based 124,
giving 6,947 rows WIN 235 / LOSS 6,712, sha256
47b17ff0de886dd4356af7df2408106cd37a4bcb4fb1e4ef289634efcb29a3ba.

## k39 premeasure clone (three-region byte-clone)

refresh-premeasure-k39-415127.py sha256
cef12305abb900f27053ef6fa70a98b9e205447d63447f37de7a4f40faf61e69:
a three-region byte-clone of the published k22 refresh f306885e...
(docstring, CACHE path, expected cache sha); the computation region is
machine-verified byte-identical by reverting the three regions against
the published original.  The clone docstring is NEWLY WRITTEN for this
host (disclosed).  Run 3x from cold (~59 s each): all outputs
BYTE-IDENTICAL across the three runs - refresh-summary
dc9e67e6b881e0a90e16aef3303497c04871d807b4837b302b994e68c5fe6860,
closure-classes
90887658b3be1509b8b756abc48c7421c6b14fa85876f2e9a804dc5d240137d1,
per-root-coverage
35ee110c15c230e205a23578900a5fbf4465e8f27d89883436205c24e46b5ea2,
probe-worklist
d5747294691718be29eeece917a313d7d2983369744f9879e6de6843c66bbaf4
(stdout JSON 48488a78c7a0864a7b14a17a91fe3a6463fdc3b5c99d353ae0e3538860d199d9).

## k38 baseline (same host)

The BASE side of the delta is this host's own k38 premeasure output
(three runs byte-identical; same-push log pins), i.e. a same-host
byte-verified baseline.

## MEASURED pre-registered deltas (k38 premeasure baseline -> k39 SCEN)

- **census: ZERO flips** (unknown 34,331 / excluded_now 189 /
  free_now 39 / excluded 390 IDENTICAL on both sides; the k39 row is
  a LOSS row, so the Part EW/EM win-hit mechanism cannot fire).
  Cross-checked by the same independent offline measurer (SEVEN
  calibration entries ALL PASS; flip list EMPTY).
- **MEASURED owner union of s5 415127 = [12264, 12325, 12331,
  27445]** (graph s4_cost membership; all three co-owners are
  OFF-LADDER, absent from the 796-row closure ladder).
- dual frame: cost frames 12264 3 -> 2, 12325 111 -> 110, 12331
  111 -> 110, 27445 111 -> 110; direct frames 12264 3 -> 2,
  **12325 77 -> 77 NO DROP AND 12331 81 -> 81 NO DROP - the FOURTH
  observation of TWO simultaneous direct-frame non-drops in one
  adoption step (k34, k37, k38 and now k39; the k39 row is a
  NON-IMMEDIATE descendant of both 12325 and 12331; disclosed)**,
  27445 97 -> 96.
- ladder: 796 rows STAY, membership churn ZERO, rank churn ZERO, NO
  tie-crossing; SINGLE-cell churn: the serving class 12264 rank 1
  unknown_now 3 -> 2 via its OWN row (the serving class is now TWO
  cost-unknown keys away from ladder EXIT).
- worklist 64,205 -> 64,204 (-1, single-serving: the adopted key
  415127 was listed ONCE in the baseline probe-worklist, probe_order 1
  serving 12264): new head **k40 = s5 415128, key
  1152921504606848033:70368744177664, legal 79, serving class 12264,
  class_unknown_now 2**; second s5 415129 key
  1152921504606848033:16777216 legal 88; third s5 28037 (the first
  non-12264 serving class 5343 head-of-tail in the k-chain era,
  class_unknown_now 46; disclosed).
- update8 resolved 332 -> 333 (remaining_now 31,321 unchanged,
  groups_free_now 131 unchanged, win_hit_groups 40 unchanged).
- joint greedy 41,096 -> 41,236 (**+140 - the FIRST joint-greedy
  cascade since the k36 +2,462**; unique_groups 2,115 unchanged).
  Per-root greedy: root 0 2,920 -> 2,919 AND the customary root-5
  single reroute 2,835 -> 2,834 (both DOWN one; the +140 is a JOINT
  reordering cascade, NOT new coverage - free_thirds and
  uncovered_thirds churn ZERO on all roots, so the +140 is a
  bookkeeping re-selection, no coverage event).
- group_best_options_nonfree unchanged (byte-equal both sides).
- inputs 6,946 -> 6,947; cache_rows_in_universe 1,102 -> 1,103;
  known_universe_indices 1,125 -> 1,126.  board_verified_free 39
  unchanged.

## VOID clause

This scratch assumes the k21..k33 adoption merged heads will be
byte-identical to the published SCEN pins, the k34..k38 LOSS rows
adopted into merged heads byte-identical to the k34..k38 SCEN
candidates 6fab65dc... / d326c729... / 86c87f57... / f6535c2d... /
ee8f01a7..., and the worklist head at the k39 selection equal to s5
415127.  If any adoption Part produces a different merged head, or if
the chain owner's formal k33 WIN treatment does not adopt the k33 row
(WIN-stop), this scratch is VOID as a pre-registration and the formal
k39 premeasure must re-derive everything fresh (the SCEN candidate,
clone and outputs remain reusable as experiment facts).

## Semantics (no verdict consumed)

A LOSS row is an experiment fact about ONE s5 position.  It is NOT a
verdict for any root, NOT a win-hit, NOT a coverage event, and NOT an
adoption.  Nothing was adopted in this scratch.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every closure
class (12264, 12325, 12331, 27445 and all co-owners): UNKNOWN.  Nodes
and wall_s are bookkeeping, never verdicts.

## Reproducibility notes for the next session

- The same-push k40 reescalation scratch pre-measures the new
  worklist head k40 selected here (s5 415128) at the 15M budget.
- The premeasure clone needs ONLY the published k22 refresh
  f306885e..., the SCEN candidates (regenerable from the k16 head +
  the published rows), and the sha-pinned planning inputs.
- After an environment reset the sandbox may lose git (and block
  package installation): re-fetch the latest main through the
  GitHub connector API and publish via push_files, as this scratch
  did.
- Re-fetch latest main before any further step (hourly parallel runs;
  the k22 adoption Part stays gated on the owner's k21 adoption Part;
  the k33 formal WIN treatment stays with the chain owner).
