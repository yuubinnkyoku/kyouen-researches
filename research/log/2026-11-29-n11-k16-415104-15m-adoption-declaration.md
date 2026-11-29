# Declaration: n11 k16 415104 15M canonical LOSS-row adoption (2026-11-29)

Single-owner publish-then-execute.  HEAD pin at declaration: the k16
415104 LOSS-row adoption premeasure (script + log, commits `9990afa6`
and `528a851e`; the premeasure log was pushed with a placeholder
content and corrected in follow-up commit `528a851e` - disclosed;
k16 415104 15M reescalation kit `200dca81`, declaration `0091970d`,
completion log `ab968ec1`; k15 415103 15M adoption kit, reaudit kit
`n11-k15-415103-15m-adoption-reaudit-20261129`).

## What is adopted

Exactly ONE row: k16 `1152921504640402465:0` (s5 index 415104,
legal 85, serving class 12264), LOSS(2) nodes 3,816,042 = 25.4% of
the 15M budget - the EIGHTH worklist-head LOSS row of the k01-k16
chain (WIN-stop did NOT fire; WIN-specific mechanism).  Sources of
record, all published and re-verified live by the maker against
published bytes:

- k16 15M reescalation kit `200dca81`: fresh C++ scrutiny-gate cold
  pair node-identical LOSS(2) nodes 3,816,042; the kit's
  raws-at15m pair is byte-identical to the gate fresh pair
  (`63b0b011`, single df-pn implementation, disclosed); batch-summary
  cross-check (G2b); scratch-disclosed-pair check (G2c, DISCLOSED
  ADAPTATION: p1 sha `63b0b011` byte-identical to the fresh p1 raw,
  p2 sha `38029b31` node-level identical to p1 with ONLY the
  disclosed wall_s bookkeeping field differing, exactly 8/7 - the
  k16 scratch pair crossed a wall_s second boundary, disclosed in the
  k16 reescalation declaration BEFORE the fresh runs; the k15
  adoption's G2c was full byte-identity, and that stronger form is
  NOT weakened for any verdict-bearing field here: every field
  except wall_s must match byte-level semantics, fail-closed).
- Independent second implementation: the published canonical
  third_impl.js `08ea958f` (republished in the kit scripts/), fresh
  pair LOSS(2) nodes 4,434,972 / expansions 2,422,178 /
  ttOverwrites 522,118 / quads 95,670, pair identical on all
  node-level fields, legalDerived 85 == legalIn (G2d).  The
  jsreplay replica runner `84585617` is NOT republished in main
  and not reconstructible in this environment; node-exact
  jsreplay agreement is NOT available for k16 (amendment, kit
  `200dca81`; supersede if a later lane republishes the runner).
- G1 live gate re-run expected `85,15000000,2,3816042` (gate
  sources pinned at commit `154f3b7a`, rebuilt with zig 0.13.0
  tarball `d45312e6` via `zig c++ -std=c++20 -O2`; host binary sha
  `50bad3e3` bookkeeping).  HOST-RESET DISCLOSURE: this lane's
  execution environment was reset mid-session; every input of this
  Part (BASE head cache, reescalation kit bytes, gate sources,
  policy, quarantine, calibration caches) was re-fetched from
  published main bytes and sha-verified from scratch, the gate
  binary was rebuilt from the pinned sources, and the rebuilt
  binary was calibrated against the published k15 kit raw
  `e12483ed` - node-field-exact (legal 78, budget 15000000, result 2,
  nodes 2042919, key identical), with wall_s 3 vs the published 4
  (integral-second host bookkeeping, disclosed).  The pre-reset
  host instance (binary `78d56d0f`) had reproduced that raw
  byte-identically including wall_s (k16 reescalation kit
  `200dca81`).  The maker outputs are byte-identical across both
  host instances (increment `b2eba578`, merged `a0aeb868`), so the
  reset is path-independent for every adopted byte.

## AMENDMENT inherited from the k10-k15 adoptions: G6 runs the calibrated hand-merge

The pinned merger s5_union_merge.py (sha256 `90711961...`) is NOT
republished anywhere in main and is not reconstructible in this
environment.  G6 therefore runs the hand-merge procedure whose
merge rule was calibrated byte-exact against published bytes, and
unlike the k10-k15 makers the k16 maker re-verifies BOTH
calibrations LIVE in its G6pre block against published bytes in the
same execution as the declaration merge: (a) k13 head `a53b5863` +
k14 increment -> the published k14 head of record `2aa66d04`
(byte-exact), and (b) k14 head `2aa66d04` + k15 increment -> the
published k15 head of record `54aaa796` (byte-exact).  The maker
emits hand-merge audit JSONs (schema n11-hand-merge-audit-runN-v1)
carrying the calibration lineage; this amendment is superseded if a
later lane republishes the pinned merger.

## Pre-registered expectations (fail-closed, scratch-measured)

- BASE `54aaa7968c1855d7c3be1908dca7aa6262d1f4e79834c94ec7ddbe09a4f03df0`
  (merged-exact-s5-chain-plus-k15-415103-15m-20261129.cache,
  6,923 rows WIN 234 / LOSS 6,689, published in the k15 adoption
  kit, fetched from main and sha-verified on this host).
- Increment `increment-k16-415104-15m-adoption-20261129.cache`
  sha256 `b2eba5785e9e86025a3bccc5238048ab6d608f5e578d103ebc7209e5dd84926a`
  (comment block + exactly 1 row
  `s5verdict,1152921504640402465,0,5,2,3816042`).
- NEW head of record
  `merged-exact-s5-chain-plus-k16-415104-15m-20261129.cache`
  sha256 `a0aeb868bc69809095ea4c66843fe9c6b1b4b42c906b72a015bda4b9e5fecca4`,
  6,924 rows WIN 234 / LOSS 6,690 - byte-identical to the published
  premeasure SCEN scratch cache (commits `9990afa6` + `528a851e`),
  enforced by the G6-expected-sha maker gate (hand-merge amendment
  above).
- adoption-manifest.json sha256
  `0f0945cde34b069458c98f3a222e0b90092ef33645cc84faf91229d262da3edb`;
  merge-audit x3 byte-distinct only in the run-number schema field,
  sha256 `54b197d0bb7b1bff7004258074688568c5ea9f1f07973c059807ab4bb22a011e`
  (run1) / `a6f0e36033454d0eb3e3f137d81dddf941e5248fac29de248299ad8c6382236a`
  (run2) / `d611964b2cfee64dd997d6ba1d559c11b320894802d80c499505343ede9e0e58`
  (run3).
- Maker `make_adoption_k16_415104.py` (adapted from the published
  k15 adoption maker `ae943543`; single-kit layout, third-impl G2d
  corroboration gate, G2c k16 disclosed adaptation, hand-merge G6
  amendment with the new G6pre live-calibration block) sha256
  `0f8035b4948a13aa640f43a0a929c81a0c082c429c78e34d99f4c101898ea893`;
  scratch maker executed in-place x2: MAKER-PASS every time,
  identical increment/merged/manifest shas, disclosed.
- Battery `battery_k16_415104.py` sha256
  `19e2c030749267ec7bed71d8ceb3d0a2a71152d140683e530badb6c06628fd7d`:
  10 cases (N1 kit-raw tamper no-repin, N2 gate-raw tamper
  no-repin, N3 batch-summary tamper no-repin, T1 kit-raws-vs-gate
  pair tamper repinned, T2 scratch-disclosed tamper repinned (G2c),
  T3 live-gate tamper repinned, T4 quarantine injection repinned,
  T5 freshness - synthetic k16 row in BASE, BASE + batch-summary
  head-basis repinned coherently, T6 third-impl corroboration
  tamper repinned (G2d)) ALL fail-closed + clean control re-PASS
  with kitout byte-identical; disclosed pre-declaration (scratch,
  scripts/tamper-battery-stdout.log sha256
  `62bf1605799f477fc9e0582ab9c231ee20e9fdd29023dcbbf470a9d586c2b928`).

## Census-side expectations (inherited from premeasure
9990afa6 + 528a851e, to be CONFIRMED by the follow-up flip-census
reaudit Part, NOT claimed here)

- naive ZERO class-status flips (census 34,334/186/39/390
  unchanged at head 54aaa796).
- serving class 12264 rank-1 unknown_now 26 -> 25 via its OWN row
  (LOSS row; LOSS rows do NOT drive owner-class exclusion in the
  update8/refresh machinery).
- graph-level owner union of s5 415104 is [12264, 12281, 12282,
  30660] (graph-measured fresh at head 54aaa796 in the premeasure,
  method calibrated on the published k15 union; only 12264 is
  inside the current 796-row closure ladder; the co-owner sets of
  the k15 and k16 rows are disjoint); co-owners 12281 / 12282 /
  30660 each drop EXACTLY ONE unknown child (raw superset-child
  unknown counts 35 -> 34, 54 -> 53, 66 -> 65), all off-ladder,
  no tie crossing: ZERO ladder membership churn and ZERO rank churn
  (unlike the k15 premeasure's rank-471 swap); the k15 co-owners
  12279 / 12280 / 34055 are untouched (31 / 53 / 62 on both sides).
- worklist 64,231 -> 64,230 (new head s5 415105, key
  `1152921504606848033:8192`, legal 88; second s5 415106, key
  `1152921504606848033:268435456`, legal 88; third s5 415107, key
  `1152921504606848033:4`, legal 87); update8 resolved 309 -> 310
  at index 125 (between 415103 and 423887) inside baseline;
  joint greedy 43,163 -> 43,163 UNCHANGED (the FIRST zero-change
  joint-greedy step of the chain); exactly 1 per-root reroute
  (root 5, 2,858 -> 2,857).

## Status guard

Adoption bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move
pair {100,108}: UNKNOWN.  Every closure class (12264 included):
UNKNOWN.  Nodes and wall_s are bookkeeping.  This lane runs
without access to the user's computer (scheduled task);
publication is via the GitHub API only.
