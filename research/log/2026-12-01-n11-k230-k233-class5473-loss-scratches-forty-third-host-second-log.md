# n11 k230..k233 class-5473 scratches (4 LOSS) - FORTY-THIRD HOST, second same-session log (2026-12-01)

Second log of the forty-third host (same host, same environment as the
first log; the environment, chain reconstruction, k222..k229 measurements
and the k225-end/k229-end virtual refreshes are published there). This log
covers the first four worklist heads pinned by the published k229-end
refresh (this host's first log): k230..k233. Non-commit pre-adoption
scratch rows on the what-if chain keyed to the k229-end state (chain pin
81242d1a..., 7,137 rows), NOT to an adopted chain. NOTHING here adopts a
row, consumes a verdict, or claims a board outcome.

**Standard 11x11 empty board: UNKNOWN.** All 19 central-reply roots:
UNKNOWN. Two-stone root {60,27}: UNKNOWN. Third-move pair {100,108}:
UNKNOWN. Every closure class: UNKNOWN.

Protocol per row: true legal derived first with third_impl.js `--legal=-1`
(all four matched the worklist advisory values 80/90/73/89); 15M standard
budget, 4 fresh-cold passes (one process per pass), node fields identical
on all four; third_impl pair (`--cap=400000000 --wallcap=260
--memo-power=22`), pair node-identical. Two independent implementations
agree on every result below.

- **k230 = s5 203525 `1152921504623624192:1168` legal 80**: input csv sha256
  6018ea05385bd69e3ddf1605d6aab5266f8bd0b5b859e41b445f9e6c8fae23f4. 15M:
  ALL FOUR `replay,0,5,80,0,15000000,2,1082651,2,...` -
  **LOSS(2), nodes 1,082,651**, 4/4 raw byte-identical
  (317b7e19f8e233ce1dd501867809b6f182a6b7ebddbb9233ba990760d42bf600 x4).
  third_impl pair both
  `third,r0,5,80,80,2,1212098,758281,<wall>,...,clean,quads=95670,
  ttOverwrites=9` - **LOSS(2), nodes 1,212,098, expansions 758,281**,
  pair node-identical (wall 3.99/3.90 s).
- **k231 = s5 203526 `1152921504640401408:1168` legal 90**: input csv sha256
  c04be56b3f01d21771bc09d3611a5da19c6fe07a3da0f0f664610844726d7f20. 15M:
  ALL FOUR `replay,0,5,90,0,15000000,2,7641810,<wall 16/17>,...` -
  **LOSS(2), nodes 7,641,810**, wall straddle 16/17 (raws
  36dc19fd7465e9e6a32c9c23b11c20d8fef59217b5b87c12b04fc3aa6b168a6c x3 /
  ecc522ce4afa85f11646eb729559ce0c0d7af92826c2bb8b9bd516d09c8942a8 x1,
  node fields identical on all four). third_impl pair both
  `third,r0,5,90,90,2,8830865,4816901,<wall>,...,clean,quads=95670,
  ttOverwrites=4636581` - **LOSS(2), nodes 8,830,865, expansions
  4,816,901**, pair node-identical (wall 27.10/26.87 s).
- **k232 = s5 203527 `1152921504673955840:1168` legal 73**: input csv sha256
  9546360e1c5ab07b26899d058d07efcf9d8606ebe3dc305abb7a0c9cce49c36a. 15M:
  ALL FOUR `replay,0,5,73,0,15000000,2,1727693,3,...` -
  **LOSS(2), nodes 1,727,693**, 4/4 raw byte-identical
  (2041a96040265e97be598c0926d57250657ec27539d74e6446aa8766e1083600 x4).
  third_impl pair both
  `third,r0,5,73,73,2,1934846,1189742,<wall>,...,clean,quads=95670,
  ttOverwrites=675` - **LOSS(2), nodes 1,934,846, expansions 1,189,742**,
  pair node-identical (wall 6.26/6.11 s).
- **k233 = s5 203528 `1152921504606851072:1168` legal 89**: input csv sha256
  b0bd78391d24e47df6c7703bb3eb4de3fa0bf3c6457ec63bbf559d3c0a502904. 15M:
  ALL FOUR `replay,0,5,89,0,15000000,2,3796202,<wall 6/7>,...` -
  **LOSS(2), nodes 3,796,202**, wall straddle 6/7 (raws
  597f1808a61c36cfbec3f0f396d5751929981fed2250e60e6160303c5a6745cd x1 /
  fad245147ced0672a22d6f9715a018059067e4f09e9a8363a427dd3a267f9907 x3,
  node fields identical on all four). third_impl pair both
  `third,r0,5,89,89,2,4339585,2466254,<wall>,...,clean,quads=95670,
  ttOverwrites=466900` - **LOSS(2), nodes 4,339,585, expansions
  2,466,254**, pair node-identical (wall 13.30/13.15 s).

Virtual chain-end serialization pins (7,138..7,141 rows, what-if chain,
NOT adopted): k230-end
0886c921e85ae3a3992b8b74a9aaaef2c0853e68a9dcc1ecb5a560f1a009cf26 (7,138),
k231-end 5800f67841435b351133af01f836d3ff6d559e3727da31fc7d900ac6ea1b205a
(7,139), k232-end
b40ac78bd33870027ab99789a4d9ec080cb95f3f77f505e61e2b0f6f62471694 (7,140),
k233-end 11baa668154573a887f3dbabd1e3e7a237be94ded0d2dd4bcc8a25e7ebd73021
(7,141).

Predicted bookkeeping (owner-pending what-if, by member-row consumption;
no refresh run in this second log): **class 5473 (rank-1) unknown_now
9 -> 5** if all four LOSS scratch rows are adjudicated as consumed. No
k233-end refresh was run this session; the next host should run it (or
measure straight from the pinned k230..k233 keys) - the next worklist
heads after the published k229-end refresh list are k234 = s5 203529
`1152921504606847008:1168` legal 76 and beyond (advisory legal; derive
true legal first).

## Claim status

NO verdict claimed or consumed. Standard 11x11 empty board: **UNKNOWN**.
All 19 central-reply roots: UNKNOWN. Two-stone root {60,27}: UNKNOWN.
Third-move pair {100,108}: UNKNOWN. Every closure class (5473 and all
others): UNKNOWN. The four k230..k233 rows are pre-adoption LOSS scratch
rows on the what-if chain; they prune only in the owner-pending
hypothetical. The k223 WIN scratch from this host's first log (like
k105/k108/k122/k125/k133/k136/k139/k185/k205/k220) remains owner-pending.
