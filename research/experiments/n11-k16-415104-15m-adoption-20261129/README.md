# n11 k16 415104 15M canonical LOSS-row adoption kit (2026-11-29)

Declaration: research/log/2026-11-29-n11-k16-415104-15m-adoption-declaration.md,
HEAD pin 3e10a20f (byte-identical in-kit DECLARATION.md).  Single-owner
publish-then-execute; every pre-registered sha matched the fresh
post-declaration execution with ZERO deviation.

## What this kit is

The canonical head of record advances by consuming exactly the 1 published
k16 415104 15M LOSS row - the EIGHTH worklist-head LOSS-row adoption of the
k01-k16 chain (WIN-stop did NOT fire; WIN-specific mechanism):

- BASE `54aaa796...` merged-exact-s5-chain-plus-k15-415103-15m-20261129.cache
  (6,923 rows WIN 234 / LOSS 6,689, published in the k15 adoption kit
  `65c165a0`, fetched from main and sha-verified on this host).
- increment `182f805b...`: comment block + 1 row
  `s5verdict,1152921504640402465,0,5,2,3816042`.
- NEW head of record `a0aeb868...`
  merged-exact-s5-chain-plus-k16-415104-15m-20261129.cache: 6,924 rows
  WIN 234 / LOSS 6,690, the pre-registered merged shape - byte-identical
  to the published premeasure SCEN scratch cache (commits 9990afa6 +
  528a851e), enforced by the maker gate (G6 expected-merged-sha).

## AMENDMENT inherited from the k10-k15 adoption kits: G6 runs the calibrated hand-merge

The pinned merger s5_union_merge.py (sha256 `90711961...`) is NOT
republished anywhere in main and is not reconstructible in this
environment (find-verified).  G6 therefore runs the hand-merge
procedure whose merge rule was identified and calibrated byte-exact
against published bytes four times on this host BEFORE the
declaration: (a) k10 head `4dced109` + k11 increment -> the published
k11 head of record `dd36b1df` (byte-exact, adoption kit c5d75b85
lineage), (b) k12 head `ad76f552` + k13 increment -> the published k13
head of record `a53b5863` (byte-exact, adoption kit `0362ef27`
lineage), (c) k13 head `a53b5863` + k14 increment -> the published
k14 head of record `2aa66d04` (byte-exact, adoption kit `5785b832`),
and (d) k14 head `2aa66d04` + k15 increment -> the published k15 head
of record `54aaa796` (byte-exact, adoption kit `65c165a0`; all four
calibrations re-verified live on this host before this Part).  The
maker emits hand-merge audit JSONs (schema
n11-hand-merge-audit-runN-v1, output/merged/) carrying the
calibration lineage.  Superseded if a later lane republishes the
pinned merger.

## Sources of record (all re-verified live against published bytes)

- k16 15M reescalation kit `200dca81` (declaration `3996962e`,
  completion log `b23a8e9a`): fresh C++ scrutiny-gate cold pair
  node-identical LOSS(2) nodes 3,816,042 @25.4%; the kit's raws-at15m
  pair is byte-identical to the gate fresh pair (`63b0b011`, single
  df-pn implementation, disclosed); batch-summary cross-check (G2b).
  DISCLOSED G2c adaptation: the k16 scratch-disclosed pair is NOT
  byte-identical - p1 `63b0b011` is byte-identical to the fresh pair
  and p2 `38029b31` differs ONLY in the wall_s bookkeeping field 8/7
  (the k15 scratch pair was byte-identical), so the scratch check
  pins the node-level quad plus the wall_s-only difference (declared
  in the declaration BEFORE the fresh post-publication runs,
  pre-measured in the premeasure resume).
- Independent second implementation: third_impl.js `08ea958f`
  (published canonical, republished in the reescalation kit
  scripts/): fresh pair LOSS(2) nodes 4,434,972 / expansions
  2,422,178 / ttOverwrites 522,118 / quads 95,670, pair identical
  on all node-level fields, legalDerived 85 == legalIn (G2d).
  The jsreplay replica runner `84585617` is NOT republished in main;
  node-exact jsreplay agreement is NOT available for k16
  (amendment in kit `926572e6` lineage).
- G1 live gate re-run on a scratch kit copy: GATE-PASS
  85,15000000,2,3816042, live raw node-exact vs the published raw
  (wall_s host-dependent bookkeeping excluded; gate sources pinned
  at commit 154f3b7a, rebuilt with zig 0.13.0 tarball `d45312e6`
  via `zig c++ -std=c++20 -O2`; host binary sha `5d1737bf`
  bookkeeping).

## Verification

- Maker make_adoption_k16_415104.py (adapted from the published k15
  adoption maker `ae943543`; single-kit layout, third-impl G2d
  corroboration gate, disclosed G2c wall_s-only scratch-pair
  adaptation, hand-merge G6 amendment with the four-calibration
  lineage) run fresh post-declaration x2: MAKER-PASS every time,
  kitout byte-identical (increment `182f805b` / manifest `06fac521`
  / merged `a0aeb868` / merge-audit
  `53d36455`/`355f2acb`/`8f768f6a`); scratch runs x2
  pre-declaration, disclosed.
- G0 pin checks (policy 78655e94, quarantine 81d23160, gate trio
  9193f5b6/5976935d/2e36d694, BASE sha) fail-closed.
- G3 freshness (k16 absent from BASE), G4 quarantine + canonical
  safety, G5 increment build, G6 hand-merge x3 byte-identical with
  shape check 6,924/234/6,690 AND expected-sha equality vs the
  premeasure SCEN cache.
- Battery battery_k16_415104.py: 10 cases (N1/N2/N3 manifest tamper
  no-repin, T1 kit-raws-vs-gate pair, T2 scratch-disclosed G2c,
  T3 live-gate, T4 quarantine, T5 freshness with coherent BASE +
  batch-summary repin, T6 third-impl corroboration G2d) ALL
  fail-closed, plus clean control re-PASS with kitout
  byte-identical (scripts/tamper-battery-stdout.log).

## Census-side expectations (inherited from premeasure 9990afa6 + 528a851e,
to be CONFIRMED by the follow-up flip-census reaudit Part, NOT claimed here)

naive ZERO class-status flips (census 34,334/186/39/390 unchanged);
serving class 12264 rank-1 unknown_now 26 -> 25 via its OWN row (LOSS
rows do NOT drive owner-class exclusion in the update8/refresh
machinery); graph-level owner union of s5 415104 is [12264, 12281,
12282, 30660] (graph-measured fresh at head 54aaa796; only 12264
inside the current 796-row closure ladder; only 12264 shared with
the k15 row's union [12264, 12279, 12280, 34055]; co-owner unknown
counters drop by 1 each: 12281 35->34, 12282 54->53, 30660 66->65,
all off-ladder, none crossing a ladder tie, hence ZERO ladder
membership churn and ZERO rank churn - unlike the k15 premeasure's
rank-471 swap); worklist 64,231 -> 64,230 (new head s5 415105, key
`1152921504606848033:8192`, legal 88; second s5 415106, key
`1152921504606848033:268435456`, legal 88; third s5 415107, key
`1152921504606848033:4`, legal 87); update8 resolved 309 -> 310 at
index 125 (between 415103 and 423887) inside baseline; joint greedy
43,163 -> 43,163 UNCHANGED (the FIRST zero-change joint-greedy step
of the chain; recorded as a MEASUREMENT of the joint-greedy
mechanism, not an interpretation); exactly 1 per-root reroute
(root 5, 2,858 -> 2,857).

## Status guard

Adoption bookkeeping only; NO root verdict claimed or consumed.  The
standard 11x11 empty board: UNKNOWN.  All 19 central-reply roots:
UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair {100,108}:
UNKNOWN.  Every closure class (12264 included): UNKNOWN.  Nodes and
wall_s are bookkeeping.  This lane runs without access to the user's
computer (scheduled task); publication is via the GitHub API only.
