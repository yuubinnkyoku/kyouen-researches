# n11 k177..k187 class-30118 frontier scratches (first WIN scratch k185) + k187-end refresh (class 30118 leaves the closure ladder) - FORTIETH HOST LOG (2026-12-01)

Fortieth host. Environment rebuilt from pins before any measurement:
trio 154f3b7a (root 9193f5b6 / micro 5976935d / quarantine 2e36d694),
zig 0.13.0 tarball d45312e6, gate_runner.sh 9e483210 (k08 kit),
third_impl.js 08ea958f (k06 thirdimpl kit), k20 merged cache a6dfdd15,
all pin-verified. k18 calibration byte-exact (input 40a6aa78, GATE-PASS
88,15000000,2,2794769, raw 04975a19). The k20 head plus the published
k21..k176 rows were rebuilt and **all 20 checkpoint pins reproduced
byte-exact in one pass** (k22 tail f8691176 through k176-end
18878724, 7,084 rows), so this session's chain work extends the exact
published chain head k176-end 18878724.

Non-commit pre-adoption scratch measurements of the worklist rows
pinned by the published k176-end / k173-end refreshes (k177..k179),
then the k179-end refresh's successors (k180..k182), then the
k182-end refresh's five class-30118 heads (k183..k187), then the
hypothetical refreshes at the k179-end, k182-end and k187-end chain
points. NOTHING here adopts a row, consumes a verdict, or claims a
board outcome. All 11x11 outcomes stay UNKNOWN.

## New measurements k177..k187 (all pre-adoption scratch)

All rows: 4/4 fresh-cold gate passes node-exact, plus one third-
implementation pair (third_impl.js 08ea958f), both implementations
agreeing on every row, legal counts cross-checked clean.

- k177 = s5 895876 `1152922604118482945:65536` legal 99 -
  **LOSS(2), gate nodes 3,341,354 = 22.3%**, raws 34bdd209 x4
  byte-identical (input csv 83322601...). third pair: LOSS(2), nodes
  3,854,043, expansions 2,126,117, ttOverwrites 237,409, clean.
- k178 = s5 895992 `1152922606265958401:65536` legal 100 -
  **LOSS(2), gate nodes 4,685,490 = 31.2%**, raws 355d4d3c x3 plus
  47d02889 (wall_s bookkeeping variety, k176 precedent; input csv
  d9d9cf9c...). third pair: LOSS(2), nodes 5,474,983, expansions
  2,878,352, ttOverwrites 1,335,599, clean.
- k179 = s5 896044 `1152922604655345665:65536` legal 94 -
  **LOSS(2), gate nodes 3,108,994 = 20.7%**, raws 8bd157b0 x4
  byte-identical (input csv 759c0785...). third pair: LOSS(2), nodes
  3,553,234, expansions 2,026,052, ttOverwrites 144,833, clean.
- k180 = s5 896091 `1152922604152029185:65536` legal 90 -
  **15M cutoff, then LOSS(2) at 30M: gate nodes 24,761,799 = 82.5%
  of the 30M budget.** First cutoff row on this lane: result 0
  (budget 15000000) reproduced 4/4 fresh-cold node-exact (raws
  7065f096 / aad78bb3, wall 31-32 s per pass); re-escalation to the
  30M budget resolved it LOSS(2), 4/4 node-exact (raws d731960e x2 /
  4a09f8be / fc983587), third pair LOSS(2), nodes 28,982,245,
  expansions 15,612,694, ttOverwrites 24,787,941, clean, wall ~89 s
  per run (k58 30M precedent). Recorded as an experiment fact, not
  an adoption.
- k181 = s5 896208 `1152927002164985857:65536` legal 95 -
  **LOSS(2), gate nodes 1,800,645 = 12.0%**, raws 45a4e565 x4
  byte-identical (input csv cee02255...). third pair: LOSS(2), nodes
  2,055,667, expansions 1,180,870, ttOverwrites 1,728, clean.
- k182 = s5 896248 `1152924803141730305:65536` legal 95 -
  **LOSS(2), gate nodes 3,160,451 = 21.1%**, raws 3d83827e x4
  byte-identical (input csv fdee7ab4...). third pair: LOSS(2), nodes
  3,612,459, expansions 2,046,074, ttOverwrites 155,515, clean.
- k183 = s5 896368 `1152921573326324736:1064960` legal 94 -
  **LOSS(2), gate nodes 3,213,471 = 21.4%**, raws f81ab45b x4
  byte-identical (input csv 4b76bdb3...). third pair: LOSS(2), nodes
  3,659,046, expansions 2,118,642, ttOverwrites 177,463, clean,
  wall 11.68/11.63 s.
- k184 = s5 896402 `1152921573326324736:1081344` legal 91 -
  **LOSS(2), gate nodes 4,329,818 = 28.9%**, raws c5edae82 x2 plus
  e5e797ce x2 (wall_s bookkeeping variety, k140/k145/k149/k160/k161/
  k163/k169/k176 precedent; input csv 066d6666...). third pair:
  LOSS(2), nodes 4,983,505, expansions 2,772,554, ttOverwrites
  920,495, clean, wall 17.46/15.99 s.
- k185 = s5 896599 `1152921573326324736:1114112` legal 88 -
  **WIN(1), gate nodes 5,143,183 = 34.3%**, raws e9f26291 x4
  byte-identical (input csv 3f0751dc...). third pair: **WIN(1)**,
  nodes 5,896,456, expansions 3,391,624, ttOverwrites 1,729,703,
  clean, wall 18.28/18.95 s. This is the **first WIN verdict on a
  frontier scratch since the k105/k108/k122/k125/k133/k136/k139
  block**: both independent implementations agree, so it is a
  candidate WIN certificate row, but per lane policy WIN rows stay
  with the chain owner and this log claims nothing from it.
- k186 = s5 896604 `1152921573326324736:34603008` legal 97 -
  **LOSS(2), gate nodes 3,970,290 = 26.5%**, raws d3555802 x4
  byte-identical (input csv 6dafbece...). third pair: LOSS(2), nodes
  4,599,235, expansions 2,515,108, ttOverwrites 632,522, clean,
  wall 15.24/14.53 s.
- k187 = s5 896606 `1152921573326324736:70368745226240` legal 88 -
  **LOSS(2), gate nodes 4,421,123 = 29.5%**, raws 330fbd18 x4
  byte-identical (input csv b4d22475...). third pair: LOSS(2), nodes
  5,081,642, expansions 2,899,093, ttOverwrites 1,004,069, clean,
  wall 16.47/16.45 s.

## Hypothetical chain-end pins (owner-pending, this host)

Each extends the previous by exactly one sorted row (numeric
(lo,hi) order, k20 header kept, trailing newline):

k177-end 61bdd244... (7,085 rows), k178-end e10984a0... (7,086),
k179-end 7373788c797860f67376ef91ec81fb1e2b8f0a45dc31244470c912fb8126a798
(7,087), k180-end 289de7f1... (7,088), k181-end ec9bb7ae... (7,089),
k182-end 89adac0dafb957390c37f1eeadfe3066dd561096a378564636dbedef79fa0755
(7,090), k183-end d79631b4... (7,091), k184-end 589c1957... (7,092),
k185-end 9b398143... (7,093), k186-end 3e8becf9... (7,094), k187-end
531708c1ebcb53221573900c71913d08901f3229707a881576fb14a404307b4a
(7,095 rows). k182-end reconstructs byte-exact from header + sort
alone (89adac0d verified by rebuild), and k187-end equals k182-end
plus exactly the five new rows (set-diff verified).

## Hypothetical refreshes (read-only planning, 2-run byte-identical)

All three: three-region clones of the published k22 refresh script
f306885e (docstring / CACHE path / expected cache sha only), all
five planning inputs sha-pinned and verified (graph 54f9c364 /
update8 b658290a / board 954d3a10 / policy 78655e94 / quarantine
81d23160), each run TWICE with all outputs plus stdout byte-identical
per run pair.

**k179-end refresh** (clone ca8d6ecf): closure-classes c77d924d...,
per-root-coverage 14ef6cae..., probe-worklist 4541ab02... (64,037
rows), refresh-summary 1f0c9cfa..., stdout 21e5430b... x2.
Census: unknown 34,179 unchanged (LOSS flips nothing), free_now 39,
excluded_now 341, excluded 390, ladder 793, frozen update8 31,179 /
131, joint greedy 41,010 -> 41,007 (unique groups 2,115), worklist
64,040 -> 64,037 (k177/k178/k179 consumed), class 30118 unknown_now
11 -> 8, closure_classes_first = class 30118 (unknown_now 8).

**k182-end refresh**: closure-classes 32c91014..., per-root-coverage
191fb7b6..., probe-worklist 5d9a657d... (64,034 rows),
refresh-summary 39a97fac..., stdout 1f31a343... x2. Census: unknown
34,179, free_now 39, excluded_now 341, excluded 390, joint greedy
41,004 (2,115), worklist 64,037 -> 64,034 (k180/k181/k182 consumed),
class 30118 unknown_now 8 -> 5, closure_classes_first = class 30118
(unknown_now 5). Worklist heads after it: k183..k187 (this log's
second batch).

**k187-end refresh**: closure-classes eb753216..., per-root-coverage
6b9a29b2..., probe-worklist 216485ee... (64,029 rows),
refresh-summary 9f5d283b..., stdout 9f153305... x2. Census and
structure:

- **unknown 34,178 (-1), the first unknown decrease on this lane,
  driven by the k185 WIN(1) row** (the ten LOSS rows flipped
  nothing); excluded_now 341 -> 342, excluded 390, free_now 39
  unchanged.
- **Class 30118 no longer appears anywhere in closure-classes.csv**
  (ladder still 793 entries) and **closure_classes_first is EMPTY
  again**: with the hypothetical chain including k185 WIN(1), the
  last five 30118-serving children are all measured (4 LOSS + 1
  WIN), the class cannot close through this candidate set, and it
  left the closure ladder entirely. As measured, not asserted; no
  closure is claimed and the WIN row stays with the chain owner.
- frozen update8 remaining_now 31,178 (-1) / groups_free_now 131
  unchanged; joint greedy 41,005 (unique groups 2,115);
  group_best_options_nonfree 2,056; worklist 64,034 -> 64,029
  (k183..k187 consumed); cache_rows_in_universe 1,251, cache
  verdicts WIN 291 / LOSS 6,804.
- Next worklist head is now outside class 30118: s5 91746
  `1158058423066034176:0` legal 82, then s5 107082, 124588, 130089,
  135518, 140758, 147898 (all serving class 5473, unknown_now 51).

## Claim status

NO verdict claimed or consumed. Standard 11x11 empty board:
UNKNOWN. All 19 central-reply roots: UNKNOWN. Two-stone root
{60,27}: UNKNOWN. Third-move pair {100,108}: UNKNOWN. Every
closure class (30118, 5473, 16957, 16930, 8785, 5343 and all
others): UNKNOWN. Nodes and wall_s are bookkeeping, never verdicts.
All rows k177..k187, the hypothetical chain-end caches, and the
refresh numbers above are what-if measurements of the pre-adoption
mechanism, not coverage claims; the k185 WIN(1) scratch is a
two-implementation-agreed candidate, the WIN rows (k105/k108/k122/
k125/k133/k136/k139 and now candidate k185) and the whole k42..k89
block stay with the chain owner. This session ran without access to
the user's computer (scheduled-task mode); only the GitHub
repository and the sandbox were used. Single continuous session, no
sandbox reset mid-run. Latest main re-checked before publishing
this log (newest n11 lane publication remains d7dc8d83, the
thirty-ninth-host fourth log; the intervening commits are the
K1498 pencil-family lane, no conflict).
