# Completion: n11 k18 415106 15M canonical LOSS-row adoption reaudit (2026-11-29)

Single-owner publish-then-execute chain completed on main: reaudit
kit published in three part-commits (c15f7e4d reaudit refresh
script 0fbaafaf, a 2-region byte-clone of the published premeasure
refresh 91941b60 differing only in docstring and CACHE path,
machine-verified; 97f2ce6b reaudit outputs summary 88973b47 /
closure a5403db7 / per-root 882be809, all byte-identical to the
premeasure SCEN computation outputs apart from the summary CACHE
path field, size-policy worklist e15f6114 3,713,173B unpublished
with sha pin; 8d07692c measurer 554461d0, battery 7aa1c6c9, census
json 578ffa30, tamper log 38373996, DECLARATION 2d2506c2, README
a606f80d, 10-entry MANIFEST), declared against head pin 54fdd6d4
(the fast-lane commit directly after the k18 adoption completion
log 7c059dd2; fetch-back confirmed, no conflict).  Fetch-back
11/11 byte-exact, and a fresh re-execution from the published
bytes alone (25 files redownloaded from main: dependency graph
54f9c364, update8 plan b658290a, board source, evidence policy,
quarantine, both merged caches 5d4106a5/0efa02ca, the three merge
audits, increment 4a09696a, adoption manifest 1b43423b, both
reaudit kits' published scripts and outputs; SRC/BASE paths
sed-adapted) reproduced the k17-side BASE worklist pin d1a5c7b3
byte-identically (the only size-policy-unpublished input,
re-derived by running the published k17 reaudit refresh), the k18
refresh outputs all four byte-identically, the measurer census
578ffa30 byte-identically, and the battery log 38373996
byte-identically (sha256 verified against every published blob).

## Confirmed deltas (BASE k17 reaudit -> SCEN k18, ALL ten
pre-registered items of the declaration confirmed, ZERO deviation)

- ZERO class-status flips; census unknown 34,334 / excluded_now
  186 / free_now 39 / excluded 390 IDENTICAL on both sides.
- Closure ladder 796 -> 796 STAY with ZERO membership churn and
  ZERO rank churn except the single serving-row cell: class 12264
  ladder rank 1 unknown_now 24 -> 23 via its OWN row.
- DISCLOSED dual-frame owner arithmetic: the adopted row 415106
  belongs to 12324's and 12333's s4 masks but is a NON-immediate
  descendant, so their direct-superset frames are 66 -> 66 and
  78 -> 78 UNCHANGED while the premeasure pre-registered co-owner
  drops 106 -> 105, 112 -> 111, 106 -> 105 live on the full
  s4_cost frame (the k17 cost-frame precedent carried to k18;
  disclosed in DECLARATION, README and the measurer).  Direct
  frame measured alongside: 12264 24 -> 23 (both frames agree),
  24629 87 -> 86.  The measurer pins BOTH frames fail-closed
  (EXPECTED_SERVING_DIRECT table).
- update8: resolved 311 -> 312 ({415106} inserted), verdicts
  234/6,691 -> 234/6,692 (LOSS only).
- Joint greedy 43,163 -> 43,163 UNCHANGED: the THIRD zero-change
  joint greedy of the chain (k16, k17, k18).
- Worklist 64,229 -> 64,228; new head s5 415107 key
  1152921504606848033:4 legal 87 (TENTH consecutive worklist-head
  LOSS adoption without a WIN appearing at the head).
- Root 5 re-route 2,856 -> 2,855; inputs 6,925 -> 6,926 rows
  (LOSS 6,691 -> 6,692); graph_counts unchanged.
- No WIN/LOSS conflict; SCEN == BASE + exactly the k18 increment.

## Verification runs

- Reaudit refresh x3 byte-identical pre-publication plus x1 fresh
  from published bytes; computed outputs byte-equal to the
  premeasure SCEN, summary differing only in the CACHE path
  field.
- Measurer 554461d0 x3 (plus x1 fresh from published bytes, census
  json deleted first): census json 578ffa30 byte-identical every
  run, all fail-closed pins verified on both serving-row and
  direct-frame tables.
- External battery 7aa1c6c9 (fresh from published bytes,
  SRC/BASE sed-adapted): 4/4 fail-closed (MT1 SCEN verdict flip,
  MT2 BASE closure tamper, MT3 adoption-manifest node count
  tamper, MT4 SCEN worklist row deletion) + clean control PASS,
  log 38373996 byte-identical to the published pin.

## Status guard

Reaudit bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move
pair {100,108}: UNKNOWN.  Every closure class (12264 and all
co-owners 12324, 12333, 24629 included): UNKNOWN.  Nodes and
wall_s are bookkeeping.  This lane runs without access to the
user's computer (scheduled task); publication is via the GitHub
API only.  Next chain step: the k19 candidate is the new worklist
head s5 415107 (key 1152921504606848033:4, legal 87, serving
class 12264 ladder rank 1 unknown_now 23); the k19 15M
reescalation -> premeasure -> adoption -> reaudit cycle repeats
the k18 template (k18 reescalation kit 238e3664 is the mold, gate
sources commit 40483b16 pinned).
