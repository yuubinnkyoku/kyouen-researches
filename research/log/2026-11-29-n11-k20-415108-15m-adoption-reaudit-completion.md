# Completion: n11 k20 415108 15M canonical LOSS-row adoption reaudit (2026-11-29)

Single-owner publish-then-execute chain completed on main: reaudit
kit published in three part-commits (bdcbc2b3 reaudit refresh
script e34952e2, a 2-region byte-clone of the published premeasure
refresh 22231609 (commit 9834c621) differing only in docstring and
CACHE path, machine-verified; 071bfc64 reaudit outputs summary
d7026bda / closure 2d27605c / per-root 08da0fde, all byte-identical
to the premeasure SCEN computation outputs apart from the summary
CACHE path field, size-policy worklist 75f5358e 3,713,067B
unpublished with sha pin; a134e669 measurer e4a38925, battery
f524aff7, census json cfb15cd6, tamper log ae6c9076, DECLARATION
dc6e0a9a, README b0eb0749, 10-entry MANIFEST cf1ffe31), declared
against head pin e7ecab16 (the fast-lane K1428 AG(2,7) commit
directly after the k20 adoption kit 6eab67e0 13/13 byte-exact;
fetch-back confirmed, no conflict).  Fetch-back 11/11
byte-exact at full length (measurer 46,943B, all
sha-verified against every published blob), and a fresh
re-execution from the published bytes alone (the published k19
reaudit refresh re-run against the published k19 head - the
BASE-side outputs summary 1fb95dc9 / closure d7ca2904 / per-root
66c87df4 and the size-policy-unpublished BASE worklist afa452d2
3,713,120B all re-derived byte-identically from the published
inputs: dependency graph 54f9c364, update8 plan b658290a, board
source 954d3a10, evidence policy 78655e94, quarantine 81d23160,
the k19 head of record eb147098, and the published k20 premeasure
script re-run against the published adopted head a6dfdd15)
reproduced the k20 refresh outputs all four byte-identically
(incl. worklist 75f5358e 3,713,067B), the measurer census
cfb15cd6 byte-identically, and the battery log ae6c9076
byte-identically.

## Confirmed deltas (BASE k19 reaudit -> SCEN k20, ALL ten
pre-registered items of the declaration confirmed, ZERO deviation)

- ZERO class-status flips; census unknown 34,334 / excluded_now
  186 / free_now 39 / excluded 390 IDENTICAL on both sides.
- Closure ladder 796 -> 796 STAY with ZERO membership churn and
  ZERO rank churn except the single serving-row cell: class 12264
  ladder rank 1 unknown_now 22 -> 21 via its OWN row.
- DISCLOSED dual-frame owner arithmetic: the adopted row 415108
  is an IMMEDIATE (direct-superset) descendant of ALL FOUR owner
  classes - UNLIKE k19, where 12303's direct frame was UNCHANGED
  (non-immediate descendant).  Full s4_cost frame drops 12264
  22 -> 21, 12284 105 -> 104, 12285 111 -> 110, 33304 109 -> 108;
  direct-superset frame drops 12264 22 -> 21 (both frames agree
  for the serving class), 12284 39 -> 38, 12285 73 -> 72,
  33304 69 -> 68.  The measurer pins BOTH frames fail-closed
  (EXPECTED_SERVING_DIRECT table).
- update8: resolved 313 -> 314 ({415108} inserted), verdicts
  234/6,693 -> 234/6,694 (LOSS only); remaining_now 31,321;
  win_hit_groups 40; groups_free_now 131.
- Joint greedy 43,163 -> 43,163 UNCHANGED: the FIFTH zero-change
  joint greedy of the chain (k16, k17, k18, k19, k20).
- Worklist 64,227 -> 64,226; new head s5 415109 key
  1152921538966586401:0 legal 85 serving class 12264 ladder rank 1
  class_unknown_now 21 (TWELFTH consecutive worklist-head LOSS
  adoption without a WIN appearing at the head; second row s5
  415110 key 1152921573326324769:0 legal 76, third row s5 415111
  key 1152939096792892449:0 legal 87).
- Root 5 re-route 2,854 -> 2,853 AND root 3 re-route
  5,432 -> 5,431 (exactly TWO reroutes, versus k19's single
  root-5 reroute); inputs 6,927 -> 6,928 rows (LOSS 6,693 ->
  6,694); graph_counts unchanged; group_best_options_nonfree
  2,076.
- Owner union [12264, 12284, 12285, 33304] re-measured at the
  frozen graph 54f9c364 (only 12264 shared with the k19 row's
  union [12264, 12303, 12328, 28007]; the k19 co-owners are
  untouched by the k20 row; no erratum needed).
- No WIN/LOSS conflict; SCEN == BASE + exactly the k20 increment
  3a29d80e; the three published hand-merge audits 409d358f /
  252575db / da95588c re-verified under the G6 AMENDMENT.

## Verification runs

- Reaudit refresh x3 byte-identical pre-publication (closure /
  per-root / summary / worklist all four byte-equal every run),
  computed outputs byte-equal to the premeasure SCEN, summary
  differing only in the CACHE path field.
- Measurer e4a38925 x3: census json cfb15cd6 byte-identical every
  run, all fail-closed pins verified on both serving-row and
  direct-frame tables (all premeasure predictions matched with
  ZERO deviation on the first run).
- External battery f524aff7: 4/4 fail-closed (MT1 SCEN verdict
  flip, MT2 BASE closure tamper, MT3 adoption-manifest node count
  tamper, MT4 SCEN worklist row deletion) + clean control PASS,
  log ae6c9076 byte-identical to the published pin.

## Status guard

Reaudit bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move
pair {100,108}: UNKNOWN.  Every closure class (12264 and all
co-owners 12284, 12285, 33304 included): UNKNOWN.  Nodes and
wall_s are bookkeeping.  This lane runs without access to the
user's computer (scheduled task); publication is via the GitHub
API only.  Next chain step: the k21 candidate is the new worklist
head s5 415109 (key 1152921538966586401:0, legal 85, serving
class 12264 ladder rank 1 unknown_now 21); the k21 15M
reescalation -> premeasure -> adoption -> reaudit cycle repeats
the k20 template (k20 reescalation kit ab996b8f is the mold, gate
sources commit 154f3b7a pinned, zig 0.13.0 rebuild).
