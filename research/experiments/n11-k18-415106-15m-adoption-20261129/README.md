# n11 k18 415106 15M canonical LOSS-row adoption kit (2026-11-29)

Declaration: research/log/2026-11-29-n11-k18-415106-15m-adoption-declaration.md,
HEAD pin 6b64e6d6 (byte-identical in-kit DECLARATION.md).  Single-owner
publish-then-execute; every pre-registered sha matched the fresh
post-declaration execution with ZERO deviation.

## What this kit is

The canonical head of record advances by consuming exactly the 1 published
k18 415106 15M LOSS row - the TENTH worklist-head LOSS-row adoption of the
k01-k18 chain (WIN-stop did NOT fire; WIN-specific mechanism):

- BASE `5d4106a5...` merged-exact-s5-chain-plus-k17-415105-15m-20261129.cache
  (6,925 rows WIN 234 / LOSS 6,691, published in the k17 adoption kit
  `3107e06d`, fetched from main and sha-verified on this host).
- increment `4a09696a...`: comment block + 1 row
  `s5verdict,1152921504606848033,268435456,5,2,2794769`.
- NEW head of record `0efa02ca...`
  merged-exact-s5-chain-plus-k18-415106-15m-20261129.cache: 6,926 rows
  WIN 234 / LOSS 6,692, the pre-registered merged shape - byte-identical
  to the published premeasure SCEN scratch cache (commit 6b64e6d6),
  enforced by the maker gate (G6 expected-merged-sha).

## AMENDMENT inherited from the k10-k17 adoption kits: G6 runs the calibrated hand-merge

The pinned merger s5_union_merge.py (sha256 `90711961...`) is NOT
republished anywhere in main and is not reconstructible in this
environment (find-verified).  G6 therefore runs the hand-merge
procedure whose merge rule was identified and calibrated byte-exact
against published bytes six times on this host BEFORE the
declaration: (a) k10 head `4dced109` + k11 increment -> the published
k11 head of record `dd36b1df` (byte-exact, adoption kit c5d75b85
lineage), (b) k12 head `ad76f552` + k13 increment -> the published k13
head of record `a53b5863` (byte-exact, adoption kit `0362ef27`
lineage), (c) k13 head `a53b5863` + k14 increment -> the published
k14 head of record `2aa66d04` (byte-exact, adoption kit `5785b832`),
(d) k14 head `2aa66d04` + k15 increment -> the published k15 head
of record `54aaa796` (byte-exact, adoption kit `65c165a0`), (e) k15
head `54aaa796` + k16 increment -> the published k16 head of record
`a0aeb868` (byte-exact, adoption kit `4373d013`), and (f) k16 head
`a0aeb868` + k17 increment -> the published k17 head of record
`5d4106a5` (byte-exact, adoption kit `3107e06d`; all six
calibrations re-verified live on this host before this Part).  The
maker emits hand-merge audit JSONs (schema
n11-hand-merge-audit-runN-v1, output/merged/) carrying the
calibration lineage.  Superseded if a later lane republishes the
pinned merger.

## Sources of record (all re-verified live against published bytes)

- k18 15M reescalation kit `238e3664` (declaration `0dfd47f9`,
  completion log `40483b16`): fresh C++ scrutiny-gate cold pair
  node-identical LOSS(2) nodes 2,794,769 @18.6%; the kit's
  raws-at15m pair AND the scratch-disclosed pair are ALL
  byte-identical to the gate fresh pair (all four cold passes
  `04975a19`, single df-pn implementation, disclosed - like
  k15's and k17's scratch pairs and unlike k16's
  wall_s-straddling pair), so the G2c scratch check is the STRICT
  byte-identity version (no wall_s adaptation needed, no verdict
  gate weakened); batch-summary cross-check (G2b).
- Independent second implementation: third_impl.js `08ea958f`
  (published canonical, republished in the reescalation kit
  scripts/): fresh pair LOSS(2) nodes 3,206,199 / expansions
  1,825,665 / ttOverwrites 66,792 / quads 95,670, pair identical
  on all node-level fields, legalDerived 88 == legalIn (G2d).
  The jsreplay replica runner `84585617` is NOT republished in main;
  node-exact jsreplay agreement is NOT available for k18
  (amendment in kit `926572e6` lineage).
- G1 live gate re-run on a scratch kit copy: GATE-PASS
  88,15000000,2,2794769, live raw node-exact vs the published raw
  (wall_s host-dependent bookkeeping excluded; gate sources pinned
  at commit 154f3b7a, rebuilt with zig 0.13.0 tarball `d45312e6`
  via `zig c++ -std=c++20 -O2`; host binary sha `5a79747c`
  bookkeeping).

## Verification

- Maker make_adoption_k18_415106.py (adapted from the published k17
  adoption maker `3075c705`; single-kit layout, third-impl G2d
  corroboration gate, STRICT byte-identity G2c scratch-pair check
  (disclosed: the k18 scratch pair IS byte-identical to the fresh
  pair, all four cold passes `04975a19`), hand-merge G6 amendment
  with the six-calibration lineage) run fresh post-declaration x2:
  MAKER-PASS every time, kitout byte-identical (increment
  `4a09696a` / manifest `1b43423b` / merged `0efa02ca` /
  merge-audit `ff917001`/`5816ced8`/`5fd54b86`); scratch runs x2
  pre-declaration, disclosed.
- G0 pin checks (policy 78655e94, quarantine 81d23160, gate trio
  9193f5b6/5976935d/2e36d694, BASE sha) fail-closed.
- G3 freshness (k18 absent from BASE), G4 quarantine + canonical
  safety, G5 increment build, G6 hand-merge x3 byte-identical with
  shape check 6,926/234/6,692 AND expected-sha equality vs the
  premeasure SCEN cache.
- Battery battery_k18_415106.py: 10 cases (N1/N2/N3 manifest tamper
  no-repin, T1 kit-raws-vs-gate pair, T2 scratch-disclosed G2c,
  T3 live-gate, T4 quarantine, T5 freshness with coherent BASE +
  batch-summary repin, T6 third-impl corroboration G2d) ALL
  fail-closed, plus clean control re-PASS with kitout
  byte-identical (scripts/tamper-battery-stdout.log).

## Census-side expectations (inherited from premeasure 6b64e6d6,
to be CONFIRMED by the follow-up flip-census reaudit Part, NOT claimed here)

naive ZERO class-status flips (census 34,334/186/39/390 unchanged);
serving class 12264 rank-1 unknown_now 24 -> 23 via its OWN row (LOSS
rows do NOT drive owner-class exclusion in the update8/refresh
machinery); graph-level owner union of s5 415106 is [12264, 12324,
12333, 24629] (graph-measured fresh at head 5d4106a5; only 12264
inside the current 796-row closure ladder; co-owner unknown
counters drop by 1 each: 12324 106->105, 12333 112->111, 24629
106->105, in the full s4_cost frame, all off-ladder, none crossing
a ladder tie, hence ZERO ladder membership churn and exactly ONE
cell churn - the rank-1 cell via its own row, the third consecutive
completely-quiet ladder after k16; the dual-frame direct-superset
arithmetic - which coincided in every previous reaudit - is
disclosed and re-measured at the follow-up reaudit per the k17
precedent); worklist 64,229 -> 64,228 (new head s5 415107, key
`1152921504606848033:4`, legal 87; second s5 415108, key
`1152921513196782625:0`, legal 87; third s5 415109, key
`1152921538966586401:0`, legal 85); update8 resolved 311 -> 312
inside baseline; joint greedy 43,163 -> 43,163 UNCHANGED (the
THIRD zero-change joint-greedy step of the chain; recorded as a
MEASUREMENT of the joint-greedy mechanism, not an interpretation);
exactly 1 per-root reroute (root 5, 2,856 -> 2,855).

## Status guard

Adoption bookkeeping only; NO root verdict claimed or consumed.  The
standard 11x11 empty board: UNKNOWN.  All 19 central-reply roots:
UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair {100,108}:
UNKNOWN.  Every closure class (12264 included): UNKNOWN.  Nodes and
wall_s are bookkeeping.  This lane runs without access to the user's
computer (scheduled task); publication is via the GitHub API only.
