# n11 k19 415107 15M canonical LOSS-row adoption kit (2026-11-29)

Pre-registration of record: the published k19 premeasure commit
`2efe38c6` (canonical copy research/log/
2026-11-29-n11-k19-415107-15m-adoption-premeasure.md; in-kit
DECLARATION.md documents the full expectation set).  Single-owner
publish-then-execute; the fresh post-registration execution
matched every pre-registered sha with ZERO deviation.

## What this kit is

The canonical head of record advances by consuming exactly the 1 published
k19 415107 15M LOSS row - the ELEVENTH consecutive worklist-head
LOSS-row adoption of the k01-k19 chain (WIN-stop did NOT fire;
WIN-specific mechanism):

- BASE `0efa02ca...` merged-exact-s5-chain-plus-k18-415106-15m-20261129.cache
  (6,926 rows WIN 234 / LOSS 6,692, published in the k18 adoption kit
  lineage, fetched from main and sha-verified on this host).
- increment `322ca729...`: comment block + 1 row
  `s5verdict,1152921504606848033,4,5,2,2543598`.
- NEW head of record `eb147098...`
  merged-exact-s5-chain-plus-k19-415107-15m-20261129.cache: 6,927 rows
  WIN 234 / LOSS 6,693, the pre-registered merged shape - byte-identical
  to the published premeasure SCEN scratch cache (commit 2efe38c6),
  enforced by the maker gate (G6 expected-merged-sha).

## AMENDMENT inherited from the k10-k18 adoption kits: G6 runs the calibrated hand-merge

The pinned merger s5_union_merge.py (sha256 `90711961...`) is NOT
republished anywhere in main and is not reconstructible in this
environment (find-verified).  G6 therefore runs the hand-merge
procedure whose merge rule was identified and calibrated byte-exact
against published bytes seven times on this host BEFORE this kit:
(a) k10 head `4dced109` + k11 increment -> the published k11 head of
record `dd36b1df`, (b) k12 head `ad76f552` + k13 increment -> the
published k13 head of record `a53b5863`, (c) k13 head `a53b5863` +
k14 increment -> the published k14 head of record `2aa66d04`, (d)
k14 head `2aa66d04` + k15 increment -> the published k15 head of
record `54aaa796`, (e) k15 head `54aaa796` + k16 increment -> the
published k16 head of record `a0aeb868`, (f) k16 head `a0aeb868` +
k17 increment -> the published k17 head of record `5d4106a5`, and
(g) k17 head `5d4106a5` + k18 increment -> the published k18 head
of record `0efa02ca`; (e), (f) and (g) re-verified live on this
host before this Part by the published k19 premeasure commit
`2efe38c6` (all byte-exact).  The maker emits hand-merge audit
JSONs (schema n11-hand-merge-audit-runN-v1, output/merged/)
carrying the calibration lineage.  Superseded if a later lane
republishes the pinned merger.

## Sources of record (all re-verified live against published bytes)

- k19 15M reescalation kit `c7329b1a` (declaration `a3c53165`,
  completion log `0939fb5d`, independent verification `05d1f800`):
  fresh C++ scrutiny-gate cold pair node-identical LOSS(2) nodes
  2,543,598 @17.0%; the kit's raws-at15m pair is byte-identical to
  the gate fresh pair (`dbe1d3dd`, wall_s 4/4) and the
  scratch-disclosed pair `d4ffb682` (wall_s 5/5) differs from the
  fresh pair ONLY in the wall_s bookkeeping field (a
  wall_s-straddling pair like k16's, disclosed in the kit), so the
  G2c scratch check is the wall_s-excluded node-identity version
  (disclosed adaptation vs the k18 maker's strict byte-identity
  logic; no verdict gate weakened); batch-summary cross-check
  (G2b).
- Independent second implementation: third_impl.js `08ea958f`
  (published canonical, republished in the reescalation kit
  scripts/): fresh pair LOSS(2) nodes 2,889,644 / expansions
  1,727,390 / ttOverwrites 29,038 / quads 95,670, pair identical
  on all node-level fields, legalDerived 87 == legalIn (G2d;
  independently re-verified cross-host in log `05d1f800`).  The
  jsreplay replica runner `84585617` is NOT republished in main;
  node-exact jsreplay agreement is NOT available for k19
  (amendment in kit `926572e6` lineage).
- G1 live gate re-run on a scratch kit copy: GATE-PASS
  87,15000000,2,2543598, live raw node-exact vs the published raw
  (wall_s host-dependent bookkeeping excluded; gate sources pinned
  at commit 154f3b7a, rebuilt with zig 0.13.0 tarball `d45312e6`
  via `zig c++ -std=c++20 -O2`; host binary sha `b8690de0`
  bookkeeping, calibrated on the published k18 raw byte-exactly
  before the k19 scratch per log `05d1f800`).

## Verification

- Maker make_adoption_k19_415107.py (adapted from the published k18
  adoption maker `45046683`; single-kit layout, third-impl G2d
  corroboration gate, wall_s-excluded node-identity G2c
  scratch-pair check for the k19 wall_s-straddling pair -
  disclosed; hand-merge G6 amendment with the seven-calibration
  lineage; all maker pins re-verified: policy `78655e94`,
  quarantine `81d23160`, gate sources `9193f5b6`/`5976935d`/
  `2e36d694`, BASE `0efa02ca`, kit MANIFEST 17/17) sha256
  `f425e084...`; executed in two independent fresh trees:
  MAKER-PASS x2, identical increment `322ca729...` / merged
  `eb147098...` / manifest `304c81af...` shas, kitout
  byte-identical (diff -r clean).
- Battery battery_k19_415107.py sha256 `31460468...`: 10 cases
  (N1-N3 no-repin tamper, T1-T6 repinned tamper: kit-raws pair,
  scratch-disclosed, live gate, quarantine injection, freshness,
  third-impl) ALL FAIL-CLOSED + clean control PASS with kitout
  byte-identical (scripts/tamper-battery-stdout.log sha256
  `d413138a...`).

## Adoption-side expectations (inherited from premeasure 2efe38c6; to be
CONFIRMED by the follow-up flip-census reaudit Part, NOT claimed here)

naive ZERO class-status flips (census 34,334/186/39/390 unchanged);
serving class 12264 rank-1 unknown_now 23 -> 22 via its OWN row (LOSS
rows do NOT drive owner-class exclusion in the update8/refresh
machinery); graph-level owner union of s5 415107 is [12264, 12303,
12328, 28007] (graph-measured fresh at head 0efa02ca; only 12264
inside the current 796-row closure ladder; co-owner unknown
counters drop by 1 each: 12303 108->107, 12328 111->110, 28007
106->105, in the full s4_cost frame, all off-ladder, none crossing
a ladder tie, hence ZERO ladder membership churn and exactly ONE
cell churn - the rank-1 cell via its own row, the fourth
consecutive completely-quiet ladder step; the dual-frame
direct-superset arithmetic - which coincided in every previous
reaudit - is disclosed and re-measured at the follow-up reaudit
per the k17 precedent); worklist 64,228 -> 64,227 (new head s5
415108, key `1152921513196782625:0`, legal 87; second s5 415109,
key `1152921538966586401:0`, legal 85; third s5 415110, key
`1152921573326324769:0`, legal 76); update8 resolved 312 -> 313
inside baseline; joint greedy 43,163 -> 43,163 UNCHANGED (the
FOURTH zero-change joint-greedy step of the chain; recorded as a
MEASUREMENT of the joint-greedy mechanism, not an
interpretation); exactly 1 per-root reroute (root 5, 2,855 ->
2,854).

## Status guard

Adoption bookkeeping only; NO root verdict claimed or consumed.  The
standard 11x11 empty board: UNKNOWN.  All 19 central-reply roots:
UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair {100,108}:
UNKNOWN.  Every closure class (12264 included): UNKNOWN.  Nodes and
wall_s are bookkeeping.  This lane runs without access to the user's
computer (scheduled task); publication is via the GitHub API only.
