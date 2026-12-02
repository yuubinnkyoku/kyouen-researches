# n11 k395..k398 class-8811 scratches (probe_order 81..84, all LOSS(2), gate 4/4 + third pairs, two-impl agree, no cutoffs) + full k315..k394 ladder re-verification + hypothetical k395..k398-end pins - FIFTY-NINTH HOST (2026-12-02)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (16930, 23964, 8811 included) remain UNKNOWN. Nothing
in this log adopts a verdict, flips a class status, or claims a board
outcome. All new rows are adoption-pending pre-adoption scratch; node
counts are df-pn bookkeeping only and never encode a distance.

## Environment rebuild + calibration

- zig 0.13.0 (tarball pin d45312e6), gate trio at repo commit 154f3b7a:
  root 9193f5b6, micro 5976935d, quarantine 2e36d694 (all sha-verified
  from the preserved 53rd-stage copies), gate_runner 9e483210,
  third_impl 08ea958f. Fresh `zig c++ -std=c++20 -O2` host build.
- k18 calibration: 4 fresh-cold passes, all byte-identical raw sha
  04975a19, nodes 2,794,769, result 2, wall_s 5; input csv sha 40a6aa78
  (`target,0,5,1152921504606848033,268435456,88,0,0,0,0,0`). Gate trusted.

## Chain ladder re-verification (logs-only, this host)

Starting from the canonical k314-end cache 81bd431e... (7,222 rows,
sha-verified), the k315..k394 extension ladder was rebuilt from
published log rows (634122cf / cc381a49 / aa974239 / 2b64b3da / a57aa872
patches + the 53rd/54th/55th log tables for k315..k321, k329, k330;
k369 uses the 30M authoritative WIN row). All checkpoint pins
reproduced byte-exact: k315-end a2fa6123, k316-end c1d6ffc0, k317-end
94372aa9, k318-end d8376e4b, k319-end e9fa61c0, k328-end 15544ea9,
k330-end 4ff238ad, k350-end 8f473f50, k360-end f7932311, k369-end
d5f8542f, k372-end 53ddf766, k390-end ceacf248, k391-end f81b4fd3,
k392-end 16676fae, k393-end 6e5ab32f, k394-end 2ffe8983 (7,302 rows,
16/16 OK). The worklist 202992f5 (63,758 rows), closure 96140035 and
coverage b7ba6fc1 were reused from the same verified stage snapshot.

## Measurements (battery protocol identical to 58th host)

Gate 4 fresh-cold passes at budget 15,000,000 + third_impl pair
(r0/r1, cap 15M), input csv machine-generated as
`target,0,5,<lo>,<hi>,<legal>,0,0,0,0,0`, third re-derives legal and
fail-closes on mismatch. All 4 rows: gate 4/4 node-exact, third pair
node-identical, legal derived == advisory, third tt clean, quads=95670
in every third run, no truncation within budget.

| row | order | key lo:hi | legal | class | verdict | gate nodes (4/4 node-exact) | third pair nodes (r0/r1) | csv sha |
|-----|-------|-----------|-------|-------|---------|------------------------------|--------------------------|---------|
| k395 | 81 | 1441152155636466688:262144 (s5 228610) | 100 | 8811 | **LOSS(2)** | 3,976,234 | 4,603,804 / 4,603,804 | a1202134 |
| k396 | 82 | 6052838174063853570:0 (s5 234047) | 100 | 8811 | **LOSS(2)** | 3,605,746 | 4,170,933 / 4,170,933 | bde06548 |
| k397 | 83 | 6052838174063855616:0 (s5 234056) | 100 | 8811 | **LOSS(2)** | 7,986,637 | 9,224,942 / 9,224,942 | 67afcde9 |
| k398 | 84 | 1441152155636466176:262144 (s5 234121) | 101 | 8811 | **LOSS(2)** | 5,214,181 | 6,093,237 / 6,093,237 | 29be9b15 |

Gate raw sha notes (8-hex prefixes, wall_s-only straddles): k395
f2493e8c x2 + b7fc51b8 x2 (wall_s 8/7); k396 7453abc9 x4; k397
35a8c253 x3 + b169b4fc (wall_s 15/16); k398 daf1f1e7 x4. Third-pair
output diffs are wall-field-only; third tt clean (ttOverwrites 634608,
368887, 5030643, 1915074 respectively).

The class-8811 lane measured scratch tally is now **7 LOSS vs 0 WIN**
(k392..k398, adoption-pending). Class 23964 stands at 49 LOSS vs 1
WIN (k369), class 16930 at 21 LOSS + 4 WIN measured rows, all
adoption-pending. Both classes remain UNKNOWN.

## Hypothetical chain extension pins (owner-pending)

Built on the verified k394-end 2ffe8983... (7,302 rows):

- k395-end 21ef4704c3617bd1ed890f82b9b9231113c8b722ebbee33504b1a996c553ff54 (7,303 rows)
- k396-end bcdd10603562707ee4763d06dc19b05da8c6e84d357c8357ede2bb0f11ac109a (7,304)
- k397-end 1a6ec81ca2261ec9131b011be4d193a4d492e6e38c32a766e5555b04ffb880d4 (7,305)
- **k398-end 7cf9b4fb6ed2d430cc941b1c467dddfb456fba29052ea750cf4fd52f1ec5e713 (7,306 rows)**

Chain rows appended this log (all adoption-pending, gate-node counts):

```
s5verdict,1441152155636466688,262144,5,2,3976234 (k395)
s5verdict,6052838174063853570,0,5,2,3605746     (k396)
s5verdict,6052838174063855616,0,5,2,7986637     (k397)
s5verdict,1441152155636466176,262144,5,2,5214181 (k398)
```

## Next worklist entries (probe_order 85.., class 8811)

85 = s5 239180 `6052838174068047872:0` legal 95, 86 = s5 239183
`6052838174063853572:0` legal 85, 87 = s5 239248
`1441152155636465920:262144` legal 88, 88 = s5 244297
`6052838174063853576:0` legal 96 (all class 8811, from the
regenerated worklist 202992f5..., probe-worklist.csv).