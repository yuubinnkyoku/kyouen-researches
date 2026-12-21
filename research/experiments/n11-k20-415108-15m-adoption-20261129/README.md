# n11 k20 415108 15M canonical LOSS-row adoption kit (2026-11-29)

Pre-registration of record: the published k20 premeasure commit
`9834c621` (canonical copy research/log/
2026-11-29-n11-k20-415108-15m-adoption-premeasure.md; in-kit
DECLARATION.md documents the full expectation set).  Single-owner
publish-then-execute; the fresh post-registration execution
matched every pre-registered sha with ZERO deviation.

## What this kit is

The canonical head of record advances by consuming exactly the 1 published
k20 415108 15M LOSS row - the TWELFTH consecutive worklist-head
LOSS-row adoption of the k01-k20 chain (WIN-stop did NOT fire;
WIN-specific mechanism):

- BASE `eb147098...` merged-exact-s5-chain-plus-k19-415107-15m-20261129.cache
  (6,927 rows WIN 234 / LOSS 6,693, published in the k19 adoption kit
  lineage, fetched from main and sha-verified on this host).
- increment `3a29d80e...`: comment block + 1 row
  `s5verdict,1152921513196782625,0,5,2,4024566`.
- NEW head of record `a6dfdd15...`
  merged-exact-s5-chain-plus-k20-415108-15m-20261129.cache: 6,928 rows
  WIN 234 / LOSS 6,694, the pre-registered merged shape - byte-identical
  to the published premeasure SCEN scratch cache (commit 9834c621),
  enforced by the maker gate (G6 expected-merged-sha).

## AMENDMENT inherited from the k10-k19 adoption kits: G6 runs the calibrated hand-merge

The pinned merger s5_union_merge.py (sha256 `90711961...`) is NOT
republished anywhere in main and is not reconstructible in this
environment (find-verified).  G6 therefore runs the hand-merge
procedure whose merge rule was identified and calibrated byte-exact
against published bytes EIGHT times on this host BEFORE this kit:
(a) k10 head `4dced109` + k11 increment -> the published k11 head of
record `dd36b1df`, (b) k12 head `ad76f552` + k13 increment -> the
published k13 head of record `a53b5863`, (c) k13 head `a53b5863` +
k14 increment -> the published k14 head of record `2aa66d04`, (d)
k14 head `2aa66d04` + k15 increment -> the published k15 head of
record `54aaa796`, (e) k15 head `54aaa796` + k16 increment -> the
published k16 head of record `a0aeb868`, (f) k16 head `a0aeb868` +
k17 increment -> the published k17 head of record `5d4106a5`,
(g) k17 head `5d4106a5` + k18 increment -> the published k18 head
of record `0efa02ca`, and (h) k18 head `0efa02ca` + k19 increment
-> the published k19 head of record `eb147098`; (e)-(h) re-verified
live on this host before this Part by the published k20 premeasure
commit `9834c621` (all byte-exact).  The maker emits hand-merge
audit JSONs (schema n11-hand-merge-audit-runN-v1, output/merged/)
carrying the calibration lineage.  Superseded if a later lane
republishes the pinned merger.

## Sources of record (all re-verified live against published bytes)

- k20 15M reescalation kit `ab996b8f` (declaration `7104b6be`,
  completion log `047c906f`): fresh C++ scrutiny-gate cold pair
  node-identical LOSS(2) nodes 4,024,566 @26.8%; the kit's
  raws-at15m pair is byte-identical to the gate fresh pair
  (`f59ff9a0`, wall_s 7/7) AND the scratch-disclosed pair
  `f59ff9a0` (wall_s 7/7) is byte-identical to the fresh pair -
  NO wall_s straddling in this Part (unlike k16/k19), so the G2c
  scratch check returns to the k18 maker's STRICT byte-identity
  version (disclosed adaptation vs the k19 maker's
  wall_s-excluded node-identity logic; no verdict gate weakened);
  batch-summary cross-check (G2b).
- Independent second implementation: third_impl.js `08ea958f`
  (published canonical, republished in the reescalation kit
  scripts/): fresh pair LOSS(2) nodes 4,680,570 / expansions
  2,580,036 / ttOverwrites 688,975 / quads 95,670, pair identical
  on all node-level fields, legalDerived 87 == legalIn (G2d).  The
  jsreplay replica runner `84585617` is NOT republished in main;
  node-exact jsreplay agreement is NOT available for k20
  (amendment in kit `926572e6` lineage).
- G1 live gate re-run on a scratch kit copy: GATE-PASS
  87,15000000,2,4024566, live raw node-exact vs the published raw
  (wall_s host-dependent bookkeeping excluded; gate sources pinned
  at commit 154f3b7a, rebuilt with zig 0.13.0 tarball `d45312e6`
  via `zig c++ -std=c++20 -O2`; the gate binary was calibrated on
  the published k18 raw byte-exactly before the k20 scratch per
  the reescalation completion log).  Cold passes on this host in
  total across the pre- and post-declaration scratch runs:
  2 maker runs x 1 pair + battery tamper cases + clean control
  x2 rounds - 18 live gate_runner pairs (36 cold passes), all
  node-identical to the published raw (wall_s excluded).

## Verification

- Maker make_adoption_k20_415108.py (adapted from the published
  k19 adoption maker `f425e084`; single-kit layout, third-impl G2d
  corroboration gate, STRICT byte-identity G2c scratch-pair check
  (the k20 scratch pair `f59ff9a0` does NOT wall_s-straddle the
  fresh pair `f59ff9a0` - disclosed); hand-merge G6 amendment with
  the eight-calibration lineage; all maker pins re-verified:
  policy `78655e94`, quarantine `81d23160`, gate sources
  `9193f5b6`/`5976935d`/`2e36d694`, BASE `eb147098`, kit MANIFEST
  18/18) sha256 `02de81fc...`; executed in two independent fresh
  trees AFTER the declaration: MAKER-PASS x2, identical increment
  `3a29d80e...` / merged `a6dfdd15...` / manifest `49b53374...`
  shas, kitout byte-identical (diff -r clean); two further
  pre-declaration scratch runs also MAKER-PASS with identical
  shas (disclosed).
- Battery battery_k20_415108.py sha256 `9cd43505...`: 10 cases
  (N1-N3 no-repin tamper, T1-T6 repinned tamper: kit-raws pair,
  scratch-disclosed, live gate, quarantine injection, freshness,
  third-impl) ALL FAIL-CLOSED + clean control PASS with kitout
  byte-identical (scripts/tamper-battery-stdout.log sha256
  `8e7d3edb...`).

## Adoption-side expectations (inherited from premeasure 9834c621; to be
CONFIRMED by the follow-up flip-census reaudit Part, NOT claimed here)

naive ZERO class-status flips (census 34,334/186/39/390 unchanged);
serving class 12264 rank-1 unknown_now 22 -> 21 via its OWN row (LOSS
rows do NOT drive owner-class exclusion in the update8/refresh
machinery); MEASURED owner union of s5 415108 at the frozen
dependency graph `54f9c364` is [12264, 12284, 12285, 33304] - a NEW
union sharing only 12264 with the k19 union [12264, 12303, 12328,
28007]; ALL FOUR owner classes are IMMEDIATE direct-superset
descendants of the adopted row (full s4_cost frames 22->21 /
105->104 / 111->110 / 109->108; direct-superset frames 22->21 /
39->38 / 73->72 / 69->68, both frames disclosed per the k17
precedent), all three co-owners 12284/12285/33304 OFF-LADDER, none
crossing a ladder tie, hence ZERO ladder membership churn and
exactly ONE cell churn - the rank-1 cell via its own row, the
fifth consecutive completely-quiet ladder step; worklist 64,227 ->
64,226 (new head s5 415109, key `1152921538966586401:0`, legal 85,
serving class 12264, class_unknown_now 21; second s5 415110, key
`1152921573326324769:0`, legal 76; third s5 415111, key
`1152939096792892449:0`, legal 87); update8 resolved 313 -> 314
inside baseline; joint greedy 43,163 -> 43,163 UNCHANGED (the FIFTH
zero-change joint-greedy step of the chain; recorded as a
MEASUREMENT of the joint-greedy mechanism, not an interpretation);
exactly 2 per-root reroutes (root 5, 2,854 -> 2,853; root 3,
5,432 -> 5,431).

## Status guard

Adoption bookkeeping only; NO root verdict claimed or consumed.  The
standard 11x11 empty board: UNKNOWN.  All 19 central-reply roots:
UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair {100,108}:
UNKNOWN.  Every closure class (12264 included): UNKNOWN.  Nodes and
wall_s are bookkeeping.  This lane runs without access to the user's
computer (scheduled task); publication is via the GitHub API only.
