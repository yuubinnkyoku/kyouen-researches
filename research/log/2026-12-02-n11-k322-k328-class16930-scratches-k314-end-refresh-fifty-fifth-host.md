# n11 k322..k328 class-16930 scratch measurements (probe_order 8..14, gate 4/4 + third pairs, two-impl agree) + k314-end refresh worklist regeneration - FIFTY-FIFTH HOST (2026-12-02)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes remain UNKNOWN. Nothing in this log adopts a verdict,
flips a class status, or claims a board outcome. All new rows are
adoption-pending pre-adoption scratch; node counts are df-pn
bookkeeping only and never encode a distance.

## Environment rebuilt and verified (55th host, after sandbox reset)

Latest main re-fetched before work (HEAD at session start 591ce8e3 =
the 54th-host second log; k321 is the last measured row). Everything
rebuilt from published bytes only:

- zig 0.13.0 tarball sha256 d45312e6... verified, pinned gate source
  trio at repo commit 154f3b7a (root 9193f5b6 / micro 5976935d /
  quarantine 2e36d694, all shas verified), `zig c++ -std=c++20 -O2`
  host build,
- gate_runner 9e483210 and third_impl 08ea958f sha-verified from the
  published k08 / k07 kits,
- **k18 calibration BYTE-EXACT**: input csv sha256
  40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629
  (machine-generated `target,0,5,1152921504606848033,268435456,88,0,0,0,0,0`),
  gate raw sha **04975a19 x2** (2-pass determinism), replay row
  `0,5,88,0,15000000,2,2794769,5,...` node-exact vs the published k18
  raw (nodes 2,794,769, result 2, wall_s 5). Gate trusted on this
  host.

## k314-end chain cache byte-exact reconstruction (third independent logs-only rebuild)

Rebuilt the canonical k314-end chain cache from published bytes only
(repo k20 head cache a6dfdd15 + 294 published increment rows k21..k314
extracted from publication logs) with the pin-anchored DFS ladder:
**81bd431e9f74403fe8847dd038274678a7657e937ada4638d4e42b745cd03a26,
7,222 data rows, 478 insertion attempts, one-shot solve.** This is
the third host to reproduce this pin logs-only; serialization rule
(header + rows sorted by (len(lo),lo,len(hi),hi), trailing newline)
re-confirmed.

## k314-end refresh worklist regenerated (55th-host clone)

Experiment `n11-k314-end-refresh-worklist-fifty-fifth-host/` (script
f306885e-lineage 3-area clone, CACHE pin 81bd431e verified,
5 input pins verified: 54f9c364 / b658290a / 954d3a10 / 78655e94 /
81d23160). Two consecutive runs BYTE-IDENTICAL on all four outputs:

- probe-worklist.csv sha256
  202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa,
  **63,758 rows** (matches the 53rd-host published count),
- closure-classes.csv 96140035, per-root-coverage.csv b7ba6fc1,
  refresh-summary.json 377f7600 (16-hex prefixes).

Census as published: closure classes 789, class census unknown 34,037
/ excluded_now 483 / free 39. probe_order 1..7 = k315..k321 (all
previously measured); probe_order 8+ measured this session below.

## Measurements k322..k328 (adoption-pending scratch, 15M)

Protocol as published: `--n=11 --memo=22 --only=5 --exact-order=count
--exact-replay=<csv> --exact-replay-budget=15000000`, FOUR fresh-cold
passes (one process per pass) + third_impl.js pair (`--cap=400000000
--wallcap=260 --memo-power=22`, r0/r1). Input csvs machine-generated
(`target,0,5,<lo>,<hi>,<legal>,0,0,0,0,0`). Zero 15M truncations.

| row | order | key lo:hi | legal | verdict | gate nodes (4/4 node-exact) | third nodes (pair node-identical) | gate wall_s | third wall_s |
|-----|-------|-----------|-------|---------|------------------------------|-----------------------------------|-------------|--------------|
| k322 | 8 | 1155173304688967680:272 (s5 557488) | 91 | **LOSS(2)** | 12,418,337 | 14,526,152 (exp 7,915,127) | 47/70/62/62 | 118.73/107.94 |
| k323 | 9 | 1152922604386910208:272 (s5 558197) | 80 | **WIN(1)** | 10,145,248 | 11,859,062 (exp 6,690,032) | 43/48/50/44 | 88.31/86.33 |
| k324 | 10 | 1152921505412153344:272 (s5 558818) | 95 | **LOSS(2)** | 4,406,725 | 5,117,164 (exp 2,880,973) | 21/19/21/17 | 38.09/38.73 |
| k325 | 11 | 1152921504875544576:272 (s5 559418) | 85 | **LOSS(2)** | 6,473,439 | 7,490,804 (exp 4,158,011) | 31/32/30/20 | 55.21/50.32 |
| k326 | 12 | 1152921504875282560:272 (s5 559947) | 97 | **LOSS(2)** | 5,055,468 | 5,864,651 (exp 3,280,382) | 25/23/22/17 | 44.81/41.12 |
| k327 | 13 | 1152921504875282496:272 (s5 560833) | 85 | **LOSS(2)** | 2,130,891 | 2,425,867 (exp 1,407,988) | 5/5/4/4 | 7.69/7.69 |
| k328 | 14 | 1152921504875413504:272 (s5 560860) | 85 | **LOSS(2)** | 7,330,010 | 8,470,268 (exp 4,589,506) | 34/36/35/27 | 60.54/64.19 |

- k322 gate raw shas f3d24902/e0e25ac2/13d57ea9/13d57ea9
  (wall_s-only diffs where they differ); third r0/r1 output rows
  identical (0d53c779/02073285 wall-only diff), legal 91 == 91
  clean, ttOverwrites 10,331,848.
- k323 gate raw shas 95f4f847/d6b4085e/f340be20/d953adeb
  (wall_s-only diffs); third pair identical, legal 80 == 80 clean,
  ttOverwrites 7,664,758.
- k324 gate raw shas d0c4734a/dbb6c95d/d0c4734a/d88060b8
  (wall_s-only diffs); third pair identical, legal 95 == 95 clean,
  ttOverwrites 1,017,871.
- k325 gate raw shas f0ee0e31/08ca6858/466fe202/86903cd9
  (wall_s-only diffs); third pair identical (76641d76/49aa086c
  wall-only diff), legal 85 == 85 clean, ttOverwrites 3,297,188.
- k326 gate raw shas 2be8204d/47e3641c/0c29398d/dde2e243
  (wall_s-only diffs); third pair identical (adc655fd/b42802ce
  wall-only diff), legal 97 == 97 clean, ttOverwrites 1,695,484.
- k327 gate raw shas 7fb5cf80 x2 / 1e6e9604 x2 (wall_s-only diffs);
  third pair identical (4e920a49/084a9fe3 wall-only diff), legal
  85 == 85 clean, ttOverwrites 5,200. Note: the first third-pair
  launch for k327 carried a stale --legal=97 (kit-sed error, caught
  by third_impl's fail-closed legal re-derivation, GATE_FAIL
  derived=85 declared=97, zero search consumed); relaunched with the
  correct legal=85, results above. Fail-closed behavior confirmed in
  practice.
- k328 gate raw shas d918cfd9/6f5948dd/1997a72c/1af27b13
  (wall_s-only diffs); third pair identical (30976168/4a537810
  wall-only diff), legal 85 == 85 clean, ttOverwrites 4,276,056.
- Input csv shas: k322 a39fb2b2, k323 dd0cb31b, k324 c0c62933,
  k325 7bb4ffb9, k326 27cb142c, k327 00d6e5f3, k328 51e37c90
  (64-hex in the experiment kit inputs).

Two independent implementations (pinned gate + third_impl.js) agree
on all three rows. All rows adoption-pending; no verdict adopted, no
class status flipped, WIN/LOSS rows not consumed. Serving class 16930
for all three; class 16930 remains UNKNOWN pending the chain owner.

## Hypothetical chain extension pins (owner-pending)

Appending the published k315..k321 rows + this session's rows to the
canonical k314-end chain under the published serialization rule
(hypothetical until the chain owner adopts; k33 precedent):

- k319-end **e9fa61c05ca5a979b3ca54c110c0106658482d5ab6cf4f63c1c6cd22b150e42c**
  (7,227 rows) reproduced independently on this host from the k314-end
  base + the five published k315..k319 rows (pin MATCH vs the 53rd
  publication) - serialization re-verified,
- k321-end add58a04708f8cc1780deada2e9ca38c384f620778d20b68237a5b3283fa2cb6
  (7,229 rows; k315..k321),
- **k322-end 982cb776c19ca10eb37ce4084bcfca41917f161a24775ca8c3d25bb22d767c3b**
  (7,230 rows; k315..k322, this session's LOSS row included),
- **k323-end 05e8a60e2eb7c8f0b29eaf48442ce9c349cc5b45700f77f0cd64fc17b64fe153**
  (7,231 rows; k315..k323),
- **k324-end de5d2f952d912a589678c4653220e0db7a55f5c3cdba50b9f7c573a931a42f24**
  (7,232 rows; k315..k324),
- **k325-end 50a6a1c86978ea017c4640e756cef56d3474517c35c4e2bae08e44dcb22457b2**
  (7,233 rows; k315..k325),
- **k326-end f8a7cdc53da84aa050b38e9e017b40d06fc66ec0aa92267bc7e32cbc78fc3217**
  (7,234 rows; k315..k326),
- **k327-end b56566986f639997b740003e7977450769919ab61dc676f04cb5d3cd7e4b99d9**
  (7,235 rows; k315..k327),
- **k328-end 15544ea90343d7f615c9b5b8ec44c8d0826c56ea3ef222f74330b135fecd1814**
  (7,236 rows; k315..k328).

Chain rows appended this session (all adoption-pending):

```
s5verdict,1155173304688967680,272,5,2,12418337   (k322, gate-node count)
s5verdict,1152922604386910208,272,5,1,10145248   (k323, gate-node count)
s5verdict,1152921505412153344,272,5,2,4406725    (k324, gate-node count)
s5verdict,1152921504875544576,272,5,2,6473439    (k325, gate-node count)
s5verdict,1152921504875282560,272,5,2,5055468    (k326, gate-node count)
s5verdict,1152921504875282496,272,5,2,2130891    (k327, gate-node count)
s5verdict,1152921504875413504,272,5,2,7330010    (k328, gate-node count)
```

## Next worklist entries (probe_order 15.., class 16930, unmeasured)

k329 1152921504875282448:272 legal 90 (s5 560873), k330
1152921504875315200:272 legal 97 (s5 560908).

## Status guards

11x11 empty board: **UNKNOWN**. All measurements are
adoption-pending scratch rows only. Refresh outputs are read-only
planning artifacts. No verdict adopted, no class flipped, no board
outcome claimed by this log.