# n11 k151/k152 class-30118 frontier scratches + k152-end refresh - THIRTY-SEVENTH HOST, second log (2026-12-01)

Same-session continuation of the thirty-seventh-host log (abb91053):
non-commit pre-adoption scratch measurements of the two worklist
rows pinned by the k150-end refresh worklist (9eee06e0...), then
the hypothetical refresh at the k152-end chain point. NOTHING
here adopts a row, consumes a verdict, or claims a board outcome.
Environment unchanged from the first log (trio 154f3b7a pins,
gate built with zig 0.13.0 d45312e6, third_impl.js 08ea958f;
k18 calibration byte-exact 40a6aa78 / 04975a19, wall_s 5).

## New measurements k151/k152

- k151 = s5 683483 `1152922604185583617:65536` legal 97 -
  **LOSS(2), gate nodes 2,772,493 = 18.5%**, 4/4 node-exact,
  raws 23e337b7 x4 (input csv 30918797...). third pair:
  LOSS(2), nodes 3,160,625, expansions 1,796,506, ttOverwrites
  64,956, legal 97 == 97 clean, pair node-identical
  (wall 9.74/9.73 s).
- k152 = s5 711038 `1152922604386910209:65536` legal 84 -
  **LOSS(2), gate nodes 2,884,083 = 19.2%**, 4/4 node-exact,
  raws f7fee1df x4 (input csv 97819b8e...). third pair:
  LOSS(2), nodes 3,292,398, expansions 1,881,060, ttOverwrites
  78,146, legal 84 == 84 clean, pair node-identical
  (wall 10.22/10.69 s).

Both resolved well inside the 15M budget, zero cutoffs, both
implementations agree. Two LOSS rows flip no owner class (as
measured, not asserted).

Hypothetical chain-end pins (owner-pending, this host):
k151-end
5bc75d164388c32bce05b338fa30bb025ec6d1b05155fc0c7ca80b3f3619645d
(7,059 rows), k152-end
1f4226fbfc1149a129bdc10b2b557b385474bfb6fa455c44284db6217e3fcc18
(7,060 rows, chain/k152_end.cache kept). The k149/k150 chain-end
pins fe8e448b (7,057 rows) and e930d262 (7,058 rows) were
re-verified byte-exact during the same rebuild pass.

## k152-end hypothetical refresh (read-only planning)

CACHE = k152-end hypothetical chain cache 1f4226fb (k148-end
chain 5869aec9 + the four LOSS rows k149..k152). Three-region
clone of the published k22 refresh script f306885e
(rroot/a/b/c/EXP/scripts/refresh.py); all five planning inputs
sha-pinned and verified (graph 54f9c364 / update8 b658290a /
board 954d3a10 / policy 78655e94 / quarantine 81d23160). The
refresh ran TWICE, all four outputs byte-identical per run pair:
closure-classes 8bf79886..., per-root-coverage 5320bbb9...,
probe-worklist 2e78c679... (64,064 data rows), refresh-summary
a0edb0c4...

**k152-end hypothetical refresh census**: unknown 34,179
(unchanged; LOSS rows flip nothing), free_now 39, excluded_now
341, excluded 390, closure ladder 793 unchanged. Frozen update8
resolved 383 / remaining_now 31,179 / groups_free_now 131
unchanged. Joint greedy 41,036 -> 41,034 (unique groups 2,115),
group_best_options_nonfree 2,060. Worklist 64,066 -> 64,064.
closure_classes_first remains EMPTY. Class 30118 consumption:
37 -> 35 after k151/k152 (two direct children consumed, all as
measured).

Next candidates pinned by the k152-end worklist (all serving
class 30118, class_unknown_now 35): k153 = s5 753170
`1157426203745845249:65536` legal 87, k154 = s5 754462
`1152922604118474753:66560` legal 100, k155 = s5 773515
`1152922604118507521:65536` legal 100, then s5 795949
`1152922604118605825:65536` legal 92, s5 826438
`1161929803373215745:65536` legal 90.

## Claim status

NO verdict claimed or consumed. Standard 11x11 empty board:
UNKNOWN. All 19 central-reply roots: UNKNOWN. Two-stone root
{60,27}: UNKNOWN. Third-move pair {100,108}: UNKNOWN. Every
closure class (30118, 16957, 16930, 8785, 5343 and all others):
UNKNOWN. Nodes and wall_s are bookkeeping, never verdicts. All
rows k151/k152, the hypothetical chain-end caches, and the
refresh numbers above are what-if measurements of the pre-adoption
mechanism, not coverage claims; the WIN rows
(k105/k108/k122/k125/k133/k136/k139) and the whole k42..k89 block
stay with the chain owner. This session ran without access to
the user's computer (scheduled-task mode); only the GitHub
repository and the sandbox were used. Single continuous session,
no sandbox reset mid-run.
