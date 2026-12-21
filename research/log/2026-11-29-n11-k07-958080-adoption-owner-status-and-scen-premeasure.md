# n11 k07 958080 adoption owner-status pre-measurement and SCEN scratch flip-census at head 30c2e418

Follow-up to
`research/log/2026-11-28-n11-k06-k07-k08-adoption-owner-status-premeasure.md`
(commit `192331f3`): the k06 reaudit ladder churn (34912 entered the
ladder at rank 46, class 721 exited) changed ladder membership, so the
k07 owner-class statuses are RE-MEASURED HERE at the current canonical
head of record `30c2e418...` (6,914 rows WIN 232 / LOSS 6,682, the k06
957713 15M head), as required before the k07 958080 canonical
adoption Part.  Read-only measurement of published bytes; the k07
adoption Part itself (declaration / kit / completion log) is NOT
started by this log.  11x11 verdict status: UNKNOWN everywhere.

## Method (same machinery, disclosed)

- Repo-style tree rebuilt from published pins, all sha-verified:
  graph `54f9c364...`, update8 `b658290a...`, Board `954d3a10...`,
  policy `78655e94...`, quarantine `81d23160...`, merger `90711961...`,
  BASE cache `30c2e418...`.
- Standing anchor: 1 fresh run of the PUBLISHED k06 957713 reaudit
  refresh `7186bd87...` (unchanged bytes) against the head cache
  reproduces the published k06 reaudit SCEN outputs byte-identically
  (closure `296cfe0e`, per-root `90ee8a28`, summary `68137197`,
  worklist `40cc11ca` / 3,713,907 B).
- Owner-status dump: the same refresh plus ONE disclosed local
  modification (an additive JSON dump of 6 requested class entries
  after the class-status census; no computation changed; main
  outputs byte-identical, verified).  Run at the head cache.
- SCEN scratch: merger `90711961` (BASE `30c2e418` + the single
  k07 WIN row `1152921508919640064:68719476736` = result 1, nodes
  4,701,704) -> SCEN merged cache (6,915 rows WIN 233 / LOSS 6,682,
  sha256 `5a4234a1a42f1d364100a6e50b38dca9908657d568fc9b7b5fdf21488
  3bb4396`), then a 3-region byte-clone of the refresh (docstring,
  CACHE path, expected cache sha) with the same owner-status dump,
  run x2 byte-identical (closure `2c3c8d00`, per-root `7bbe943a`,
  summary `5db8ab81`, worklist `88c0b187` / 3,713,843 B).

## Measured owner-class statuses at head `30c2e418`

Owner union of k07 (s5 958080) = [34255, 34266, 34269]
(graph-invariant, inherited from the published twenty-fourth
remainder escalation kit; 958080 appears in the unknown_now of
exactly these three classes in the dump, all others agree):

- 34255: base UNKNOWN, status **unknown** (cost 96, unknown_now 96,
  includes 958080; NOT in the 797-row closure ladder)
- 34266: base UNKNOWN, status **unknown** (cost 108, unknown_now
  108, includes 958080; NOT in the ladder)
- serving 34269: **excluded_now** (win_hit), ladder rank 1,
  unknown_now = [958080, 958143]
- 34207 (k06 owner): excluded_now (win_hit true, k06 adoption flip
  confirmed at head), unknown 102
- 34912 (k06/k08 owner): excluded_now, ladder rank 46, unknown 55
- 721: unknown (56), outside the ladder (k06 reaudit exit confirmed
  at head)

## SCEN scratch flip-census (k07 958080 IF adopted WIN)

Measured (x2 byte-identical, fail-closed):

- **Status flips: exactly TWO classes [34255, 34266] flip
  unknown -> excluded_now** - the naive 2-flip prediction of the
  published premeasure (commit `192331f3`) HOLDS at the new head,
  zero deviation; the flip list is a strict subset of the owner
  union (serving class 34269 pre-excluded on both sides).
- Census: unknown 34,336 -> 34,334 / excluded_now 184 -> 186 /
  free_now 39 (Board-verified both sides) / excluded 390.
- Serving class 34269 STAYS in the ladder: 797 -> 797 rows, rank
  1 kept, unknown_now 2 -> 1 (958143 remains), NO exit.
- **Ladder entry/exit churn: ZERO classes entered, ZERO exited,
  ZERO rank-churn cells** (unlike the k06 adoption, whose reaudit
  measured the first ladder churn: 34912 entered / 721 exited /
  22 churn cells).  34255/34266 are excluded_now but remain
  outside the ladder (not group-best for any group).
- update8: resolved 300 -> 301 (958080 joins the resolved set as
  WIN; the frozen baseline requirement is NOT consumed here - the
  owning lane's adoption maker re-verifies it live), win-hit
  group set IDENTICAL 40 -> 40.
- Scheduling quantities: joint greedy 43,176 -> 43,175 (-1);
  probing worklist 64,241 -> 64,240 (-1, scratch regen content sha
  `88c0b187` / 3,713,843 B); per-root greedy re-routes on exactly
  three roots (root 2: 6,131 -> 6,130, root 12: 2,924 -> 2,923,
  root 24: 2,766 -> 2,765; free_now/uncovered identical on all 20
  roots).
- Expected merged shape if adopted: 6,915 rows WIN 233 / LOSS
  6,682, new head sha `5a4234a1...` (merger x1 here; the adoption
  maker will rebuild it from the pinned kits with merger x3).

These SCEN values are pre-declaration scratch only; the owning
lane's fresh declaration and reaudit measurement of record may
deviate.  k08 (s5 958143) remains the last unknown_now of the
serving class: a k07+k08 double adoption would take 34269 to
unknown_now 0 and EXIT the closure ladder (25th fresh
closure-ladder-top selection would become due).

## Non-claims / status guard

NO verdict consumed. The standard 11x11 empty board, the 19
central-reply roots, the two-stone root {60,27}, the third-move
pair {100,108} and every closure class (34269, 34255, 34266,
34207, 34912, 721 included) stay UNKNOWN.  Nodes, expansions and
wall_s are bookkeeping, never verdicts.  This lane runs without
access to the user's computer (scheduled task); publication is via
the GitHub API only.
