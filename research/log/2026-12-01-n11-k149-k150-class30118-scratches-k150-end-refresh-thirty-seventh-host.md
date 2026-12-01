# n11 k149/k150 class-30118 frontier scratches + k150-end refresh - THIRTY-SEVENTH HOST (2026-12-01)

Thirty-seventh host of the long lane. Fresh sandbox environment
rebuilt from sha pins before any measurement: gate trio at commit
154f3b7a (root 9193f5b6 / micro 5976935d / quarantine 2e36d694),
gate_runner.sh 9e483210 (k08 kit), third_impl.js 08ea958f (k06
thirdimpl kit), zig 0.13.0 tarball d45312e6; gate_bin rebuilt and
k18 calibration byte-exact (input 40a6aa78 / stdout 04975a19,
wall_s 5). The whole published chain k21..k148 was rebuilt from
the base k20-end cache a6dfdd15 (chain/base_k20.cache, 6,928 rows)
and ALL 23 published pins reproduced byte-exact in one pass,
ending at k148-end 5869aec9...f06e (chain/k148_end.cache, 7,056
rows). Then the two worklist rows pinned by the k148-end refresh
were measured as non-commit pre-adoption scratches, followed by
the hypothetical refresh at the k150-end chain point. NOTHING here
adopts a row, consumes a verdict, or claims a board outcome.

## New measurements k149/k150

- k149 = s5 654829 `1155174403932160001:65536` legal 90 -
  **LOSS(2), gate nodes 10,505,070 = 70.0%**, 4/4 node-exact,
  raws aca4eab4 x2, 8b67a42d, 984b9a28 (bookkeeping variety,
  k140/k145 precedent; input csv 05906023...). third pair:
  LOSS(2), nodes 12,005,408, expansions 6,519,018, ttOverwrites
  7,811,104, legal 90 == 90 clean, pair node-identical
  (wall 36.05/36.24 s).
- k150 = s5 657136 `1152922604118474753:66048` legal 90 -
  **LOSS(2), gate nodes 2,293,741 = 15.3%**, 4/4 node-exact,
  raws 8e51dc96 x4 (wall_s 4; input csv 69a08a54...). third
  pair: LOSS(2), nodes 2,588,092, expansions 1,529,144,
  ttOverwrites 12,637, legal 90 == 90 clean, pair node-identical
  (wall 8.22/8.28 s).

Both resolved well inside the 15M budget, zero cutoffs, both
implementations agree. Two LOSS rows flip no owner class (as
measured, not asserted).

Hypothetical chain-end pins (owner-pending, this host):
k149-end
fe8e448b674b84034575e5f4a16805f9346d5aeccde02f359e5c62fb05e4a537
(7,057 rows), k150-end
e930d2622ed2482c18002a8ddea81941e3d8eef6732d3814b089abcc119f5d35
(7,058 rows, chain/k150_end.cache kept).

## k150-end hypothetical refresh (read-only planning)

CACHE = k150-end hypothetical chain cache e930d262 (k148-end
chain 5869aec9 + the two LOSS rows). Three-region clone of the
published k22 refresh script f306885e (clone sha 75738c99,
rroot/a/b/c/EXP/scripts/refresh.py); all five planning inputs
sha-pinned and verified (graph 54f9c364 / update8 b658290a /
board 954d3a10 / policy 78655e94 / quarantine 81d23160). The
refresh ran TWICE, all four outputs byte-identical per run pair:
closure-classes 2f7e9866..., per-root-coverage adb52f89...,
probe-worklist 9eee06e0... (64,066 data rows), refresh-summary
abadabc9...

**k150-end hypothetical refresh census**: unknown 34,179
(unchanged; LOSS rows flip nothing), free_now 39, excluded_now
341, excluded 390, closure ladder 793 unchanged. Frozen update8
resolved 383 / remaining_now 31,179 / groups_free_now 131
unchanged. Joint greedy 41,038 -> 41,036 (two LOSS rows), worklist
64,068 -> 64,066. closure_classes_first remains EMPTY. Class
30118 consumption: 39 -> 37 after k149/k150 (two direct children
consumed, all as measured).

Next candidates pinned by the k150-end worklist (all serving
class 30118, class_unknown_now 37): k151 = s5 683483
`1152922604185583617:65536` legal 97, k152 = s5 711038
`1152922604386910209:65536` legal 84, k153 = s5 753170
`1157426203745845249:65536` legal 87, then s5 754462
`1152922604118474753:66560` legal 100, s5 773515
`1152922604118507521:65536` legal 100.

## Claim status

NO verdict claimed or consumed. Standard 11x11 empty board:
UNKNOWN. All 19 central-reply roots: UNKNOWN. Two-stone root
{60,27}: UNKNOWN. Third-move pair {100,108}: UNKNOWN. Every
closure class (30118, 16957, 16930, 8785, 5343 and all others):
UNKNOWN. Nodes and wall_s are bookkeeping, never verdicts. All
rows k149/k150, the hypothetical chain-end caches, and the
refresh numbers above are what-if measurements of the pre-adoption
mechanism, not coverage claims; the WIN rows
(k105/k108/k122/k125/k133/k136/k139) and the whole k42..k89 block
stay with the chain owner. This session ran without access to
the user's computer (scheduled-task mode); only the GitHub
repository and the sandbox were used. Single continuous session,
no sandbox reset mid-run.
