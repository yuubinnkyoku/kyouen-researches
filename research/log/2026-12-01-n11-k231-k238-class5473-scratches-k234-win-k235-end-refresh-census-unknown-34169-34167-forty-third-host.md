# N11 lane log: k231..k238 class-5473 scratch measurements (7 LOSS + fourth frontier WIN scratch k234), k235-end hypothetical refresh - FORTY-THIRD HOST (2026-12-01)

Forty-third host continuation of the n11 lane (previous: forty-second
host two logs, latest main n11 lane pin 17885b11). NOTHING here
adopts a row, consumes a verdict, or claims a board outcome. The
standard 11x11 empty board: UNKNOWN. All 19 central-reply roots:
UNKNOWN. Two-stone root {60,27}: UNKNOWN. Third-move pair
{100,108}: UNKNOWN. Every closure class stays UNKNOWN at every
point in this log. All rows are pre-adoption scratch,
owner-pending. Verified at session start: no other host had
published k222+ (latest main fast-lane tip 13bbc74c; n11 lane tip
still 17885b11), so k231..k238 are new measurements by this host.

## Measurements k231..k235 (k230-end worklist heads, unpublished scratch, owner-pending)

Same protocol as lane 42: gate 4 fresh-cold passes at 15M
(`--n=11 --memo=22 --only=5 --exact-order=count`, fresh-cold per
pass, no cutoffs, no escalations) + third_impl.js pair. All eight
rows finished inside the 15M budget with zero cutoffs.

- k231 = s5 203526 `1152921504640401408:1168` legal 90 -
  **LOSS(2), gate nodes 7,641,810 = 51.0%**, 4/4 node-exact, raws
  36dc19fd... x2 / ecc522ce... x2 (wall_s 15/16 straddle, node
  fields identical on all four; input csv c04be56b...). third pair:
  both LOSS(2), nodes 8,830,865, expansions 4,816,901,
  ttOverwrites 4,636,581, legal 90 == 90 clean, pair
  node-identical.
- k232 = s5 203527 `1152921504673955840:1168` legal 73 -
  **LOSS(2), gate nodes 1,727,693 = 11.5%**, 4/4 node-exact, raws
  2041a960... x4 byte-identical (wall_s 3 all four; input csv
  9546360e...). third pair: both LOSS(2), nodes 1,934,846,
  expansions 1,189,742, ttOverwrites 675, legal 73 == 73 clean,
  pair node-identical.
- k233 = s5 203528 `1152921504606851072:1168` legal 89 -
  **LOSS(2), gate nodes 3,796,202 = 25.3%**, 4/4 node-exact, raws
  fad24514... x4 byte-identical (wall_s 7 all four; input csv
  b0bd7839...). third pair: both LOSS(2), nodes 4,339,585,
  expansions 2,466,254, ttOverwrites 466,900, legal 89 == 89
  clean, pair node-identical.
- **k234 = s5 203529 `1152921504606847008:1168` legal 76 -
  WIN(1), gate nodes 5,004,259 = 33.4%**, 4/4 node-exact, raws
  3be75b7c... x3 / a7416a80... x1 (wall_s 9/10 straddle, node
  fields identical on all four; input csv 7f38339d...). third
  pair: both WIN(1), nodes 5,717,892, expansions 3,399,672,
  ttOverwrites 1,565,353, legal 76 == 76 clean, pair
  node-identical. FOURTH WIN(1) scratch of the class-5473 series
  (after k205, k220, k223) and both implementations agree;
  owner-pending adjudication, nothing adopted here.**
- k235 = s5 203530 `1152921504606855168:1168` legal 86 -
  **LOSS(2), gate nodes 5,676,716 = 37.8%**, 4/4 node-exact, raws
  d0d205f7... x4 byte-identical (wall_s 11 all four; input csv
  e76e54ea...). third pair: both LOSS(2), nodes 6,516,053,
  expansions 3,630,773, ttOverwrites 2,327,979, legal 86 == 86
  clean, pair node-identical.

Hypothetical chain-end pins (owner-pending, this host; built by
sorted insertion of one `s5verdict,<lo>,1168,5,<res>,<nodes>` row
each into the previous hypothetical chain-end): on k230-end
0886c921... (7,139 rows): k231-end 5800f678... (7,140), k232-end
b40ac78b... (7,141), k233-end 11baa668... (7,142), k234-end
74f8a4ad... (7,143, WIN 295 / LOSS 6,847), k235-end
55b958e610ac449903f154d4d6909d9f05be212af397df809c09472c9d80a279
(7,144 rows; WIN 295 / LOSS 6,848).

## k235-end hypothetical refresh (read-only planning)

Clone of the same three-region f306885e refresh (script lineage
b454c244 -> k225-end clone -> k230-end clone -> this k235-end
clone; only the CACHE path `k235-end.cache` and
CACHE_SHA_EXPECTED `55b958e6...` regions differ from the published
k21 template; computation bytes identical). All five input pins
re-verified: dependency-graph 54f9c364..., update8 b658290a...,
board independent.py 954d3a10..., policy 78655e94..., quarantine
81d23160.... TWO runs, all four outputs byte-identical:
closure-classes 5412cc4d..., per-root-coverage e8f5d768...,
probe-worklist 01765e39... (63,972 data rows), summary
c87e059b...; stdout pin 41489bc0... identical on both runs.

- census: unknown 34,169 -> **34,167 (-2)** and excluded_now
  351 -> **353 (+2)**. The -2 is ENTIRELY the k234 WIN(1) win-hit
  flip (2 owner S4 classes of class 5473); the 4 LOSS rows
  k231/k232/k233/k235 flip nothing. Both flips are CONDITIONAL,
  owner-pending (k234 is unadjudicated scratch); the
  published-chain census remains at the k205-less baseline.
- free_now 39 / excluded 390 unchanged; remaining_now / joint
  greedy unchanged in kind; class 5473 class_unknown_now 8 -> 3
  and closure_classes_first is again [class 5473,
  unknown_now 3].
- worklist: 63,979 -> 63,972 (five measured candidates consumed).
- Next worklist heads (class 5473, class_unknown_now 3):
  k236 = s5 203531 `1152921504606863360:1168` legal 87,
  k237 = s5 203532 `1152921504606879744:1168` legal 90,
  k238 = s5 203533 `1152921504606849024:1168` legal 89; next
  after those: class 16957 (class_unknown_now 51) heads s5 91296
  `10376293541461753856:264` legal 87, s5 201465
  `3458764513820672000:264` legal 78.

## Measurements k236..k238 (k235-end worklist heads, same session)

Same protocol, all inside 15M, zero cutoffs:

- k236 = s5 203531 `1152921504606863360:1168` legal 87 -
  **LOSS(2), gate nodes 2,631,867 = 17.5%**, 4/4 node-exact, raws
  1c3d4753... x4 byte-identical (wall_s 5 all four; input csv
  d12946f9...). third pair: both LOSS(2), nodes 2,966,463,
  expansions 1,765,502, ttOverwrites 36,300, legal 87 == 87 clean,
  pair node-identical.
- k237 = s5 203532 `1152921504606879744:1168` legal 90 -
  **LOSS(2), gate nodes 2,393,154 = 16.0%**, 4/4 node-exact, raws
  e823f715... x2 / 08523c5c... x2 (wall_s 5/4 straddle, node
  fields identical on all four; input csv 058722ac...). third
  pair: both LOSS(2), nodes 2,714,005, expansions 1,589,564,
  ttOverwrites 20,573, legal 90 == 90 clean, pair node-identical.
- k238 = s5 203533 `1152921504606849024:1168` legal 89 -
  **LOSS(2), gate nodes 6,874,017 = 45.8%**, 4/4 node-exact, raws
  3f95315e... x3 / db8e7a59... x1 (wall_s 13/14 straddle, node
  fields identical on all four; input csv 8c82e015...). third
  pair: both LOSS(2), nodes 7,908,354, expansions 4,383,807,
  ttOverwrites 3,714,263, legal 89 == 89 clean, pair
  node-identical.

Hypothetical chain-end pins on k235-end 55b958e6... (7,144):
k236-end 01ac212a... (7,145), k237-end 62fa0f8b... (7,146),
k238-end 5a12a2efac9a6bd8fe6396729af793e3b4a7b4fa365f988a2cfee158507b058c
(7,147 rows). No k238-end refresh was run this session (all three
rows are LOSS, no win-hit; next host should refresh k238-end or
continue consuming class-5473 heads if the ladder still lists
them).

## Semantics (no verdict consumed)

The k234 WIN(1) is an experiment fact about ONE s5 position
measured by two independent implementations. It is NOT a verdict
for class 5473, NOT a win-hit claim, NOT a coverage event, and
NOT an adoption. All refresh numbers above are measurements of
the hypothetical chain-end cache, owner-pending throughout. The
standard 11x11 empty board stays UNKNOWN.
