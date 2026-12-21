# n11 k35 415123 15M adoption-premeasure PRE-DECLARATION SCRATCH eleventh host (2026-11-30)

Eleventh-host pre-declaration scratch for the k35 415123 15M
adoption premeasure (the LOSS worklist head pinned by the
same-push k35 reescalation scratch), prepared while the k21
adoption Part is still unpublished by its owner and the formal
k33 WIN-row treatment (WIN-stop rule) is still pending with the
chain owner (single-owner sequencing holds; NOTHING here adopts a
row, consumes a verdict, or claims a board outcome).

## Situation at HEAD

Same eleventh-host session as the same-push k34 adoption
premeasure and k35 reescalation scratches (HEAD 5078dab8... at
the session's pre-push re-fetch; this is the SECOND push of the
session).  This scratch pre-measures the successor worklist head
k35 selected by the k34 premeasure (published in the same session
as the same-push k34 premeasure scratch).

## Environment reconstruction (all from published bytes, sha-verified)

Identical eleventh-host environment as the same-push k34
adoption-premeasure scratch (pinned inputs sha-verified; gate
sources trio 154f3b7a sha-verified; zig 0.13.0 d45312e6...
verified; eleventh-host binary da668c2c...; the k18 CALIBRATION
raw byte-exact 04975a19... including wall_s 5; the EIGHTEEN-step
hand-merge chain byte-exact through the k35 SCEN candidate - see
the same-push k34 premeasure scratch for the seventeen steps
through 6fab65dc...).

## k35 SCEN candidate (machine-typed)

The k35 SCEN candidate = the k34 SCEN candidate 6fab65dc...
(6,942 rows WIN 235 / LOSS 6,707) sort-inserted with the single
k35 LOSS row `s5verdict,1152921504606848033,34359738368,5,2,5341959`
(the GATE-PASS 88,15000000,2,5341959 row pinned by the same-push
k35 reescalation scratch): (lo,hi)-ordered insert at row-pos
0-based 120, giving 6,943 rows WIN 235 / LOSS 6,708, sha256
d326c729b37e05a4fc743a498cfb3ca9f25814d38cc2ac267d5bbe63cd4d1ca4.

## k35 premeasure clone (three-region byte-clone)

refresh-premeasure-k35-415123.py sha256
ab67b9261f7ba0afb7be11d3f6cd065171663d771fa7cf1c509f861a891d8a58:
a three-region byte-clone of the published k22 refresh
f306885e... (docstring, CACHE path, expected cache sha); the
computation region is machine-verified byte-identical by
reverting the three regions against the published original.  The
clone docstring is NEWLY WRITTEN for this host (disclosed).  Run
3x from cold (~59 s each): all outputs BYTE-IDENTICAL across the
three runs - refresh-summary 4af3a991eecc89985851b30f3266007a15a0f94a729ffc28dce12e1696da7ca6,
closure-classes 78f3d5878ee74b2dff12bbf7259b2095a8ab6f37b0bd17a7c2377032be37ee9f,
per-root-coverage 61be62a2ac62707f3de042c33893fcdf412a074a2938fc5f561b5ad8ee5c500f,
probe-worklist 3d8dc93d24edeccc138b5132c727e3fbef9d05729ce7ad8ea89f9642f6b22bd3
3,712,116 B.

## k34 baseline (same host)

The BASE side of the delta is the same-session k34 premeasure
output (3-run byte-identical, the same-push k34 premeasure
scratch), i.e. a same-host byte-verified baseline.

## MEASURED pre-registered deltas (k34 premeasure baseline -> k35 SCEN)

- **census: ZERO flips** (unknown 34,331 / excluded_now 189 /
  free_now 39 / excluded 390 IDENTICAL on both sides; LOSS row).
  Cross-checked by the same independent offline census
  reimplementation as the k34 scratch (method-copy of the k20
  measurer e4a4a389, six calibration entries k20/k27/k28/k29/k33
  + the k34 union, ALL PASS).
- **MEASURED owner union of s5 415123 = [12264, 12306, 12349,
  34935]** (graph s4_cost membership; all three co-owners are
  OFF-LADDER, absent from the 796-row closure ladder; all four
  owner classes keep their status on both sides).
- dual frame: cost frames 12264 7 -> 6, 12306 106 -> 105,
  12349 112 -> 111, 34935 109 -> 108; direct frames 12264 7 ->
  6, **12306 70 -> 70 NO DROP (the k35 row is a NON-IMMEDIATE
  descendant of 12306; follows the k34 double non-drop 12323/
  12335 and the single non-drops k27/k28/k29/k33; disclosed)**,
  12349 100 -> 99, 34935 98 -> 97.
- update8 resolved 328 -> 329 (remaining_now 31,321 unchanged,
  groups_free_now 131 unchanged, win_hit_groups unchanged).
- joint greedy 38,637 -> 38,636 (-1); unique_groups 2,115
  unchanged.  root 0 greedy_union 3,074 -> 3,073 AND the
  customary root-5 single reroute 2,839 -> 2,838;
  free_thirds_now and uncovered_thirds_now churn ZERO on all
  roots.
- group_best_options_nonfree 2,076 unchanged.
- ladder: 796 rows STAY, membership churn ZERO, rank churn ZERO,
  NO tie-crossing; SINGLE-cell churn: the serving class 12264
  rank 1 unknown_now 7 -> 6 via its OWN row.
- worklist 64,210 -> 64,209 (-1, single-serving): new head
  **k36 = s5 415124, key 1152921504606848033:68719476736, legal
  79, serving class 12264, class_unknown_now 6**; second s5
  415125 key 1152921504606848033:137438953472 legal 90; third s5
  415126 key 1152921504606848033:274877906944 legal 89.
- inputs 6,942 -> 6,943; cache_rows_in_universe 1,098 -> 1,099;
  known_universe_indices 1,121 -> 1,122.  board_verified_free 39
  unchanged.

## VOID clause

This scratch assumes the k21..k33 adoption merged heads will be
byte-identical to the published SCEN pins, the k34 LOSS row
adopted into a merged head byte-identical to the k34 SCEN
candidate 6fab65dc..., and the worklist head at the k35 selection
equal to s5 415123.  If any adoption Part produces a different
merged head, or if the chain owner's formal k33 WIN treatment
does not adopt the k33 row, this scratch is VOID as a
pre-registration and the formal k35 premeasure must re-derive
everything fresh (the SCEN candidate, clone and outputs remain
reusable as experiment facts).

## Semantics (no verdict consumed)

A LOSS row is an experiment fact about ONE s5 position.  It is
NOT a verdict for any root, NOT a win-hit, NOT a coverage event,
and NOT an adoption.  Nothing was adopted in this scratch.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (12264, 12306, 12349, 34935 and all co-owners):
UNKNOWN.  Nodes and wall_s are bookkeeping, never verdicts.

## Reproducibility notes for the next session

- The same-push k36 reescalation scratch pre-measures the new
  worklist head k36 selected here (s5 415124) at the 15M budget.
- The premeasure clone needs ONLY the published k22 refresh
  f306885e..., the SCEN candidates (regenerable from the k16 head
  + the published rows), and the sha-pinned planning inputs.
- Working tree /home/user/lane71/ may be lost to env reset; every
  artifact above is reconstructible from published bytes using
  this log and the same-push k34 premeasure scratch.
- Re-fetch latest main before any further step (hourly parallel
  runs; the k22 adoption Part stays gated on the owner's k21
  adoption Part; the k33 formal WIN treatment stays with the
  chain owner).
