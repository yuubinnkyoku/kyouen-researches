# Declaration: n11 k07 958080 15M canonical adoption (single-owner, publish-then-execute)

Single-owner declaration by the long-term 11x11 lane.  Published
BEFORE the fresh maker / battery runs of this Part.  Any parallel
lane must not run the k07 adoption until this Part's completion log
appears.

## Scope

Canonical adoption of the k07 958080 15M WIN row: k07
`1152921508919640064:68719476736` (s5 index 958080, serving class
34269, legal 76, WIN(1) nodes 4,701,704 = 31.3% of the 15M budget)
- 3-implementation agreement published at the k07 WIN pillars
kits (commit `84838311`: C++ scrutiny gate GATE-PASS
`76,15000000,1,4701704` with anchors 3/3 and tamper battery 5/5,
third_impl `08ea958f` CORROBORATION-PASS result 1, nodes 5,427,297,
expansions 3,063,352, x2 identical; replica 15M cold pair
node-identical at the reescalation kit `fe663686`).  The canonical
head of record advances from BASE `30c2e418...` (6,914 rows WIN 232
/ LOSS 6,682, the k06 957713 15M head) by exactly this 1 row.
Declaration HEAD pin: `51134e4fca4959bce8cb8d206d3ba2218a755954`.

## Pre-registered values (fail-closed gates of this Part)

- Expected increment (1 data row, k07 WIN(1) nodes 4,701,704;
  header per the published maker template) sha256
  `5f383214e4137f72e3dde92d961673ea7c1196e47af492e6c234c9acdfe4957a`.
- Expected merged cache `merged-exact-s5-chain-plus-k07-958080-15m-20261129.cache`
  (6,915 rows WIN 233 / LOSS 6,682, 289,843 bytes) sha256
  `5a4234a1a42f1d364100a6e50b38dca9908657d568fc9b7b5fdf214883bb4396`
  (independently pre-registered by the SCEN scratch merger run in
  the published pre-measurement log commit `51134e4f`).
- Expected adoption-manifest.json sha256
  `1e6966a6fa54bae3d3150191a2708bfd6a65cde1405540b0b4a41350df7ac3d6`;
  expected merge-audit-run{1,2,3}.json sha256 (x3 identical)
  `6d6957451c4a20bc38d9d4c56d8ba00c275d880dea1ff26c0f9ab90acff390a2`.
- G1 live re-run of the published gate_runner.sh on a scratch kit
  copy at the 15M budget MUST print
  `k07 GATE-PASS 76,15000000,1,4701704` with live raw ==
  published raw on the replay quad.
- G2 replica/gate/third-impl re-parse pins: replica quad
  `76,15000000,1,4701704` key `1152921508919640064:68719476736`;
  third-impl result 1, nodes 5,427,297, expansions 3,063,352,
  legal 76 == 76, `clean`, cross-checked against the published
  pillars-summary.json.
- G3 freshness: the k07 key is ABSENT from BASE `30c2e418...`;
  G4 quarantine-free + canonical-safe.
- G6 merger x3 byte-identical, merged shape exactly
  6,915 / 233 / 6,682.
- Battery (`battery_k07.py`, mechanical adaptation of the published
  k06 battery): no-repin 3/3 (N1 replica raw, N2 gate raw, N3 ti
  raw) + repinned 5/5 (T1 replica pair, T2 ti pair, T3 live gate,
  T4 synthetic quarantine entry, T5 freshness vs BASE) all
  FAIL-CLOSED at the maker's gates, plus a clean control PASS with
  kitout byte-identical to the canonical kitout.

## Pre-declaration scratch (disclosed)

- Repo-style tree rebuilt from published pins, all sha-verified
  (graph `54f9c364`, update8 `b658290a`, Board `954d3a10`, policy
  `78655e94`, quarantine `81d23160`, merger `90711961`, BASE cache
  `30c2e418`, gate source pins `9193f5b6`/`5976935d`/`2e36d694`
  from commit `154f3b7a`); gate binary rebuilt from the pinned
  source with zig 0.13.0 (tarball sha `d45312e6...`)
  `zig c++ -std=c++20 -O2`, binary sha `3e550e60...`
  (host-dependent bookkeeping), anchor-at2m re-run node-exact
  against the published anchor raw.
- Maker `make_adoption_k07_958080.py` (mechanical adaptation of
  the published k06 maker `86893d7e`): 2 sequential fresh runs,
  both MAKER-PASS with byte-identical kitout; increment
  `5f383214`, merged `5a4234a1`, manifest `1e6966a6`, merge
  audits x3 `6d695745`.
- Battery `battery_k07.py`: 1 full fresh ALL run - 8/8 fail-closed
  + clean control PASS kitout byte-identical.
- Owner-status + SCEN scratch flip-census pre-measurement at head
  `30c2e418` published as commit `51134e4f`: k07 owners 34255 and
  34266 both unknown at BASE (naive 2-flip prediction [34255,
  34266], zero ladder churn in the SCEN scratch), serving class
  34269 excluded_now with ladder unknown_now 2 -> 1 expected.
  These are naive pre-registered predictions; the follow-up
  flip-census reaudit Part measures the values of record.

## Claim status / status guard

NO verdict consumed. Adoption of a solver-trusted S5 WIN row is
chain bookkeeping. The standard 11x11 empty board: UNKNOWN. All 19
central-reply roots: UNKNOWN. Two-stone root {60,27}: UNKNOWN.
Third-move pair {100,108}: UNKNOWN. Every closure class (34269,
34255, 34266, 34207, 34912, 721 included): UNKNOWN. Nodes and
wall_s are bookkeeping, never verdicts. This lane runs without
access to the user's computer (scheduled task); publication is via
the GitHub API only.
