# Completion: n11 k07 958080 15M canonical adoption COMPLETE

Declared single-owner publish-then-execute at `02068ad7`
(kit DECLARATION
research/experiments/n11-k07-958080-15m-adoption-20261129/DECLARATION.md,
HEAD pin `51134e4f`; a copy is published as
research/log/2026-11-29-n11-k07-958080-15m-adoption-declaration.md).
Kit published at `4a56c4ea`
(research/experiments/n11-k07-958080-15m-adoption-20261129/, 12
files) and fetch-back verified 12/12 byte-identical, including the
merged head cache at full length 289,843 bytes (sha256
`5a4234a1...`, cmp vs the local kit tree).

No parallel-lane commit landed between the declaration push and
the kit push (HEAD moved only by this lane's own declaration
commit `02068ad7`).

## Result

- **New canonical head of record:
  `merged-exact-s5-chain-plus-k07-958080-15m-20261129.cache`
  sha256 `5a4234a1a42f1d364100a6e50b38dca9908657d568fc9b7b5fdf214883bb4396`,
  6,915 rows WIN 233 / LOSS 6,682** (pre-registered shape exact;
  the merged sha was independently pre-registered by the SCEN
  scratch merger run in the published premeasure log `51134e4f`).
  BASE `30c2e418` (6,914/232/6,682) + increment `5f383214`
  (1 fresh WIN row: k07 `1152921508919640064:68719476736`, s5
  958080, serving class 34269, nodes 4,701,704 bookkeeping).
- Maker `make_adoption_k07_958080.py` (mechanical adaptation of
  the published k06 957713 maker `86893d7e` (kit `bba7f133`);
  inherited disclosed adaptation: the k07 reescalation kit
  MANIFEST's annotated runner-jsreplay.js line is handled by an
  annotation-strip that still requires the pinned file locally at
  sha `84585617`).  All gates PASS fresh post-declaration: G0
  pins (merger `90711961`, policy `78655e94`, quarantine
  `81d23160`, base `30c2e418`, gate source `9193f5b6`+`5976935d`+
  `2e36d694`), G1 live gate re-run GATE-PASS `76,15000000,1,4701704`
  (live raw == published raw; gate binary rebuilt from the pinned
  source at commit `154f3b7a` with zig 0.13.0 `d45312e6`,
  `zig c++ -std=c++20 -O2`, host-dependent sha `3e550e60`;
  anchor-at2m re-run node-exact vs the published anchor raw), G2
  pillar re-parse (replica pair node-identical quad
  `76,15000000,1,4701704`; gate pair identical; third-impl pair
  identical, result 1, expansions 3,063,352, nodes 5,427,297,
  legal 76/76, clean, pillars-summary cross-check PASS), G3
  freshness (absent from BASE), G4 quarantine-free +
  canonical-safe, G5 increment, G6 merger x3 byte-identical
  (audit `6d695745` x3).  Maker x2 runs: kitout byte-identical
  (MAKER-PASS JSON outputs byte-identical `cd7a1230...` both
  runs; pre-declaration scratch runs reproduced the same
  increment/merged/manifest/audit shas).
- Tamper battery 8/8 fail-closed + clean control re-PASS
  byte-identical (no-repin N1-N3 3/3 + repinned T1-T5 5/5;
  scripts/tamper-battery-stdout.log, one fresh ALL run; the
  pre-declaration scratch battery also passed 8/8, disclosed in
  the declaration).  All tampering in scratch copies.

## Owner-union / next

- Owner union k07 = [34255, 34266, 34269] INHERITED from the
  published reescalation batch-summary `d61754cd` (graph-invariant,
  NOT recomputed); it agrees with the class-dump of the published
  premeasure `51134e4f` (measured FRESH at head `30c2e418`, as the
  k07 reescalation kit's standing disclosure requires after the
  k06 reaudit ladder churn).  Measured at BASE: classes 34255 and
  34266 both unknown (cost 96/108, both outside the ladder),
  serving class 34269 excluded_now, ladder rank 1, unknown_now
  [958080, 958143].  **Naive flip prediction pre-registered:
  exactly 2 flips [34255, 34266] unknown -> excluded_now, ladder
  stay 797 rows, serving unknown_now 2 -> 1, ZERO entry/exit and
  ZERO rank churn (SCEN scratch measured census 34,336 -> 34,334
  unknown / 184 -> 186 excluded_now, worklist 64,241 -> 64,240,
  joint greedy 43,176 -> 43,175, per-root re-routes roots 2/12/24)
  - to be confirmed by the follow-up flip-census reaudit Part**
  (template = the k06 reaudit kit `a6730f67`; shared-owner
  pre-exclusion caveat applies).
- After the reaudit: k08 (958143) remains parked (15M under a
  fresh declaration, WIN-stop order; naive potential 0-flip).
  A k08 WIN adoption would take the serving class 34269 to
  unknown_now 0 and EXIT the closure ladder, making the 25th
  fresh closure-ladder-top selection due.

## Claim status / status guard

NO verdict consumed. Adoption of a solver-trusted S5 WIN row is
chain bookkeeping. The standard 11x11 empty board: UNKNOWN. All
19 central-reply roots: UNKNOWN. Two-stone root {60,27}: UNKNOWN.
Third-move pair {100,108}: UNKNOWN. Every closure class (34269,
34255, 34266, 34207, 34912, 721 included): UNKNOWN. Nodes,
expansions and wall_s are bookkeeping, never verdicts. This lane
runs without access to the user's computer (scheduled task);
publication is via the GitHub API only.
