# n11 k483..k492 class-2634 scratches (worklist probe_order 169..178, 6 LOSS + 4 WIN incl. the lane's 2nd..5th WIN rows, gate 4/4 + third pairs, two-impl agree, no cutoffs) + cross-host node-exact convergence with the 63rd host on the wl157..168 key set + hypothetical k483..k492-end pins - SIXTY-FOURTH HOST (2026-12-02)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (16930, 23964, 8811, 2634, 8785 included) remain
UNKNOWN. Nothing in this log adopts a verdict, flips a class status,
or claims a board outcome. All new rows are adoption-pending
pre-adoption scratch; node counts are df-pn bookkeeping only and
never encode a distance. All WIN rows await the chain owner's
adjudication (k33/k444 precedent).

## Environment (64th host, rebuilt from published bytes only)

- zig 0.13.0 tarball sha256 d45312e6..., pinned gate trio at repo
  commit 154f3b7a (root 9193f5b6, micro 5976935d, quarantine
  2e36d694, all sha-verified on raw download), gate_runner 9e483210,
  third_impl 08ea958f (repo kit sha-verified). Fresh
  `zig c++ -std=c++20 -O2` host build. **Rebuilt TWICE**: a
  mid-session sandbox reset (300s timeout during the wl171/172
  battery) wiped the first working tree; the environment was
  re-fetched and re-built from published bytes only, and the k18
  calibration was re-run.
- k18 calibration BYTE-EXACT on BOTH builds: input csv 40a6aa78,
  gate raw sha **04975a19 x2** per build (nodes 2,794,769, result 2,
  wall_s 5), third_impl corroboration LOSS(2) nodes 3,206,199,
  ttOverwrites 66,792. Gate trusted on both.
- Post-reset spot reproduction: wl157 (k471 `1297599642638221312:128`)
  and wl166 (k480 `1297604040682635264:128`) re-run 4/4 fresh-cold
  passes after the reset: node counts identical to the pre-reset
  measurements (3,231,157 / 1,647,614), input csv shas identical
  (6616d586 / 5b97b899), and raw output sha prefixes byte-identical
  (a470df16 x4 / 868657f6 x4). third_impl pairs also node-identical
  to the pre-reset values (3,685,445 / 1,845,616). Cross-reset
  determinism confirmed.

## Chain state verified (logs-only, no DFS needed this time)

- k314-end rebuilt byte-exact (81bd431e..., 7,222 rows) from the k20
  adoption-kit head a6dfdd15 (6,928 rows) plus the 55th-host kit
  increment-rows.json (294 rows) under the published serialization
  rule (header line, rows sorted by (len(lo), lo, len(hi), hi),
  joined "\n", trailing newline). **9th independent logs-only
  rebuild**; notably the sorted-insert construction reproduces the
  pin directly with no candidate-DFS search.
- Full k315..k470 ladder re-verified from the published logs: all 156
  rows extracted (chain-row blocks + the seven table-only rows
  k315..k321), every published k-end pin on the path matched, head
  of record **k470-end a8382f71... (7,378 rows)** reproduced.
- The parallel 63rd host's k471..k482 rows re-applied from its three
  published logs: all six published pins (k471/k474/k475/k478/
  k479/k482-end) reproduced byte-exact on this host, reaching
  **k482-end (7,390 rows)** as the base for this session's new pins.
- k314-end refresh worklist regenerated locally (5 planning inputs
  pinned: 54f9c364 / b658290a / 954d3a10 / 78655e94 / 81d23160, all
  sha-verified): all four outputs byte-exact (probe-worklist
  202992f5..., 63,758 rows; closure 96140035...; coverage b7ba6fc1...;
  summary 377f7600...). 8th host reproduction.

## Cross-host node-exact convergence (wl157..168, 12 keys)

This session independently measured the worklist 157..168 key set
(on this host's own calibrated gate build, before the parallel 63rd
host's logs were fetched) and found **all 12 rows node-exact** with
the 63rd host's published k471..k482 rows: 103007
`1297599642638221312:128` 3,231,157 / 103067
`4035225266258182144:16` 3,984,353 / 103100
`1297599643172995072:128` 6,523,115 / 103140
`1297599643709865984:128` 3,081,141 / 103189
`1297599644783607808:128` 2,242,711 / 103225
`1297599646931091456:128` 2,963,287 / 103284
`4035225266258182144:32` 1,988,271 / 103300
`1297600742147751936:128` 4,217,933 / 103332
`1297601841659379712:128` 2,065,627 / 103364
`1297604040682635264:128` 1,647,614 / 103400
`1297608438729146368:128` 5,408,123 / 103430
`1299851442449809408:128` 4,756,410 - all LOSS(2), all
gate-4/4-node-exact, all third pairs node-identical, two
implementations agreeing on both hosts. The two hosts numbered the
middle rows in a different measurement order (the 63rd host in
worklist order); the row SETS are identical and the sorted
serialization makes the k482-end state order-independent, verified
by the pin reproduction above.

Numbering note (owner-review flag, minor): the 62nd host's "next
worklist entries" listed 158..160 as s5 103140/103189/103225, which
are worklist rows 160..162 (worklist 158 = s5 103067 and 159 = s5
103100 were skipped in that hand-list). Both keys are legitimate
unmeasured class-2634 rows and were measured by both hosts anyway
(63rd host k472/k473, this host's earlier pass k475/k476 numbering
before the 63rd host's convention was fetched).

## New measurements: worklist probe_order 169..178 (k483..k492)

Same battery protocol as the 62nd/63rd-host logs: gate 4
fresh-cold passes at budget 15,000,000 + third_impl pair (r0/r1,
cap 15M, wallcap 260, memo-power 22), input csv machine-generated as
`target,0,5,<lo>,<hi>,<legal>,0,0,0,0,0`, third re-derives legal and
fail-closes on mismatch. All 10 rows: gate 4/4 node-exact, third
pair node-identical, legal derived == advisory, third tt clean,
quads=95670 in every third run, no truncation within budget, no
15M-cap INDET rows (all four WIN rows closed inside the 15M cap on
BOTH implementations, so no 30M escalation was needed).

| row | wl order | key lo:hi | legal | class | verdict | gate nodes (4/4 node-exact) | third pair expansion (r0/r1) | csv sha |
|-----|----------|-----------|-------|-------|---------|------------------------------|-------------------------------|---------|
| k483 | 169 | 1302103242263494656:128 (s5 103466) | 91 | 2634 | **LOSS(2)** | 5,217,996 | 6,037,106 / 6,037,106 | 6d9026be |
| k484 | 170 | 1306606841890865152:128 (s5 103497) | 87 | 2634 | **LOSS(2)** | 3,552,276 | 4,025,179 / 4,025,179 | 546337c9 |
| k485 | 171 | 1315614041145606144:128 (s5 103531) | 91 | 2634 | **LOSS(2)** | 9,303,752 | 10,794,979 / 10,794,979 | 8e48934854 |
| k486 | 172 | 4035225266274959360:0 (s5 103557) | 89 | 2634 | **LOSS(2)** | 10,037,679 | 11,684,903 / 11,684,903 | 38b63b23 |
| k487 | 173 | 4035225266258182144:64 (s5 103558) | 85 | 2634 | **WIN(1)** | 6,366,900 | 7,348,868 / 7,348,868 | 6c030e5e |
| k488 | 174 | 4035225541136089088:0 (s5 103559) | 84 | 2634 | **LOSS(2)** | 5,623,123 | 6,607,028 / 6,607,028 | 66be7657 |
| k489 | 175 | 4035788216211603456:0 (s5 103560) | 82 | 2634 | **WIN(1)** | 2,521,302 | 2,856,756 / 2,856,756 | 6beb2216 |
| k490 | 176 | 3603442651849818112:128 (s5 103561) | 82 | 2634 | **WIN(1)** | 5,973,924 | 6,817,094 / 6,817,094 | 664097f3 |
| k491 | 177 | 5909285661063512064:128 (s5 103562) | 76 | 2634 | **LOSS(2)** | 3,572,851 | 4,054,638 / 4,054,638 | 2ffecfc6 |
| k492 | 178 | 10448914085452972032:128 (s5 103563) | 84 | 2634 | **WIN(1)** | 8,120,312 | 9,415,663 / 9,415,663 | 9aea07d2 |

Gate raw sha notes (10-hex prefixes, wall_s-only straddles): k483
55c0651c50 x2 + 3e35dd098c x2 (wall_s 11/10, pre-reset build); k484
94f57195f0 x4 (pre-reset build); k485 13d5248753 x3 + ddad20adf2; k486
8275fc9b48 x4; k487 bf7ae5e86c x4; k488 890e78097b x4; k489
bf775b6137 x2 + 051b6b55db x2 (wall_s 5/4); k490 8dc172fed4 x2 +
ebd291630c x2 (wall_s 12/11); k491 bc9a553484 x4; k492 0439df4eba x3
+ a0a564c5d9. Third-pair output diffs are wall-field-only; third tt
clean (ttOverwrites 1,859,940 / 303,826 / 6,600,675 / 7,490,599 /
3,155,610 / 2,418,261 / 24,138 / 2,626,959 / 311,179 / 5,221,365
respectively).

Four WIN rows (k487, k489, k490, k492), the class-2634 lane's 2nd
through 5th WIN rows after k444. All four closed WIN(1) inside the
15M cap on both implementations (gate nodes 6.37M/2.52M/5.97M/8.12M;
third expansions 7.35M/2.86M/6.82M/9.42M, all < 15M), two-impl
agree, gate 4/4 node-exact, third r0/r1 node-identical, tt clean.
**Adoption-pending; owner adjudication required** (k444 precedent:
WIN rows do not flip any class status by themselves, and class 2634
stays UNKNOWN regardless).

The class-2634 lane measured scratch tally is now **40 LOSS vs 5
WIN** (k443..k492, adoption-pending; k444/k487/k489/k490/k492 are
the WIN rows). Class 8811 stands at 51 LOSS vs 1 WIN (k441), class
23964 at 49 LOSS vs 1 WIN (k369), class 16930 at 21 LOSS + 4 WIN
measured rows, all adoption-pending. All classes remain UNKNOWN.

## Hypothetical chain extension pins (owner-pending)

Built on the 63rd host's k482-end state (verified byte-exact on
this host, 7,390 rows):

- k483-end 2614bbe71f6f54d7a685c0ff2024de2aadb6b4d20692300ce2c025df1e71dcec (7,391 rows)
- k484-end f0c17734b2e12a1ef241339c0be42612e5c7725ed634f50a806c4936f84bd8f1 (7,392)
- k485-end 9846b795bf15af0271e6bf381134bd2c95e29680a4963dc573d4fc1d999d1abc (7,393)
- k486-end 2e236edf758df954957c65f0b860ddb39ef7a677a381843d991b68bb957a0fec (7,394)
- k487-end 8b2c8d0e0106140e512d45c7e6c2831d86edf47ceffcd61fd369514ab7947dda (7,395)
- k488-end 98169755c7fb22e710b478e71d74030db1054d3358192fef679a2a0e98c6d63d (7,396)
- k489-end 37d6f975bd22a334c84514f0060c6a11c290d9b331166e6e2968a3b18e09d54a (7,397)
- k490-end d7eea417eb5aa7cb3d364f2e6e67ba5cdb5b57dd98f8b53583512c207eafd5f2 (7,398)
- k491-end e2620b922d3b614db55a9d737c3ecb082f2be070977c9cc9307a760bd537ab9a (7,399)
- **k492-end f62eb0c8182f4b8e352cb91e61aa7f81e40b7b9409b2a2900d67448ba4da36c1 (7,400 rows)**

Chain rows appended this log (all adoption-pending, gate-node
counts):

```
s5verdict,1302103242263494656,128,5,2,5217996    (k483)
s5verdict,1306606841890865152,128,5,2,3552276    (k484)
s5verdict,1315614041145606144,128,5,2,9303752    (k485)
s5verdict,4035225266274959360,0,5,2,10037679    (k486)
s5verdict,4035225266258182144,64,5,1,6366900    (k487, WIN row)
s5verdict,4035225541136089088,0,5,2,5623123     (k488)
s5verdict,4035788216211603456,0,5,1,2521302     (k489, WIN row)
s5verdict,3603442651849818112,128,5,1,5973924   (k490, WIN row)
s5verdict,5909285661063512064,128,5,2,3572851   (k491)
s5verdict,10448914085452972032,128,5,1,8120312  (k492, WIN row)
```

## Next worklist entries (probe_order 179.., class 2634 then 8785)

179 = s5 103564 `10412885288434008064:128` legal 78 (class 2634,
last class-2634 row in this segment), then the worklist enters a new
class for the lane: 180 = s5 86114 `1224979373656899584:1` legal 78,
181 = s5 100564 `1224979098778992640:262145` legal 78, 182 = s5
198530 `1225542323476103168:1` legal 82 (all class 8785,
class_unknown_now 51, closure_first 16, from the regenerated
worklist 202992f5..., probe-worklist.csv).

## Status guards

- 11x11 empty board: UNKNOWN (unchanged).
- All k483..k492 rows are adoption-pending scratch; no verdict
  adopted, no class flipped. The four WIN rows are two-implementation
  scratch evidence only and await the chain owner.
- Node counts are df-pn bookkeeping, not distance or depth claims.
- All 10 rows closed under the 15M cap on both implementations; no
  cutoff rows.
- This host has no access to the owner's computer; everything was
  rebuilt from published bytes only. The mid-session sandbox reset
  and rebuild are disclosed above; first-pass raws for the wl157..168
  convergence set lived on the pre-reset build, and the post-reset
  spot reproduction (k471/k480 byte-identical raws) plus the 63rd
  host's independent publication of the same 12 rows keep the
  record fully externally verifiable.
