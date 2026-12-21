# Completion: n11 k17 415105 15M canonical LOSS-row adoption reaudit (2026-11-29)

Single-owner publish-then-execute chain completed on main: reaudit
kit published in three part-commits (1ad90396 reaudit refresh
script 57229000, a 2-region byte-clone of the published premeasure
refresh a13eee20 differing only in docstring and CACHE path,
machine-verified; 0b32eee8 reaudit outputs summary bb7597da /
closure 784af18a / per-root 58e86cc4, all byte-identical to the
premeasure SCEN computation outputs apart from the summary CACHE
path field, size-policy worklist d1a5c7b3 3,713,234B unpublished
with sha pin; 426cb884 measurer 3511b505, battery c8b2927c, census
json d219cd09, tamper log 693fe5b0, DECLARATION c44b1f97, README
a4a834a1, 10-entry MANIFEST), declared against head pin d8397d1e
(the parallel-lane independent verification of the k17 adoption
kit; fetch-back confirmed, no conflict).  Fetch-back 10/10
byte-exact, and a fresh re-execution from the published bytes alone
(redownloaded, SRC/BASE paths sed-adapted) reproduced the refresh
outputs byte-identically, the measurer census d219cd09 twice
byte-identically, and the battery log byte-identically
(sha256 verified against every published blob).

## Confirmed deltas (BASE k16 reaudit -> SCEN k17, ALL ten
pre-registered items of the declaration confirmed, ZERO deviation)

- ZERO class-status flips; census unknown 34,334 / excluded_now
  186 / free_now 39 / excluded 390 IDENTICAL on both sides.
- Closure ladder 796 -> 796 STAY with ZERO membership churn and
  ZERO rank churn except the single serving-row cell: class 12264
  ladder rank 1 unknown_now 25 -> 24 via its OWN row.
- DISCLOSED dual-frame owner arithmetic: the adopted row 415105
  belongs to class 12304's s4 mask but is a NON-immediate
  descendant, so 12304's direct-superset frame is 58 -> 58
  UNCHANGED while the premeasure pre-registered co-owner drops
  106 -> 105, 112 -> 111, 109 -> 108 live on the full s4_cost
  frame (k16's premeasure measured the direct frame; k17 is the
  first cost-frame pre-registration, disclosed in DECLARATION,
  README and the measurer).  Direct frame measured alongside:
  12264 25 -> 24 (both frames agree), 12337 90 -> 89, 33514
  88 -> 87.  The measurer pins BOTH frames fail-closed
  (EXPECTED_SERVING_DIRECT table).
- update8: resolved 310 -> 311 ({415105} inserted at position
  126), verdicts 234/6,690 -> 234/6,691 (LOSS only).
- Joint greedy 43,163 -> 43,163 UNCHANGED: the SECOND
  zero-change joint greedy of the chain.
- Worklist 64,230 -> 64,229; new head s5 415106 key
  1152921504606848033:268435456 legal 88 (NINTH consecutive
  worklist-head LOSS adoption without a WIN appearing at the
  head).
- Root 5 re-route 2,857 -> 2,856; inputs 6,924 -> 6,925 rows
  (LOSS 6,690 -> 6,691); cache_rows_in_universe 1,080 -> 1,081;
  known_universe 1,103 -> 1,104.
- No WIN/LOSS conflict; SCEN == BASE + exactly the k17 increment.

## Verification runs

- Reaudit refresh x3 byte-identical; computed outputs byte-equal
  to the premeasure SCEN, summary differing only in the CACHE
  path field.
- Measurer 3511b505 x3 (plus x2 fresh from published bytes):
  census json d219cd09 byte-identical every run, all fail-closed
  pins verified on both serving-row and direct-frame tables.
- External battery c8b2927c: 4/4 fail-closed (MT SCEN verdict
  flip, BASE closure tamper, adoption-manifest node count tamper,
  SCEN worklist row deletion) + clean control PASS, log
  693fe5b0 byte-identical across the fresh runs.

## Status guard

Reaudit bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move
pair {100,108}: UNKNOWN.  Every closure class (12264 and all
co-owners included): UNKNOWN.  Nodes and wall_s are bookkeeping.
This lane runs without access to the user's computer (scheduled
task); publication is via the GitHub API only.  Next chain step:
the k18 candidate is the new worklist head s5 415106 (key
1152921504606848033:268435456, legal 88, serving class 12264
ladder rank 1 unknown_now 24); the k18 15M reescalation ->
premeasure -> adoption -> reaudit cycle repeats the k17 template
(k17 reescalation kit a86f6c64 is the mold, gate sources commit
154f3b7a pinned).
