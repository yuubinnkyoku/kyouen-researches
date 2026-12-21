# n11 1016 stage-1 census independent re-derivation kit (1955z, 2026-12-09)

Second-host, non-mount, row-level independent re-derivation of the full
stage-1 census chain for the 1016 queue-drain stage:

- 1445Z baseline (raw done-marker snapshot + ledger + class planner),
- 1815Z mid-state (5746 closeout + 1016 midlane r2176-r2181),
- 1850Z closeout post-state (1016 55/55 measured; r2182 escalated:
  gate 30M LOSS(2) @ 26,230,967 node-exact 4/4, third INDET @30M),

from 32 sha-pinned public inputs only. The parser
(`scripts/stage1_rederive.py`, pure Python 3, deterministic, no network,
no worklist, no mount state) runs 159 machine checks: **BAD=0**, and two
consecutive runs are byte-identical (`verify/determinism-check.txt`).

## Result (independently derived; 12/12 vs the pre-registered expectations)

| metric | baseline 1445Z | mid 1815Z | stage-1 1850Z |
|---|---|---|---|
| raw gate rows | 2163 | 2202 | 2241 |
| raw third rows | 2028 | 2069 | 2108 |
| ledger-only rows | 677 | 674 | 674 |
| measured rows (union) | 2840 | 2876 | 2915 |
| measured keys | 2645 | 2681 | 2720 |
| row-secured classes | 50 | 51 | 52 |
| key-secured classes | 50 | 51 | 52 |
| closed dup groups | 49 | 49 | 49 |
| dup groups (worklist) | 3597 | 3597 | 3597 |
| class 5746 measured rows | 28 | 58 | 58 |
| class 1016 measured rows | 10 | 16 | 55 |

- stage-1 row vs `queue-drain-expectations.csv` (pin `b2ef2ef8`,
  pre-registered at 1810Z BEFORE any stage-1 measurement): **12/12 equal**
  (rows_total 55, rows_measured_before 16, new_raw_rows 39,
  new_measured_keys 39, and the eight after-columns).
- mid-state vs `delta-summary.csv` (1815Z kit): **13/13 metrics equal**;
  the 1815Z baseline row of the expectations CSV also equals the derived
  mid-state.
- r2182: gate pin `2 26230967 30000000` REPRODUCED node-exactly (4/4 @30M);
  third form pin `0 30000001 30000000 indef` REPRODUCED (form-level, as
  pinned). 54/55 two-impl row-closed; r2182 is two-impl-open
  (gate-decided / third-INDEF), consistent with LANE1016_DONE and with 32
  precedent rows sharing the same FINAL profile (indet-third-precedent).

## Positioning vs the neighboring kits

- 1850Z closeout kit (1bca2b2c + C2-C6): mount-side closeout + preverify;
  consumes the non-public worklist.
- SHV kit 1940z (e1fe1c34): provenance audit of the 1850Z kit files
  (SHV_OK=89; F1-F3/N1, all provenance-level); its C-block verified the
  stage-1 arithmetic at headline level.
- 1935Z kit (98d8adb6): second-host RE-EXECUTION of the 1815Z delta census
  scripts (mount scripts), byte-identical outputs.
- 1950z kit (52addbe1): second-host re-execution of the four 1810Z
  queue-drain scripts, byte-identical outputs.
- THIS kit: neither a re-execution nor a provenance audit. A newly written
  parser re-derives every row-level count from pinned public inputs and
  cross-checks the published expectations. No non-public input is consumed.

## Method (report blocks; see output/report.txt)

- **S0/S0b** - all 32 input sha256 pins (plus the two SHV-F1 content+LF
  manifest-form pins for `raw-k18cal.txt` / `assemble-run1.txt`); the ten
  census files are additionally cross-checked against the 1445Z kit's own
  internal MANIFEST.
- **B** - 1445Z baseline from the snapshot parts + ledger + planner + gain
  report + closed-groups: 59 DIR sections; gate headers 2195 / unique rows
  2163; third headers 2047 / unique rows 2028; 11 csv-form gate markers;
  INDET-third partition 56 + 1972 = 2028 (census any-INDET semantics) and
  canonical 37 final-INDET + 19 superseded; ledger 1259 rows (1089
  distinct keys; matching by row id / probe_order); raw-and-ledger 582;
  ledger-only 677; union 2840; planner 789 classes, row-secured 50 =
  key-secured 50; closed groups 49 (48 node-exact + 1 verdict-only);
  dup groups 3597 (public constant).
- **T** - 1850Z closeout transcripts: gate transcript 896 lines (54 rows
  4/4 node-exact @15M; r2182 15M 4/4 INDET + 30M 4/4 node-exact LOSS
  @26,230,967); third transcript 110 lines (54 rows pair-identical A==B;
  r2182 INDET runlimit:cap at both caps); k18cal gate/third pins; results
  CSV cross-checked 54/54 on gate, third, key and legal; preverify OK=195/0;
  v2 OK=525/0; assemble 55 measured / two-impl 54 agree / dupkey intra 0 /
  cross-vs-rows-1..2165 = 0; lane log DONE with 55 distinct START rows;
  hashes-manifest 451 entries (SHV F2) incl. the worklist pin 202992f5...;
  closeout snapshot 677 entries / 110 .done; r2182 prediction pins
  REPRODUCED.
- **D** - 5746 delta: 25 pre-state gate rows match the snapshot 25/25; 24
  pre-state thirds match 24/24; 33 new gate rows (r5415-r5447); 34 new
  thirds (r5414-r5447); 6 anchors key+verdict MATCH vs ledger rows
  r140/r178/r360/r487/r491/r384; 5746-keys intersect ledger-keys = 6
  (exactly the anchors); new keys 30 (58 - 25 pre-state - 3
  ledger-measured anchor keys); ledger-only 677 - 3 = 674; 5746-keys
  intersect 1016-keys = 0.
- **E** - 1016 delta: 10 pre-state gate rows match 10/10; 9 pre-state
  thirds match 9/9; r2175 gate pre-state / third new (@2,936,119); midlane
  r2176-r2181 (6) and fresh r2182-r2220 (39) snapshot-absent; 13 S8
  obligations over 12 distinct 1016 rows (r2198 doubled), 13/13 partners
  UNMEASURED (snapshot-absent, not 5746 rows); 1016-keys intersect
  ledger-keys = 0; intersect 5746-keys = 0; intersect closed-group keys =
  0; fresh 39 keys disjoint from all public key sets.
- **C** - stage-1 arithmetic: gate 2163+33+45 = 2241; third 2028+34+46 =
  2108 (the 46 already includes r2175 and the midlane); ledger-only 674;
  union 2915; keys 2645+30+6+39 = 2720; row-secured 50+1(5746)+1(1016) =
  52; key-secured 52 (invariant); closed groups 49 unchanged (13 forward
  pairs have UNMEASURED partners, so 0 closures); mid-state
  2202/2069/674/2876/2681/51/51/49.
- **X** - cross-checks: 12/12 vs the stage-1 expectations row; baseline row
  equal; delta-summary 13/13; delta-census-report headlines; closeout
  queue delta (1016 head 45->39, 5746 left 58/58); partner-recheck P7a/P5c
  and indet-third-precedent I1-I3 agreements.

## Disclosed dependencies (not re-derived here)

1. Baseline measured keys 2,645 is a worklist-derived PUBLIC CONSTANT
   (`key-secured-gain.txt`, 1445Z kit). The key set itself is non-public.
   The +30 / +6 / +39 key deltas are derived here from public key sets;
   their disjointness from the non-public 2,645 additionally rests on:
2. the 13-pair map completeness claim for the 1016 keys (1435Z kit
   `dup-partner-predictions-1016.txt`, sha-verified by the SHV kit; all 13
   partners UNMEASURED, machine-checked here against the snapshot), and
3. the 1815Z / 1935Z kits' verification that the midlane 6 keys were new.
4. r2182's third pin is form-level only (INDET markers carry no per-run
   node signature beyond the cap-exhaustion convention); the gate pin is
   node-level and IS reproduced.

## Findings (provenance-level; no verdict impact)

- **F1** - the snapshot re-lists 32 gate / 19 third rows (older INDEF
  marker + newer decisive re-measurement, e.g. r985: 15M INDEF then a
  100M battery decisive csv marker). Canonical supersession yields 0 true
  conflicts. The census partition (1972 pair-identical + 56 INDET) uses
  any-INDET semantics; the canonical split is 1991 decisive / 37
  final-INDET / 19 superseded (matches indet-third-precedent I2/I3).
- **F2** - indet-third-precedent I8 reports gate "any=24 / final=16"; the
  canonical count here is final=5 (rows 735, 750, 1079, 1112, 1119). The
  difference is exactly the 11 csv-superseded gate rows, which the
  precedent's gate supersession rule did not count as superseded. The
  precedent's conclusion (INDET third does not block row/key securing) is
  unaffected.
- **F3** - rows 735, 750, 1079 have canonical-INDEF gates but ledger
  verdicts (s5-cache lineage); both count as measured per the census;
  decisive-gate agreement over the 582 shared rows is 0 conflicts.
  Disclosed, not an error.

## Inputs (32 public blobs; S0 verifies every pin)

| file (relative to the input dir) | sha256 | published in |
|---|---|---|
| `census1445z/raw-done-snapshot.txt.part1of5` | `5af294aee9afb3d28e67929ba2f69536e379c134951a8c681240dd81674b7fed` | 1445Z census kit (d2d2b3b0) |
| `census1445z/raw-done-snapshot.txt.part2of5` | `88d264198449c17d38f8e8dd28124b8456de0bd76c5ef76e81a52d7531b967b2` | 1445Z census kit (d2d2b3b0) |
| `census1445z/raw-done-snapshot.txt.part3of5` | `a5e19aab604ec70f8f5c7e1e0dfb85b3379f9b6a5d2b93c1d9072d426000ee83` | 1445Z census kit (d2d2b3b0) |
| `census1445z/raw-done-snapshot.txt.part4of5` | `1872ababeebe4c22f8f6252f61c130ee5ab8529ce3552fa15aa30af8d93fec1a` | 1445Z census kit (d2d2b3b0) |
| `census1445z/raw-done-snapshot.txt.part5of5` | `335a42602f13fecb2d274f693a44a3e1606c887dfea483a29fc4a97224c0d6d1` | 1445Z census kit (d2d2b3b0) |
| `census1445z/class-planner.csv` | `6c7af2a863ab011987516992612e9442d36c351117a844e9ffbf85f5ab4106c0` | 1445Z census kit (d2d2b3b0) |
| `census1445z/closed-groups.csv` | `37d6af258c709539e600e4c12ced00a71928bd42bab2c423728973b7c2d6d322` | 1445Z census kit (d2d2b3b0) |
| `census1445z/closeout-queue.csv` | `1982784b879686007cd690be3b4509d6cfb0693ab50bbecc9c8e0d9f2d42f324` | 1445Z census kit (d2d2b3b0) |
| `census1445z/key-secured-gain.txt` | `c37916f9cdfc3ff6248983ff6ed009b673b0a19927a1c71cd95278722c327bbf` | 1445Z census kit (d2d2b3b0) |
| `census1445z/ledger-v2-report.txt` | `7e920e3aaf3d4acd57d607132e37457af66e411f165059f124e8dcb9e032319a` | 1445Z census kit (d2d2b3b0) |
| `census1445z/MANIFEST-sha256` | `9059b3e5f7482a79e9b815f7706192ab85a8eb3cdae9edb60d7d9246a339774a` | 1445Z census kit (d2d2b3b0) |
| `ledger-measured-rows.csv.part1of2` | `d0d611de2b1730e43bfa42ba48d115921d0af3bd18172faace6e33f1cc4bc596` | 20261207 ledger kit (0b45c708) |
| `ledger-measured-rows.csv.part2of2` | `26ea737bdef5ab671c5d39c5ef56dcc9e25c724ce8e25a2f0596ce3ca7521add` | 20261207 ledger kit (0b45c708) |
| `results-gate-5746.csv` | `270dcd263f00ec1d2b741504dc8fb801f71b28b7a9d3db252c29692f837be95d` | 5746 closeout kit (575aa542) |
| `results-gate-1016.csv` | `6b871b592c97d5794562d72650c6d6639e9b81c1b6ab4197ab8e18f0696ba783` | 1850Z closeout kit (1bca2b2c) |
| `raw-gate-passes.txt` | `51a71d414f92823c8b89dd8d0f3b927d2a9b1836f4246a0ff83ac90a232662be` | 1850Z closeout kit (1bca2b2c) |
| `raw-third.txt` | `5a047c3abe9c88318baf1d1d6272d2362f455829287fe2b0d56bc1b8b8eeaab2` | 1850Z closeout kit (1bca2b2c) |
| `raw-k18cal.txt` | `1f58fd0a16cba29ad1fe13502c75119414790c1be4df776b72e15becf4645f86` | 1850Z closeout kit (1bca2b2c); public blob, no trailing LF; manifest pin = content+LF (SHV F1) |
| `preverify-run1.txt` | `1aad29ae09afabef52696696963370b624d01fb41a77f6d644a07f83e107c8bf` | 1850Z closeout kit (1bca2b2c) |
| `v2-run1.txt` | `b2005405141f0f81510f8132d9a6dd5d6cba79f698ed2e8e175e7889e31cb284` | 1850Z closeout kit (1bca2b2c) |
| `assemble-run1.txt` | `6cc30cda1cc0453bfbd12ff0467d4972c1117ea64bab40431b1133d0cb12dcfb` | 1850Z closeout kit (1bca2b2c); public blob, no trailing LF; manifest pin = content+LF (SHV F1) |
| `lane1016.log` | `5b91c620c7be7fcf815a22d8ff4f990ed5f5f61b9c2cdc7c27d79409cbd6749e` | 1850Z closeout kit (1bca2b2c) |
| `snapshot.txt` | `4d7bd4aac0285d59dde71d88cbbb831f4a2274d605d2c07379d9f97db0518c4d` | 1850Z closeout kit (1bca2b2c) |
| `hashes-manifest.txt` | `2dd48d2bbdd3db2facc8f61ccdd890f82d1160446336a8ca75d358a7f5899a0e` | 1850Z closeout kit (1bca2b2c) |
| `MANIFEST-sha256-closeout` | `f8aa308a9d41b4a71cfd1c601857bb3b1dbe2ce0b16f13b3c34c6693c912e289` | 1850Z closeout kit (1bca2b2c) |
| `queue-drain-expectations.csv` | `b2ef2ef8cda16ff2769d198f200618d7bf4e41eada020372cc4625c0b93f0179` | 1810Z queue-drain kit (b1818757; stage-1 row pre-registered BEFORE measurement) |
| `r2182-remeasure-prediction.txt` | `1d2bc60f4e5b2d60cd8c649d7ee5a8e8621bc7d77d245eeeebf82e92014dd58e` | 1810Z queue-drain kit (b1818757; pinned BEFORE re-measurement) |
| `partner-recheck.txt` | `e57a9c6fb41801e0254fdb384910d98a53fd2e02dd5e6b93e8fc2fb7653cb509` | 1810Z queue-drain kit (b1818757) |
| `indet-third-precedent.txt` | `9034647f38ca1b9b3e043ad48b769a6cf243efce4ba44c15946767e2b7831832` | 1810Z kit ADDENDUM (3ebbd426) |
| `delta-summary.csv` | `cd2d43489f5a6af2c42db93e8fcbacd371cca7fe6d89f7bf5ac053127f2e6c72` | 1815Z delta kit (c8876500) |
| `delta-census-report.txt` | `9f12faab374fca78b861d381637c43de5cc0e4a4605bae413c2dac400876de43` | 1815Z delta kit (c8876500) |
| `closeout-queue-delta.csv` | `c89d551f0ba36bc3725758dfda054086e58d5ac55fb6a901005936a49fe36b4d` | 1815Z delta kit (c8876500) |
Special forms (SHV F1): `raw-k18cal.txt` public blob `1f58fd0a16cba29ad1fe13502c75119414790c1be4df776b72e15becf4645f86`
(no trailing LF); 1850Z closeout MANIFEST pin = content+LF = `68eb325939b5d15e4b6aa778e9e611d36e3c48f2658c0b46cbdd8cce6d474731`.
`assemble-run1.txt` public blob `6cc30cda1cc0453bfbd12ff0467d4972c1117ea64bab40431b1133d0cb12dcfb` (no trailing LF);
MANIFEST pin = content+LF = `506cc4c6ba5dae41d152105feaddedfd766010667ff7b14e06e342dcb46715d6`.

## Reproduce

Assemble the 32 inputs above into a directory (paths relative to it as in
the table), then:

    python3 scripts/stage1_rederive.py --input <inputdir> --output <outdir>

Expect exit 0 and a last report line
`STAGE1_REDERIVE_OK=159 STAGE1_REDERIVE_BAD=0`. Runtime is a few seconds;
no network, no worklist, no mount state.

## Epistemic status

11x11 empty board: UNKNOWN. 19 roots, the two-stone root {60,27}, and all
closure classes: unresolved. No verdict is consumed anywhere in this kit;
WIN/LOSS adjudication is chain-owner only; every row remains
adoption-pending scratch; nodes are df-pn bookkeeping, not game-theoretic
depth. check.py / build.py not run (no repo checkout; standing convention
disclosure).
