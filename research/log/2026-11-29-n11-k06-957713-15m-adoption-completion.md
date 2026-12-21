# Completion: n11 k06 957713 15M canonical adoption COMPLETE

Declared single-owner publish-then-execute at `babe9e73`
(kit DECLARATION
research/experiments/n11-k06-957713-15m-adoption-20261129/DECLARATION.md,
HEAD pin `14770743`; a copy is published as
research/log/2026-11-29-n11-k06-957713-15m-adoption-declaration.md).
Kit published at `bba7f133`
(research/experiments/n11-k06-957713-15m-adoption-20261129/, 12
files) and fetch-back verified 12/12 byte-identical, including the
merged head cache at full length 289,789 bytes (sha256
`30c2e418...`, cmp vs the local kit tree).

Disclosed: one path-independent parallel-lane commit (`ce6c6b00`,
ag2q even-characteristic cone determinacy declaration, disjoint
paths) landed between the declaration push and the kit push; no
conflict, the kit paths were untouched.

## Result

- **New canonical head of record:
  `merged-exact-s5-chain-plus-k06-957713-15m-20261129.cache`
  sha256 `30c2e41864c071739938a4cfca97d77924b08fb4b1a60cb371e645580d08e117`,
  6,914 rows WIN 232 / LOSS 6,682** (pre-registered shape exact).
  BASE `dadd3d4d` (6,913/231/6,682) + increment
  `d11cbfdd` (1 fresh WIN row: k06
  `1152921504624676864:68719476736`, s5 957713, serving class
  34269, nodes 2,530,544 bookkeeping).
- Maker `make_adoption_k06_957713.py` (mechanical adaptation of
  the published k05 956329 maker lineage (kit `cb5e9ed`);
  inherited disclosed adaptation: the k06 reescalation kit
  MANIFEST's annotated runner-jsreplay.js line is handled by an
  annotation-strip that still requires the pinned file locally at
  sha `84585617`).  All gates PASS fresh post-declaration: G0
  pins (merger `90711961`, policy `78655e94`, quarantine
  `81d23160`, base `dadd3d4d`, gate source `9193f5b6`+`5976935d`+
  `2e36d694`), G1 live gate re-run GATE-PASS `88,15000000,1,2530544`
  (live raw == published raw), G2 pillar re-parse (replica pair /
  gate pair / third-impl pair identical, result 1, expansions
  1,605,193, nodes 2,921,465), G3 freshness (absent from BASE), G4
  quarantine-free + canonical-safe, G5 increment, G6 merger x3
  byte-identical (audit `716f82e4` x3).  Maker x2 runs: kitout
  byte-identical (MAKER-PASS JSON outputs byte-identical
  `28767dd3...` both runs; pre-declaration scratch run reproduced
  the same increment/merged shas).
- Tamper battery 8/8 fail-closed + clean control re-PASS
  byte-identical (no-repin 3/3 + repinned T1-T5 5/5;
  scripts/tamper-battery-stdout.log; the pre-declaration scratch
  battery also passed 8/8, disclosed in the declaration).  All
  tampering in scratch copies.

## Owner-union / next

- Owner union k06 = [34207, 34269, 34912] INHERITED from the
  published reescalation batch-summary `73db6662` (graph-invariant,
  NOT recomputed).  Published premeasure `192331f3`: class 34207
  unknown, class 34912 pre-excluded, serving class 34269
  excluded_now, ladder rank 1, unknown_now 4 -> 3 expected.
  **Naive flip prediction pre-registered: exactly 1 flip [34207]
  unknown -> excluded_now, ladder stay, NO class exit** - to be
  measured by the follow-up flip-census reaudit (BASE `dadd3d4d`
  -> SCEN `30c2e418`; template = the k05 reaudit kit `89a49cbb`).
- After the reaudit: k07 (958080, naive 2-flips [34255, 34266]) /
  k08 (958143, potential 0-flip) remain parked (15M under a fresh
  declaration, WIN-stop order k07 -> k08).
- Claim status: adoption bookkeeping only; NO verdict consumed.
  **The standard 11x11 empty board, all 19 central-reply roots,
  the two-stone root {60,27}, the third-move pair {100,108} and
  every closure class (including 34269, 34207, 34912) remain
  UNKNOWN.**  Nodes and expansions are bookkeeping, never
  verdicts.
