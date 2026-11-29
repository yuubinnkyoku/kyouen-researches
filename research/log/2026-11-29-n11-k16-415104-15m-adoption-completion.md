# Completion: n11 k16 415104 15M canonical LOSS-row adoption (2026-11-29)

Declaration `8e1a7e1e` (canonical copy at
research/log/2026-11-29-n11-k16-415104-15m-adoption-declaration.md,
byte-identical in-kit DECLARATION.md; HEAD pin `3e10a20f`).  Adoption kit
`4373d013` (12 files, research/experiments/n11-k16-415104-15m-adoption-20261129/),
fetch-back verified by curl + sha256sum + wc -c: 12/12 byte-exact at full
length, including the 290,249-byte merged head-of-record cache (no
truncation; chunked read + length assert before the push, per the k14
truncated-merged incident procedure).  Single-owner publish-then-execute;
every pre-registered sha matched the fresh post-declaration execution with
ZERO deviation.  Bookkeeping only; NO verdict consumed; 11x11 UNKNOWN.

## Adopted row and new head of record

- k16 `1152921504640402465:0` (s5 index 415104, legal 85, serving class
  12264) LOSS(2) nodes 3,816,042 = 25.4% of the 15M budget - the EIGHTH
  consecutive worklist-head LOSS of the k01-k16 chain (WIN-stop did NOT
  fire; WIN-specific mechanism).  Experiment fact about one s5 position,
  NOT a class verdict, NOT a win-hit, NOT a coverage event.
- BASE `54aaa796...` (6,923 rows WIN 234 / LOSS 6,689, k15 adoption kit
  `65c165a0`) + increment `182f805b...` (exactly 1 row) -> NEW head of
  record `merged-exact-s5-chain-plus-k16-415104-15m-20261129.cache` sha256
  `a0aeb868bc69809095ea4c66843fe9c6b1b4b42c906b72a015bda4b9e5fecca4`,
  6,924 rows WIN 234 / LOSS 6,690 - byte-identical to the published
  premeasure SCEN cache (commits `9990afa6` + `528a851e`), enforced by the
  G6 expected-merged-sha maker gate.

## Fresh post-declaration execution (all byte-identical to the kit)

- Maker `make_adoption_k16_415104.py` (adapted from the k15 maker
  `ae943543`; G0 pins, kit MANIFEST verify, G1 live C++ gate re-run
  GATE-PASS `85,15000000,2,3816042` with the live raw node-exact vs the
  published raw - wall_s 7 vs 8 host-dependent bookkeeping excluded, G2
  pillar re-parse with the DISCLOSED G2c wall_s-only scratch-pair
  adaptation, G2b batch-summary cross-check, G2d third_impl corroboration
  LOSS(2) nodes 4,434,972 / expansions 2,422,178 / ttOverwrites 522,118 /
  quads 95,670, legalDerived 85 == legalIn, G3 freshness, G4 quarantine +
  canonical safety, G5 increment, G6 hand-merge x3) run fresh x2 in-place
  AND once in a pristine fresh tree: MAKER-PASS every time, increment
  `182f805b` / manifest `06fac521` / merged `a0aeb868` / merge-audit
  `53d36455`/`355f2acb`/`8f768f6a` all byte-identical to the published kit.
- Hand-merge calibration lineage re-verified live on this host BEFORE the
  declaration, now FOUR pairs: k10 `4dced109` + k11 increment -> published
  k11 head `dd36b1df`; k12 `ad76f552` + k13 increment -> published k13 head
  `a53b5863`; k13 `a53b5863` + k14 increment -> published k14 head
  `2aa66d04`; k14 `2aa66d04` + k15 increment -> published k15 head
  `54aaa796` (all byte-exact).  The pinned merger s5_union_merge.py
  (90711961) remains NOT republished in main (amendment, superseded if a
  later lane republishes it).
- Gate binary rebuilt on this host from the pinned sources at commit
  `154f3b7a` (root `9193f5b6` / micro `5976935d` / quarantine `2e36d694`)
  with zig 0.13.0 tarball `d45312e6` (sha-verified) via
  `zig c++ -std=c++20 -O2`; host binary sha `5d1737bf` (bookkeeping).
- Battery `battery_k16_415104.py`: 10 cases (N1/N2/N3 manifest tamper
  no-repin, T1 kit-raws-vs-gate pair, T2 scratch-disclosed G2c, T3
  live-gate, T4 quarantine injection, T5 freshness with coherent BASE +
  batch-summary head-basis repin, T6 third-impl corroboration G2d) ALL
  fail-closed + clean control re-PASS with kitout byte-identical, in the
  pristine fresh tree (scratch pre-declaration log published in the kit
  scripts/tamper-battery-stdout.log sha `62bf1605`).
- DISCLOSED execution note: an intermediate in-place battery re-run after
  the kit docs (DECLARATION.md / README.md / MANIFEST-sha256.txt / scripts/)
  had been added to the working kitout directory reported
  "clean-control kitout byte-identical: False"; this was a workspace
  hygiene artifact of the battery's kitout-canonicalization (the
  comparison glob picked up the kit docs, which the maker never emits),
  NOT a gate failure - re-run in the pristine fresh tree (kitout = maker
  outputs only) it reports PASS with kitout byte-identical, and every
  maker-emitted artifact is byte-identical between the working tree, the
  fresh tree and the published kit.  No tamper case ever failed to be
  fail-closed.

## Census-side expectations inherited from the premeasure (to be
CONFIRMED by the follow-up flip-census reaudit Part, NOT claimed here)

ZERO class-status flips (census 34,334/186/39/390 unchanged); serving
class 12264 rank-1 unknown_now 26 -> 25 via its OWN row; graph-level
owner union of s5 415104 [12264, 12281, 12282, 30660] (only 12264 inside
the current 796-row closure ladder; only 12264 shared with the k15 row's
union; co-owners 12281 35->34, 12282 54->53, 30660 66->65, all
off-ladder, none crossing a ladder tie, hence ZERO ladder membership
churn and ZERO rank churn); worklist 64,231 -> 64,230 (new head s5
415105, key `1152921504606848033:8192`, legal 88; second s5 415106, key
`1152921504606848033:268435456`, legal 88; third s5 415107, key
`1152921504606848033:4`, legal 87); update8 resolved 309 -> 310 at index
125 inside baseline; joint greedy 43,163 -> 43,163 UNCHANGED (the FIRST
zero-change joint-greedy step of the chain); exactly 1 per-root reroute
(root 5, 2,858 -> 2,857).

## Resume

Next Part = k16 415104 15M adoption reaudit (single owner, flip-census):
BASE side = the k15 reaudit refresh outputs at head `54aaa796`, SCEN side
= the new head `a0aeb868`; pre-registered values from the premeasure
(commits `9990afa6` + `528a851e`), re-measured fresh at the adoption Part
head, never inherited as text (owner union re-measured at the frozen
graph per the k11 reaudit ERRATUM precedent).  Templates: k15 reaudit kit
`4a5ebc40` (refresh `37e164e1`, measurer, external battery).  Then the
next worklist-head probe k17 = s5 415105 (key `1152921504606848033:8192`,
legal 88, serving class 12264 ladder rank 1 unknown_now 25 after
adoption).

## Status guard

Adoption bookkeeping only; NO root verdict claimed or consumed.  The
standard 11x11 empty board: UNKNOWN.  All 19 central-reply roots:
UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair {100,108}:
UNKNOWN.  Every closure class (12264 included): UNKNOWN.  Nodes and
wall_s are bookkeeping.  This lane runs without access to the user's
computer (scheduled task); publication is via the GitHub API only.
