# Completion log: n11 k11 415099 15M canonical LOSS-row adoption reaudit (2026-11-29)

COMPLETED per the k10 reaudit precedent (kit fef94632).  Declaration
first published `955d4a76` (HEAD pin 9c43ae03), amended `ad380f6e`
(refresh-summary sha tail corrected; all other pins re-verified
byte-exact), kit `2c261504`.

## Result

- Head of record after this Part is UNCHANGED at `dd36b1df...`
  (6,919 rows WIN 234 / LOSS 6,685); the reaudit is pure
  bookkeeping on the adopted k11 415099 15M LOSS row
  (`s5verdict,1152921504606856225,0,5,2,3288564`, s5 index
  415099, serving class 12264, MEASURED owner union [12264,
  12269, 12270, 34326]).
- ERRATUM (pre-registered in the declaration): the k11 adoption
  kit README (c5d75b85) and the adoption completion log (9c43ae03)
  state the graph-level owner union of s5 415099 as [12264,
  12273, 12274, 24674], wording inherited from the k10 Part;
  MEASURED at the frozen graph (54f9c364) the union is [12264,
  12269, 12270, 34326] and the classes 12273, 12274, 24674 do
  NOT own the k11 row.  No cache row, verdict, merge byte or
  census quantity is affected; the wording error is confined to
  the adoption kit README/completion log.  The declaration was
  itself amended once post-publication: the first version
  (955d4a76) mis-stated the tail of the SCEN refresh-summary sha
  (printed `3bf2f189a2c2e798...`); the correct full sha is
  `3bf2f18978934972e7d3a991ce330e2e7425ed5c8e69be2427031e25f0807b7d`
  (ad380f6e), verified byte-exact against all three scratch runs
  and all three fresh post-declaration refresh runs.
- All pre-registered shas and measured deltas matched the fresh
  post-declaration execution with ZERO deviation (every
  prediction inherited from the premeasure 682ab904 and the
  adoption declaration f35ac8dd was confirmed, except the
  corrected refresh-summary sha tail above, whose correction was
  published BEFORE the kit and the fresh executions):
  - ZERO class-status flips (census unknown 34,334 /
    excluded_now 186 / free_now 39 / excluded 390 IDENTICAL both
    sides; a LOSS row excludes nothing; serving class 12264
    pre-excluded at BASE and stays excluded_now).
  - Closure ladder 796 -> 796 STAY, zero entries, zero exits,
    exactly ZERO rank churn (the third consecutive no-movement
    Part of the chain); serving class 12264 stays rank 1,
    unknown_now 31 -> 30 via its OWN row; the off-ladder
    co-owners 12269, 12270, 34326 drop 108 -> 107, 111 -> 110,
    110 -> 109 via the SAME row.
  - update8 resolved 304 -> 305 (415099 at index 120, between
    415098 and 423887), remaining_now 31,321 unchanged, win-hit
    groups 40 unchanged, groups_free_now 131 unchanged.
  - Worklist 64,236 -> 64,235 (-1: the single s5 415099 probe
    row; new head s5 415100 key 1152921504606852129:0 legal 78,
    class_unknown_now 30; second row s5 415101 legal 87).
  - Joint greedy 43,173 -> 43,172; exactly one per-root re-route
    (root 5: 2,863 -> 2,862); group_best_options_nonfree 2,076
    unchanged; inputs cache_rows 6,918 -> 6,919 (WIN 234
    unchanged, LOSS 6,684 -> 6,685),
    cache_rows_in_universe 1,074 -> 1,075,
    known_universe_indices 1,097 -> 1,098.
- Refresh (3-region byte-clone of the published k10 reaudit
  refresh 2dd55a03) run x3 fresh post-declaration: outputs
  byte-identical across runs and to the premeasure scratch shas
  (closure a8f0b238, per-root cc61435f, summary 3bf2f189,
  worklist 7d4a2333, unpublished per size policy).
- Measurer run x3 fresh post-declaration: census json
  byte-identical x3, sha `1717315d`; all fail-closed pins and
  pre-registered assertions PASS; the G6 hand-merge amendment
  re-verified the three published hand-merge audits; the
  internal tamper battery confirms the LOSS->WIN counterfactual
  win-hits ALL FOUR measured owner classes (census unknown
  34,331 / excluded_now 189).
- External tamper battery 4/4 fail-closed + clean control PASS
  (output/tamper-battery-stdout.log, sha 16b2282a).
- Kit fetch-back 11/11 byte-identical from main.

## Next

1. Next probe k12 = s5 415100 (key 1152921504606852129:0, legal
   78), the new worklist head, 15M reescalation.
2. Thereafter its verdict-row adoption premeasure -> adoption ->
   reaudit chain at the then-current head, single-owner
   publish-then-execute.

## Status guard

Reaudit bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move
pair {100,108}: UNKNOWN.  Every closure class (12264, 12269,
12270, 34326 included): UNKNOWN.  Nodes and wall_s are
bookkeeping.  This lane runs without access to the user's
computer (scheduled task); publication is via the GitHub API
only.
