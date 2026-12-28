# n11-8459 closure third-party xcheck (1630z lane, 2026-12-28 17:05Z)

Independent third-party verification of the 8459 battery closure
(1550z lane, STOP_AT_WIN terminal 4/63, commit d39df082 16:17:57Z:
3 LOSS(2) 304117/215148/304115 + WIN child 304116 WIN(1) @15M
two-impl). Written from scratch by the 1630z long-term lane while its
34849 takeover battery runs; does NOT reuse the 8459 kit's audit
script (independent parser, independent assumptions, disclosed
below).

## Method

- Fetched all 34 files of the published 8459 kit (root 4 + input 2 +
  output 1 + output/raw 27) from main; every file verified
  git-blob-sha1-exact against the main listing (fetch-listing-sha1.json,
  34/34, 0 mismatch).
- xcheck_8459_closure.py re-parses the raws independently and checks:
  (1) per-key: done-marker capres/res15 parse, gate pp1-pp4 @15M 4/4
  node-exact with uniform result, gate legal == expected, third A/B
  pair-identical (wall_s excluded), third verdict concordant with
  gate, legal probe derived == expected; (2) STOP_AT_WIN terminal
  semantics: win-set == {304116}, done keys are the 4-key prefix of
  the keys-8459.txt priority order, 304116 is key #1; (3) merge
  consistency: raw-gate-passes.txt / raw-third.txt are exact
  concatenations of the per-key files in priority order; (4)
  costchild-verdict-8459.csv: 4 rows, verdict/nodes/third_verdict/
  third_pair all consistent with the raws; (5) k18cal START+END
  brackets: all gate rows pinned 2,794,769 result=2, all third rows
  pinned 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792.

## Results: ALL PASS, 0 FAIL

- 304116 WIN(1) @15M: gate pp1-pp4 node-exact 9,750,497 4/4
  result=1, third A/B pair-identical result=1 concordant, legal
  106=106. The WIN child verdict is reproduced from the published
  raws by an independent parser.
- 304117 LOSS(2) @15M (5,654,172), 215148 LOSS(2) @15M (9,574,079),
  304115 LOSS(2) @15M (6,154,056): all 4/4 node-exact, third
  pair-identical concordant, legal probes match.
- Terminal 4/63 (not 1/63) is legitimate: 304116 is key #1 but was
  the slowest of the first wave (9.75M nodes); the maxpar-2 runner
  launched 215148 (16:03:58Z) and 304115 (16:09:00Z) before 304116's
  STOP_FIRST_WIN marker appeared (16:09:00Z, runner-r1.log) - the
  runner then broke before key #5. No protocol violation.
- k18cal START+END brackets both pinned exact.

## Registry note (1630z lane, same session)

New WIN child 304116 was cross-checked against the frozen u63
children CSV (git blob 607a2b14, 16,029 keys, byte-verified on
extract) and the u62 r6 worklist children CSV (blob 121584c0,
12,083 keys): 304116 appears in NEITHER (the other three 8459 keys
do: 304117 serves 11689, 304115 serves 8910, 215148 serves 5947).
So 304116 carries no citation value for the u62/u63 bands; it
joins the WIN-kids registry as a new witness for future band
consumption (u64+), making the union 135 keys after the 134-key
correction in the 1450z xcheck kit.

## Reproduce

python3 xcheck_8459_closure.py <path-to-n11-8459-battery-kit>

11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.
