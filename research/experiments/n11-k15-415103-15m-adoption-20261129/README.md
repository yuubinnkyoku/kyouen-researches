# n11 k15 415103 15M canonical LOSS-row adoption kit (2026-11-29)

Declaration: research/log/2026-11-29-n11-k15-415103-15m-adoption-declaration.md,
HEAD pin 9ccab44e (byte-identical in-kit DECLARATION.md).  Single-owner
publish-then-execute; every pre-registered sha matched the fresh
post-declaration execution with ZERO deviation.

## What this kit is

The canonical head of record advances by consuming exactly the 1 published
k15 415103 15M LOSS row - the SEVENTH worklist-head LOSS-row adoption of the
k01-k15 chain (WIN-stop did NOT fire; WIN-specific mechanism):

- BASE `2aa66d04...` merged-exact-s5-chain-plus-k14-415102-15m-20261129.cache
  (6,922 rows WIN 234 / LOSS 6,688, published in the k14 adoption kit
  `5785b832`, fetched from main and sha-verified on this host).
- increment `d6aa2a1b...`: comment block + 1 row
  `s5verdict,1152921504623625249,0,5,2,2042919`.
- NEW head of record `54aaa796...`
  merged-exact-s5-chain-plus-k15-415103-15m-20261129.cache: 6,923 rows
  WIN 234 / LOSS 6,689, the pre-registered merged shape - byte-identical
  to the published premeasure SCEN scratch cache (commit 3606a1df),
  enforced by the maker gate (G6 expected-merged-sha).

## AMENDMENT inherited from the k10-k14 adoption kits: G6 runs the calibrated hand-merge

The pinned merger s5_union_merge.py (sha256 `90711961...`) is NOT
republished anywhere in main and is not reconstructible in this
environment (find-verified).  G6 therefore runs the hand-merge
procedure whose merge rule was identified and calibrated byte-exact
against published bytes three times on this host BEFORE the
declaration: (a) k10 head `4dced109` + k11 increment -> the published
k11 head of record `dd36b1df` (byte-exact, adoption kit c5d75b85
lineage), (b) k12 head `ad76f552` + k13 increment -> the published k13
head of record `a53b5863` (byte-exact, adoption kit `0362ef27`
lineage), and (c) k13 head `a53b5863` + k14 increment -> the published
k14 head of record `2aa66d04` (byte-exact, adoption kit `5785b832`;
all three calibrations re-verified live on this host before this
Part).  The maker emits hand-merge audit JSONs (schema
n11-hand-merge-audit-runN-v1, output/merged/) carrying the
calibration lineage.  Superseded if a later lane republishes the
pinned merger.

## Sources of record (all re-verified live against published bytes)

- k15 15M reescalation kit `f3309e02` (declaration `1786518f` /
  canonical `fe06d467`, completion log `fe06d467`): fresh C++
  scrutiny-gate cold pair node-identical LOSS(2) nodes 2,042,919
  @13.6%; the kit's raws-at15m pair is byte-identical to the gate
  fresh pair (`e12483ed`, single df-pn implementation, disclosed);
  batch-summary cross-check (G2b); scratch-disclosed pair
  byte-identity (G2c).  The gate binary was rebuilt on this host
  and calibrated BEFORE the k15 scratch against the published k14
  raw (`46094590` byte-exact).
- Independent second implementation: third_impl.js `08ea958f`
  (published canonical, republished in the reescalation kit
  scripts/): fresh pair LOSS(2) nodes 2,308,800 / expansions
  1,417,116 / ttOverwrites 3,855 / quads 95,670, pair identical
  on all node-level fields, legalDerived 78 == legalIn (G2d).
  The jsreplay replica runner `84585617` is NOT republished in main;
  node-exact jsreplay agreement is NOT available for k15
  (amendment in kit `f3309e02`).
- G1 live gate re-run on a scratch kit copy: GATE-PASS
  78,15000000,2,2042919, raws byte-identical `e12483ed`
  (gate sources pinned at commit 154f3b7a, rebuilt with zig 0.13.0
  tarball `d45312e6` via `zig c++ -std=c++20 -O2`; host binary sha
  `2a36a50b` bookkeeping).

## Verification

- Maker make_adoption_k15_415103.py (adapted from the published k14
  adoption maker `bb0f930e`; single-kit layout, third-impl G2d
  corroboration gate, hand-merge G6 amendment) run fresh
  post-declaration x2: MAKER-PASS every time, kitout byte-identical
  (increment `d6aa2a1b` / manifest `21241858` / merged `54aaa796` /
  merge-audit `09519fd1`/`7ad79edc`/`4dc38a43`); scratch runs x2
  pre-declaration, disclosed.
- G0 pin checks (policy 78655e94, quarantine 81d23160, gate trio
  9193f5b6/5976935d/2e36d694, BASE sha) fail-closed.
- G3 freshness (k15 absent from BASE), G4 quarantine + canonical
  safety, G5 increment build, G6 hand-merge x3 byte-identical with
  shape check 6,923/234/6,689 AND expected-sha equality vs the
  premeasure SCEN cache.
- Battery battery_k15_415103.py: 10 cases (N1/N2/N3 manifest tamper
  no-repin, T1 kit-raws-vs-gate pair, T2 scratch-disclosed G2c,
  T3 live-gate, T4 quarantine, T5 freshness with coherent BASE +
  batch-summary repin, T6 third-impl corroboration G2d) ALL
  fail-closed, plus clean control re-PASS with kitout
  byte-identical (scripts/tamper-battery-stdout.log).

## Census-side expectations (inherited from premeasure 3606a1df, to be
CONFIRMED by the follow-up flip-census reaudit Part, NOT claimed here)

naive ZERO class-status flips (census 34,334/186/39/390 unchanged);
serving class 12264 rank-1 unknown_now 27 -> 26 via its OWN row (LOSS
rows do NOT drive owner-class exclusion in the update8/refresh
machinery); graph-level owner union of s5 415103 is [12264, 12279,
12280, 34055] (graph-measured fresh at head 2aa66d04; only 12264
inside the current 796-row closure ladder; only 12264 shared with the
k14 row's union [12264, 12277, 12278, 34336]; co-owner unknown
counters drop by 1 each: 12279 98->97, 12280 103->102, 34055
101->100); the 12279 drop crosses the unknown-97 tie at ladder rank
471 and drives ONE membership swap: 32191 OUT, 12279 IN (the first
ladder membership churn since the k06 reaudit); worklist 64,232 ->
64,231 (new head s5 415104, key 1152921504640402465:0, legal 85;
second s5 415105, key 1152921504606848033:8192, legal 88); update8
resolved 308 -> 309 at index 124 (between 415102 and 423887,
baseline position 12022) inside baseline; joint greedy 43,169 ->
43,163 (the FIRST multi-item joint-greedy drop of the chain, -6);
exactly 1 per-root reroute (root 5, 2,859 -> 2,858).

## Status guard

Adoption bookkeeping only; NO root verdict claimed or consumed.  The
standard 11x11 empty board: UNKNOWN.  All 19 central-reply roots:
UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair {100,108}:
UNKNOWN.  Every closure class (12264 included): UNKNOWN.  Nodes and
wall_s are bookkeeping.  This lane runs without access to the user's
computer (scheduled task); publication is via the GitHub API only.
