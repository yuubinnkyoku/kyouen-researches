# n11 12643 completion 529-544 recovery kit (115th host, 2026-12-04)

Recovery publication of the class-12643 worklist rows 529..544: the
gate battery (4 independent fresh-cold passes per row; row 530
escalated to a decisive 30M battery pp5..pp8) and the third-impl
pairs were executed by the dead 113th-host session (97th-host
continuation lane, died 2026-12-04 with its workspace unpublished).
This host recovered the complete byte set from that session's
knowledge-mount backup, completed the missing pieces, and verified
everything end to end. Verdicts: **11 LOSS(2) + 5 WIN(1)** (rows
530, 540, 542, 543, 544), all gate 4/4 node-exact, all third pairs
node-identical, two implementations agree on every row. Extension
pins r529-end..r544-end advance the ladder from r528-end (7,744
rows, `cc44c7c6...`) to r544-end (**7,760 rows, sha256
`21f6bf7f...`**). The worklist frontier moves 529 -> **545**
(class 13758); class 12643 has **0 rows remaining** in the 492-703
worklist (53/53 in-chain, all gate-confirmed).

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply
root, both second stones {60, 27}, both third replies {100, 108},
and all closure classes (12643, 13758, 14103, 16513 included)
remain UNKNOWN. Nothing in this kit adopts a verdict, flips a
class status, or claims a board outcome. All rows are
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner. Node counts are df-pn bookkeeping, not distance or
depth claims.

## Recovery and cross-host completion (honest provenance)

- The dead session's gate raws (68 files), third A-pass raws,
  scen jsons and the r544end facts CSV survived in its knowledge
  backup and are byte-identical to what this host re-derived.
- Third B passes for rows 540/542/544 and the r543 30M escalation
  pair were first completed by this host before a sandbox reset
  destroyed those outputs; they were re-run post-reset and are
  node-identical to their A passes on every field (nodes, ttHits,
  ttOverwrites, verdict; only wall_s differs).
- Row 529 (pre-registered checkpoint) was re-measured fresh by
  this host: gate 4/4 node-exact 9,349,087 and third pair
  node-exact 10,897,398, agreeing with the dead session's battery
  and the pre-registered value exactly. The fresh raws are
  published (`r529.115h.pp1-4.out`, `529.115h.t0/t1.out`).
- Row 530: 15M battery 4/4 INDET (budget exhausted) -> 30M
  escalation battery 4/4 node-exact WIN(1); third pair @30M
  clean WIN.
- Row 543: gate decisive WIN(1) @15M; third 15M pair hit the cap
  (runlimit:cap, INDET) -> 30M escalation pair clean WIN.

## Results (all class 12643, two-impl agree)

| row | key | legal | gate 4/4 nodes | verdict | third pair (clean) |
|-----|-----|-------|----------------|---------|--------------------|
| 529 | `1188967893811856384:4` | 88 | 9,349,087 | LOSS | 10,897,398 / ttOv 6,703,094 |
| 530 | `1197975093066596352:4` | 86 | 20,972,525 @30M | WIN | 24,661,644 / 20,467,340 |
| 531 | `1188967898106822656:4` | 95 | 6,284,713 | LOSS | 7,371,806 / 3,178,279 |
| 532 | `1188976689904877568:4` | 95 | 3,908,429 | LOSS | 4,532,428 / 583,393 |
| 533 | `1206982292321337344:4` | 91 | 3,489,987 | LOSS | 4,007,849 / 287,323 |
| 534 | `1152939096792891504:0` | 85 | 7,018,879 | LOSS | 8,146,406 / 3,952,314 |
| 535 | `1152956688978935920:0` | 80 | 3,928,412 | LOSS | 4,478,329 / 565,401 |
| 536 | `1152991873351024752:0` | 85 | 2,087,574 | LOSS | 2,375,209 / 6,563 |
| 537 | `1153062242095202416:0` | 93 | 3,758,934 | LOSS | 4,327,393 / 471,534 |
| 538 | `1153202979583557744:0` | 86 | 5,707,590 | LOSS | 6,625,860 / 2,436,917 |
| 539 | `1152921504606849136:0` | 95 | 4,371,833 | LOSS | 5,062,996 / 987,036 |
| 540 | `1152921504606863472:0` | 81 | 12,725,277 | WIN | 14,989,377 / 10,795,073 |
| 541 | `1152921504606879856:0` | 87 | 3,891,409 | LOSS | 4,463,420 / 550,430 |
| 542 | `1152921504606851184:0` | 88 | 8,353,596 | WIN | 9,810,571 / 5,616,274 |
| 543 | `1152921504606855280:0` | 81 | 14,246,813 | WIN | 16,894,647 @30M / 12,700,343 |
| 544 | `1188967893811855360:6` | 88 | 7,153,351 | WIN | 8,332,366 / 4,138,147 |

## Extension pins (sorted-insert under (len(lo), lo, len(hi), hi); owner-pending)

Base r528-end `cc44c7c6f45e6ee1e0832c291e68d403003211910bc9af3c54c501167327479e`
(7,744 rows, byte-reproduced from published bytes before extending):

- r529-end `b8568604...` (7,745)
- r530-end `0c5379be...` (7,746)
- r531-end `898956ab...` (7,747)
- r532-end `4dd1538f...` (7,748)
- r533-end `18daffb8...` (7,749)
- r534-end `964ae4fd...` (7,750)
- r535-end `e1cc8359...` (7,751)
- r536-end `d35b4569...` (7,752)
- r537-end `c3a041cf...` (7,753)
- r538-end `10b23783...` (7,754)
- r539-end `16cc47c9...` (7,755)
- r540-end `a9993e93...` (7,756)
- r541-end `b96863d9...` (7,757)
- r542-end `f5acd79d...` (7,758)
- r543-end `177c8a85...` (7,759)
- r544-end `21f6bf7f...` (7,760)

Full 64-hex pins in `scen/extension-pins.json` (includes the base
pin as `r528-end(base)`). Every key was machine-verified ABSENT at
the current head before its insert (enforced by the replay
script). All pins re-verified by
`reaudit/scripts/replay-r544-end-onehundredfifteenth.py`: a full
logs-only replay from the k20 head through r544-end, all pins
byte-exact, third pairs 16/16 node-identical, pre-registrations
re-scored INSIDE, facts CSV flags/verdicts/nodes MATCH, frontier
545 (class 13758), remaining census 13758:53 / 14103:53 /
16513:53 (12643: 0).

## 112th-host pre-registration re-scoring (from raws, all INSIDE)

- per-row rule: worst |rel| = 0.0114 <= 0.0191 envelope
- exchangeability total: sum fit(third) = 117.15M inside
  [76.9M, 127.9M] (P5-P95; falsifier [67.5M, 143.3M] not hit)
- decisive-subset total: sum gate = 117,248,409 inside
  [111.92M, 122.38M]
- cap-count: 1 (row 543) inside [0, 5]
- r529 checkpoint: fresh pair A=B=10,897,398 exactly

## Toolchain pins

Same toolchain as the 97th-host kits: zig 0.13.0 tarball
`d45312e6...`; gate sources from the published tenthcost kit
scripts; third impl `08ea958f` (third_impl.js, slab TT 2^22,
memoPower=22); k18 calibration gate raws included
(`k18cal.pp1-4.out`, 4/4 nodes 2,794,769). Gate battery = 4
independent fresh-cold processes, `--n=11 --memo=22 --only=5
--exact-order=count --exact-replay=<csv>
--exact-replay-budget=15000000` (30M for the r530 decisive
battery and the r543 third escalation).

## Layout

- `input/` - sixteen exact-replay input CSVs + sha256 manifest.
- `scen/` - extension rows json + full pins json (incl. base).
- `output/` - 68 gate raws (4 per row; r530 also pp5..pp8), 34
  third raws + 34 third stderr files (r543 also the 30M pair),
  the 8 fresh 115th-host r529 re-measurement raws, 4 k18
  calibration gate raws, consolidated `gate-raws-529-544.txt` /
  `third-raws-529-544.txt`, results CSV, and the r544end facts
  CSV (frontier 545).
- `scripts/` - gate4.sh (battery runner), batch16.sh (gate
  driver), gate530-30m.sh (escalation battery), tp16-a.sh /
  tp16-b.sh (third pair drivers), extpin.awk (pin extractor),
  gen-results.py (consolidated raws + results CSV generator).
- `reaudit/scripts/replay-r544-end-onehundredfifteenth.py` - the
  full logs-only replay verifier (PASS on this host before
  publication).
- `MANIFEST-sha256` - sha256 of every file in this kit.

11x11 UNKNOWN. check.py/build.py not run (no knowledge items
changed; n11-lane convention).
