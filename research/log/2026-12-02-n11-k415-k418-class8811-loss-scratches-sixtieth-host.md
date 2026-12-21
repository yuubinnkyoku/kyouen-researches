# n11 k415..k418 class-8811 scratches (probe_order 101..104, all LOSS(2), gate 4/4 + third pairs, two-impl agree, no cutoffs) + hypothetical k415..k418-end pins - SIXTIETH HOST FIRST LOG (2026-12-02)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (16930, 23964, 8811 included) remain UNKNOWN. Nothing
in this log adopts a verdict, flips a class status, or claims a board
outcome. All new rows are adoption-pending pre-adoption scratch; node
counts are df-pn bookkeeping only and never encode a distance.

## Environment (60th host, rebuilt from published bytes only)

- zig 0.13.0 (tarball sha256 prefix d45312e6), pinned gate trio from
  repo commit 154f3b7a (root kyouen_dfpn_root.cpp 9193f5b6, micro
  kyouen_residual_micro.hpp 5976935d, quarantine n11_s5_quarantine.hpp
  2e36d694), gate_runner 9e483210, third_impl 08ea958f (repo kit
  sha-verified). Fresh `zig c++ -std=c++20 -O2` host build.
- k18 calibration: 4 fresh-cold passes, all byte-identical raw sha
  04975a19, nodes 2,794,769, result 2, wall_s 5; input csv sha 40a6aa78
  (`target,0,5,1152921504606848033,268435456,88,0,0,0,0,0`). Gate trusted.
- k314-end chain cache rebuilt from the k20 head a6dfdd15... plus the
  294 published k21..k314 rows (55th-host kit json): sha256
  81bd431e... (7,222 rows) byte-exact, 6th independent rebuild.
- Full k315..k414 ladder re-verified logs-only on this host: all 99
  published k-end pins (k315-end .. k414-end except the unpublished
  k320-end) reproduced byte-exact, reaching the canonical k414-end
  286caafc... (7,322 rows), matching the 59th-host head of record.
- k314-end refresh worklist regenerated (5 planning inputs pinned:
  54f9c364 / b658290a / 954d3a10 / 78655e94 / 81d23160): all four
  outputs byte-exact (probe-worklist 202992f5..., 63,758 rows;
  closure 96140035...; coverage b7ba6fc1...; summary 377f7600...).

## Measurements (probe_order 101..104, class 8811, budget 15M)

Same battery protocol as the 59th-host logs: gate 4 fresh-cold passes
at budget 15,000,000 + third_impl pair (r0/r1, cap 15M), input csv
machine-generated as `target,0,5,<lo>,<hi>,<legal>,0,0,0,0,0`, third
re-derives legal and fail-closes on mismatch. All 4 rows: gate 4/4
node-exact, third pair node-identical, legal derived == advisory,
third tt clean, quads=95670 in every third run, no truncation within
budget.

| row | order | key lo:hi | legal | class | verdict | gate nodes (4/4 node-exact) | third pair expansion (r0/r1) | csv sha |
|-----|-------|-----------|-------|-------|---------|------------------------------|-----------------------------|---------|
| k415 | 101 | 6052838191243722752:0 (s5 268011) | 96 | 8811 | **LOSS(2)** | 2,053,234 | 2,318,939 / 2,318,939 | b6d6853f |
| k416 | 102 | 6052838174063853568:16384 (s5 268049) | 90 | 8811 | **LOSS(2)** | 1,740,412 | 1,946,300 / 1,946,300 | 8e0e0972 |
| k417 | 103 | 6052838174063886336:0 (s5 271163) | 100 | 8811 | **LOSS(2)** | 5,800,524 | 6,712,885 / 6,712,885 | 0d1a9fc4 |
| k418 | 104 | 6052873358435942400:0 (s5 271164) | 101 | 8811 | **LOSS(2)** | 4,413,742 | 5,081,006 / 5,081,006 | ec488876 |

Gate raw sha notes (8-hex prefixes, wall_s-only straddles): k415
711be178 x2 + e4b76b4b x2 (wall_s 3); k416 941c916a x4; k417
01bc2b99 x4; k418 3e777fab x2 + 236378a9 x2 (wall_s 8/9). Third-pair
output diffs are wall-field-only; third tt clean (ttOverwrites 4232,
735, 2523124, 999482 respectively).

The class-8811 lane measured scratch tally is now **27 LOSS vs 0 WIN**
(k392..k418, adoption-pending). Class 23964 stands at 49 LOSS vs 1 WIN
(k369), class 16930 at 21 LOSS + 4 WIN measured rows, all
adoption-pending. Both classes remain UNKNOWN.

## Hypothetical chain extension pins (owner-pending)

Built on the canonical k414-end 286caafc... (7,322 rows):

- k415-end 349c4e37e7c3529b9f9f16818f425e4205c8c3b7b8f413b766537c607c389262 (7,323 rows)
- k416-end 88717bd711739331c2654688691687930d4e77a8b8cc026b238664d0b6e31e80 (7,324)
- k417-end 69c42857eb36d9339ec8ac7292cf28dfed278f487ff6e55a26ea5faf0f08256b (7,325)
- **k418-end 81861f8435034960bb6dffd388721388d31874f038531e571c4465c0c3c9fc9e (7,326 rows)**

Chain rows appended this log (all adoption-pending, gate-node counts):

```
s5verdict,6052838191243722752,0,5,2,2053234      (k415)
s5verdict,6052838174063853568,16384,5,2,1740412  (k416)
s5verdict,6052838174063886336,0,5,2,5800524      (k417)
s5verdict,6052873358435942400,0,5,2,4413742      (k418)
```

## Next worklist entries (probe_order 105.., class 8811)

105 = s5 271222 `6052838174063853568:8` legal 100, 106 = s5 277116
`1441152159931432960:262144` legal 93, 107 = s5 280433
`1441152157783949312:262144` legal 98, 108 = s5 283315
`6052838174080630784:0` legal 89 (all class 8811, from the
regenerated worklist 202992f5..., probe-worklist.csv). These four
rows were also measured on this host within the same session; see the
second log.