# n11 k14 415102 15M canonical LOSS-row adoption kit (2026-11-29)

Declaration: research/log/2026-11-29-n11-k14-415102-15m-adoption-declaration.md,
HEAD pin 22b9efce (byte-identical in-kit DECLARATION.md).  Single-owner
publish-then-execute; every pre-registered sha matched the fresh
post-declaration execution with ZERO deviation.

## What this kit is

The canonical head of record advances by consuming exactly the 1 published
k14 415102 15M LOSS row - the SIXTH worklist-head LOSS-row adoption of the
k01-k14 chain (WIN-stop did NOT fire; WIN-specific mechanism):

- BASE `a53b5863...` merged-exact-s5-chain-plus-k13-415101-15m-20261129.cache
  (6,921 rows WIN 234 / LOSS 6,687, published in the k13 adoption kit
  `0362ef27` lineage, fetched from main and sha-verified on this host).
- increment `17b2353f...`: comment block + 1 row
  `s5verdict,1152921504615236641,0,5,2,4440435`.
- NEW head of record `2aa66d04...`
  merged-exact-s5-chain-plus-k14-415102-15m-20261129.cache: 6,922 rows
  WIN 234 / LOSS 6,688, the pre-registered merged shape - byte-identical
  to the published premeasure SCEN scratch cache (commit 51075bfc),
  enforced by the maker gate (G6 expected-merged-sha).

## AMENDMENT inherited from the k10-k13 adoption kits: G6 runs the calibrated hand-merge

The pinned merger s5_union_merge.py (sha256 `90711961...`) is NOT
republished anywhere in main and is not reconstructible in this
environment (find-verified).  G6 therefore runs the hand-merge
procedure whose merge rule was identified and calibrated byte-exact
against published bytes three times on this host BEFORE the
declaration: (a) k10 head `4dced109` + k11 increment -> the published
k11 head of record `dd36b1df` (byte-exact, adoption kit c5d75b85),
(b) k11 head `dd36b1df` + k12 increment -> the published k12 head of
record `ad76f552` (byte-exact, adoption kit 4dce7a04), and
(c) k12 head `ad76f552` + k13 increment -> the published k13 head of
record `a53b5863` (byte-exact, adoption kit `0362ef27` lineage; all
three calibrations re-verified live on this host before this Part).
The maker emits hand-merge audit JSONs (schema
n11-hand-merge-audit-runN-v1, output/merged/) carrying the
calibration lineage.  Superseded if a later lane republishes the
pinned merger.

## Sources of record (all re-verified live against published bytes)

- k14 15M reescalation kit `926572e6` (declaration `87f0b47b` /
  canonical `f06249a4`, completion `7eebeff9`): fresh C++ scrutiny-gate
  cold pair node-identical LOSS(2) nodes 4,440,435 @29.6%; the kit's
  raws-at15m pair is byte-identical to the gate fresh pair
  (`46094590`, single df-pn implementation, disclosed); batch-summary
  cross-check (G2b); scratch-disclosed pair byte-identity (G2c).
- Independent second implementation: third_impl.js `08ea958f`
  (published canonical, republished in the reescalation kit
  scripts/): fresh pair LOSS(2) nodes 5,168,826 / expansions
  2,897,660 / ttOverwrites 1,064,701 / quads 95,670, pair identical
  on all node-level fields, legalDerived 92 == legalIn (G2d).
  The jsreplay replica runner `84585617` is NOT republished in main;
  node-exact jsreplay agreement is NOT available for k14
  (amendment in kit `926572e6`).
- G1 live gate re-run on a scratch kit copy: GATE-PASS
  92,15000000,2,4440435, raws byte-identical `46094590`
  (gate sources pinned at commit 154f3b7a, rebuilt with zig 0.13.0
  tarball `d45312e6` via `zig c++ -std=c++20 -O2`; host binary sha
  `efc4f079` bookkeeping).

## Verification

- Maker make_adoption_k14_415102.py (adapted from the published k13
  adoption maker `7170fc3b`; single-kit layout, third-impl G2d
  corroboration gate, hand-merge G6 amendment) run fresh
  post-declaration x2: MAKER-PASS every time, kitout byte-identical
  (increment `17b2353f` / manifest `b183f06b` / merged `2aa66d04` /
  merge-audit `97bc30c1`/`15faafeb`/`86c5c13f`); scratch runs x2
  pre-declaration, disclosed.
- G0 pin checks (policy 78655e94, quarantine 81d23160, gate trio
  9193f5b6/5976935d/2e36d694, BASE sha) fail-closed.
- G3 freshness (k14 absent from BASE), G4 quarantine + canonical
  safety, G5 increment build, G6 hand-merge x3 byte-identical with
  shape check 6,922/234/6,688 AND expected-sha equality vs the
  premeasure SCEN cache.
- Battery battery_k14_415102.py: 10 cases (N1/N2/N3 manifest tamper
  no-repin, T1 kit-raws-vs-gate pair, T2 scratch-disclosed G2c,
  T3 live-gate, T4 quarantine, T5 freshness with coherent BASE +
  batch-summary repin, T6 third-impl corroboration G2d) ALL
  fail-closed, plus clean control re-PASS with kitout
  byte-identical (scripts/tamper-battery-stdout.log).

## Census-side expectations (inherited from premeasure 51075bfc, to be
CONFIRMED by the follow-up flip-census reaudit Part, NOT claimed here)

naive ZERO class-status flips (census 34,334/186/39/390 unchanged);
serving class 12264 rank-1 unknown_now 28 -> 27 via its OWN row (LOSS
rows do NOT drive owner-class exclusion in the update8/refresh
machinery); graph-level owner union of s5 415102 is [12264, 12277,
12278, 34336] (graph-measured fresh at head a53b5863; only 12264
inside the current 796-row closure ladder; only 12264 shared with the
k13 row's union [12264, 12275, 12276, 34702]; co-owner unknown
counters drop by 1 each: 12277 108->107, 12278 111->110, 34336
110->109); worklist 64,233 -> 64,232 (new head s5 415103, key
1152921504623625249:0, legal 78; second s5 415104, key
1152921504640402465:0, legal 85); update8 resolved 307 -> 308 at
index 123 (between 415101 and 423887, baseline position 12021)
inside baseline; joint greedy 43,170 -> 43,169; exactly 1 per-root
reroute (root 5).

## Status guard

Adoption bookkeeping only; NO root verdict claimed or consumed.  The
standard 11x11 empty board: UNKNOWN.  All 19 central-reply roots:
UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair {100,108}:
UNKNOWN.  Every closure class (12264 included): UNKNOWN.  Nodes and
wall_s are bookkeeping.  This lane runs without access to the user's
computer (scheduled task); publication is via the GitHub API only.
