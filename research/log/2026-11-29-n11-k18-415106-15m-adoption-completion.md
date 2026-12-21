# Completion: n11 k18 415106 15M canonical LOSS-row adoption COMPLETE (2026-11-29)

Declaration `1516021f` (HEAD pin `6b64e6d6`), adoption kit
`b31a0a3e` (12 files: DECLARATION.md byte-identical to the canonical
declaration, README.md, MANIFEST-sha256.txt, adoption-manifest.json
`1b43423b`, increment `4a09696a` + merged head of record
`0efa02ca` + merge-audit x3 `ff917001`/`5816ced8`/`5fd54b86`,
scripts/make_adoption_k18_415106.py `45046683` +
scripts/battery_k18_415106.py `9f02a178` +
scripts/tamper-battery-stdout.log `65752034`).

## Head of record advance

BASE `5d4106a5...` (merged-exact-s5-chain-plus-k17-415105-15m-
20261129.cache, 6,925 rows WIN 234 / LOSS 6,691, published in
adoption kit `3107e06d`) + exactly 1 row
`s5verdict,1152921504606848033,268435456,5,2,2794769` (k18 s5 index
415106, legal 88, serving class 12264, LOSS(2) nodes 2,794,769 =
18.6% of the 15M budget - the TENTH worklist-head LOSS row of the
k01-k18 chain; WIN-stop did NOT fire) -> NEW head of record
`0efa02ca...` merged-exact-s5-chain-plus-k18-415106-15m-20261129.cache,
6,926 rows WIN 234 / LOSS 6,692 - byte-identical to the published
premeasure SCEN scratch cache (commit `6b64e6d6`), enforced by the
G6 expected-merged-sha maker gate (hand-merge amendment, six
calibrations k10->k11 / k12->k13 / k13->k14 / k14->k15 / k15->k16 /
k16->k17 all re-verified byte-exact live on this host).

## Verification (publish-then-execute, ZERO deviation)

- Fetch-back: all 12 published kit files downloaded from main and
  verified byte-exact at full length (merged cache 290,348 B
  included, cmp not truncated-read).
- Fresh post-declaration maker x2: MAKER-PASS every time with
  identical increment `4a09696a` / merged `0efa02ca` / manifest
  `1b43423b` / merge-audit `ff917001`/`5816ced8`/`5fd54b86`;
  kitout byte-identical across runs.  Scratch pre-declaration runs
  x2 + battery clean control matched the same shas.
- Battery ALL post-declaration: 10 cases (N1/N2/N3 manifest tamper
  no-repin, T1 kit-raws-vs-gate pair, T2 scratch-disclosed G2c,
  T3 live-gate, T4 quarantine, T5 freshness with coherent BASE +
  batch-summary repin, T6 third-impl corroboration G2d) ALL
  fail-closed + clean control re-PASS with kitout byte-identical.
- G1 live gate re-run inside every maker run: GATE-PASS
  88,15000000,2,2794769, live raw node-exact vs the published raw
  (gate sources pinned at commit `154f3b7a`, rebuilt with zig 0.13.0
  tarball `d45312e6` via `zig c++ -std=c++20 -O2`; host binary sha
  `5a79747c` bookkeeping; wall_s host-dependent bookkeeping
  excluded; all four cold passes byte-identical `04975a19`).
- G2d third-impl corroboration: third_impl.js `08ea958f` fresh pair
  LOSS(2) nodes 3,206,199 / expansions 1,825,665 / ttOverwrites
  66,792 / quads 95,670, legalDerived 88 == legalIn.

## Census-side expectations (pre-registered only, inherited from
premeasure 6b64e6d6, NOT claimed here)

ZERO class-status flips (census 34,334/186/39/390), serving class
12264 rank-1 unknown_now 24 -> 23 via its OWN row, graph owner
union [12264, 12324, 12333, 24629] (only 12264 inside the 796-row
closure ladder; co-owner drops 12324 106->105, 12333 112->111,
24629 106->105 in the full s4_cost frame, dual-frame
direct-superset arithmetic disclosed and re-measured at the
reaudit per the k17 precedent), ZERO ladder membership churn with
exactly ONE cell churn, worklist 64,229 -> 64,228 (new head s5
415107, key `1152921504606848033:4`, legal 87), update8 resolved
311 -> 312, joint greedy 43,163 UNCHANGED (third zero-change step),
exactly 1 per-root reroute (root 5, 2,856 -> 2,855).  To be
CONFIRMED by the follow-up flip-census reaudit Part.

## Next

k18 adoption reaudit Part (refresh 2-region clone + measurer +
battery-external + census-deltas, pre-registered values inherited
from premeasure `6b64e6d6`), then the next escalation k19 = s5
415107 (key `1152921504606848033:4`, legal 87, serving class 12264,
rank-1 unknown_now 23 after adoption).

## Status guard

Adoption bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair
{100,108}: UNKNOWN.  Every closure class (12264 included): UNKNOWN.
Nodes and wall_s are bookkeeping.  This lane runs without access
to the user's computer (scheduled task); publication is via the
GitHub API only.
