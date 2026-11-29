# Completion: n11 k19 415107 15M canonical LOSS-row adoption reaudit (2026-11-29)

Single-owner publish-then-execute chain completed on main: reaudit
kit published in three part-commits (5d8e9c47 reaudit refresh
script fd8e1503, a 2-region byte-clone of the published premeasure
refresh ede10c1d (commit 2efe38c6) differing only in docstring and
CACHE path, machine-verified; fdc6329d reaudit outputs summary
1fb95dc9 / closure d7ca2904 / per-root 66c87df4, all byte-identical
to the premeasure SCEN computation outputs apart from the summary
CACHE path field, size-policy worklist afa452d2 3,713,120B
unpublished with sha pin; 4dd4da88 measurer 37a69c60, battery
7a58bf96, census json a957e434, tamper log d9c19adb, DECLARATION
be570742, README 1092244e, 10-entry MANIFEST 5ce2c4a1), declared
against head pin cbb205d5 (the fast-lane K1427 AG(2,7) commit
directly after the k19 adoption kit aa2de722 + full-length fix
e0d8805e; fetch-back confirmed, no conflict).  Fetch-back 11/11
byte-exact at full length (measurer 46,406B, summary 40,147B, all
sha-verified against every published blob), and a fresh
re-execution from the published bytes alone (23 files redownloaded
from main / the 4dd4da88 commit pin: dependency graph 54f9c364,
update8 plan b658290a, board source 954d3a10, evidence policy
78655e94, quarantine 81d23160, both merged caches 0efa02ca /
eb147098, the three merge audits 64bf2afb / 307eddf6 / a4b097c1,
increment 322ca729, adoption manifest 304c81af, both reaudit kits'
published scripts and outputs; SRC/BASE paths sed-adapted)
reproduced the k18-side BASE worklist pin e15f6114 byte-identically
(the only size-policy-unpublished input, re-derived by running the
published k18 reaudit refresh 0fbaafaf, whose summary / closure /
per-root outputs also re-verified byte-identically), the k19 refresh
outputs all four byte-identically (incl. worklist afa452d2
3,713,120B), the measurer census a957e434 byte-identically, and the
battery log d9c19adb byte-identically.

## Confirmed deltas (BASE k18 reaudit -> SCEN k19, ALL ten
pre-registered items of the declaration confirmed, ZERO deviation)

- ZERO class-status flips; census unknown 34,334 / excluded_now
  186 / free_now 39 / excluded 390 IDENTICAL on both sides.
- Closure ladder 796 -> 796 STAY with ZERO membership churn and
  ZERO rank churn except the single serving-row cell: class 12264
  ladder rank 1 unknown_now 23 -> 22 via its OWN row.
- DISCLOSED dual-frame owner arithmetic: the adopted row 415107
  belongs to 12303's s4 mask but is a NON-immediate descendant, so
  its direct-superset frame is 55 -> 55 UNCHANGED while the
  premeasure pre-registered co-owner drops 108 -> 107, 111 -> 110,
  106 -> 105 live on the full s4_cost frame (the k17/k18 cost-frame
  precedent carried to k19; the premeasure's "cost frames
  52/108/111/106" label named the total s4_cost boundary sizes,
  52 being 12264's boundary size - clarified in DECLARATION, README
  and the measurer).  Direct frame measured alongside: 12264
  23 -> 22 (both frames agree), 12328 84 -> 83, 28007 81 -> 80.
  The measurer pins BOTH frames fail-closed
  (EXPECTED_SERVING_DIRECT table).
- update8: resolved 312 -> 313 ({415107} inserted), verdicts
  234/6,692 -> 234/6,693 (LOSS only); remaining_now 31,321;
  win_hit_groups 40; groups_free_now 131.
- Joint greedy 43,163 -> 43,163 UNCHANGED: the FOURTH zero-change
  joint greedy of the chain (k16, k17, k18, k19).
- Worklist 64,228 -> 64,227; new head s5 415108 key
  1152921513196782625:0 legal 87 serving class 12264 ladder rank 1
  class_unknown_now 22 (ELEVENTH consecutive worklist-head LOSS
  adoption without a WIN appearing at the head).
- Root 5 re-route 2,855 -> 2,854; inputs 6,926 -> 6,927 rows
  (LOSS 6,692 -> 6,693); graph_counts unchanged;
  group_best_options_nonfree 2,076.
- Owner union [12264, 12303, 12328, 28007] re-measured at the
  frozen graph 54f9c364 (only 12264 shared with the k18 row's
  union [12264, 12324, 12333, 24629]; the k18 co-owners are
  untouched by the k19 row; no erratum needed).
- No WIN/LOSS conflict; SCEN == BASE + exactly the k19 increment;
  the three published hand-merge audits 64bf2afb / 307eddf6 /
  a4b097c1 re-verified under the G6 AMENDMENT.

## Verification runs

- Reaudit refresh x3 byte-identical pre-publication plus x1 fresh
  from published bytes; computed outputs byte-equal to the
  premeasure SCEN, summary differing only in the CACHE path
  field.
- Measurer 37a69c60 x3 (plus x1 fresh from published bytes, census
  json absent first): census json a957e434 byte-identical every
  run, all fail-closed pins verified on both serving-row and
  direct-frame tables.
- External battery 7a58bf96 (fresh from published bytes,
  SRC/BASE sed-adapted): 4/4 fail-closed (MT1 SCEN verdict flip,
  MT2 BASE closure tamper, MT3 adoption-manifest node count
  tamper, MT4 SCEN worklist row deletion) + clean control PASS,
  log d9c19adb byte-identical to the published pin.

## Status guard

Reaudit bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move
pair {100,108}: UNKNOWN.  Every closure class (12264 and all
co-owners 12303, 12328, 28007 included): UNKNOWN.  Nodes and
wall_s are bookkeeping.  This lane runs without access to the
user's computer (scheduled task); publication is via the GitHub
API only.  Next chain step: the k20 candidate is the new worklist
head s5 415108 (key 1152921513196782625:0, legal 87, serving
class 12264 ladder rank 1 unknown_now 22); the k20 15M
reescalation -> premeasure -> adoption -> reaudit cycle repeats
the k19 template (k19 reescalation kit c7329b1a is the mold, gate
sources commit 154f3b7a pinned: root 9193f5b6 / micro 5976935d /
quarantine 2e36d694, zig 0.13.0 rebuild, host binary b8690de0).
