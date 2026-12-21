# Completion: n11 k15 415103 15M canonical LOSS-row adoption (2026-11-29)

Single-owner publish-then-execute, COMPLETE.  Declaration `9ccab44e`
(in-kit DECLARATION.md, canonical log copy in the same commit),
premeasure `3606a1df`, kit `65c165a0` (12 files: DECLARATION.md
a3d84c49 / README.md 974510a3 / MANIFEST-sha256.txt / adoption-manifest
21241858 / increment d6aa2a1b / merged 54aaa796 / merge-audits
09519fd1 / 7ad79edc / 4dc38a43 / scripts maker ae943543 + battery
a3ae4a21 + tamper log 871c8b97), all fetched back from main and
sha-verified byte-identical at full length (curl + sha256sum + cmp; the
290,205-byte merged head-of-record cache was read chunked with an
in-run byte-length and sha256 assert before push, so this time NO
64KB truncation occurred and no fix commit was needed - the k14
lesson is now procedural).

## What was adopted

Exactly ONE row: k15 `1152921504623625249:0` (s5 index 415103, legal
78, serving class 12264), LOSS(2) nodes 2,042,919 = 13.6% of the 15M
budget - the SEVENTH consecutive worklist-head LOSS row of the k01-k15
chain (WIN-stop did NOT fire).  The canonical head of record advances
from merged-exact-s5-chain-plus-k14-415102-15m-20261129.cache
(2aa66d04, 6,922 rows WIN 234 / LOSS 6,688) to
merged-exact-s5-chain-plus-k15-415103-15m-20261129.cache (54aaa796,
6,923 rows WIN 234 / LOSS 6,689), byte-identical to the published
premeasure SCEN scratch cache (commit 3606a1df), enforced by the
G6-expected-sha maker gate (hand-merge AMENDMENT; calibration lineage
k10->k11 dd36b1df, k12->k13 a53b5863 and k13->k14 2aa66d04 all
re-verified live byte-exact on this host before the declaration).
Independent solver evidence for the row itself: GATE-PASS
`78,15000000,2,2042919` with raws `e12483ed` cold byte-identical x4
(third_impl LOSS nodes 2,308,800 / expansions 1,417,116 / tt 3,855 /
quads 95,670); the gate binary was rebuilt from pinned sources (zig
0.13.0, sha 2a36a50b host-dependent) and calibrated by byte-exact
reproduction of the k14 published raw `46094590` before use.

## Post-declaration verification (fresh, zero deviation)

- Maker run fresh post-declaration x2: MAKER-PASS every time,
  increment d6aa2a1b / merged 54aaa796 / manifest 21241858 /
  merge-audit run1 09519fd1 identical to the published kit; kitout
  byte-identical across runs.
- Pre-declaration disclosure (all in the kit): scratch maker x2
  MAKER-PASS with identical shas; battery 10 tamper cases (N1-N3
  manifest no-repin, T1 raws-vs-gate pair, T2 scratch-disclosed G2c,
  T3 live-gate, T4 quarantine, T5 freshness with coherent repin and
  the BASE-line / batch-summary rows patched 6922->6923 and
  6688->6689, T6 third-impl G2d) ALL fail-closed + clean control
  re-PASS kitout byte-identical (tamper-battery-stdout.log 871c8b97).
- Census-side expectations remain PRE-REGISTERED ONLY (from
  premeasure 3606a1df): ZERO class-status flips (census
  34,334/186/39/390), ladder 796 with the FIRST membership churn
  since k06 (rank-471 swap 32191-OUT / 12279-IN), serving 12264
  rank-1 unknown_now 27 -> 26, NEW graph-measured owner union
  [12264, 12279, 12280, 34055] (co-owner drops 98->97, 103->102,
  101->100; only 12264 on the closure ladder), update8 308 -> 309 at
  idx 124 (baseline position 12022), joint greedy 43,169 -> 43,163
  (first multi-item drop, -6; root 5 only 2,859 -> 2,858), worklist
  64,232 -> 64,231 with new head s5 415104 key 1152921504640402465:0
  legal 85, inputs 6,922 -> 6,923 (234/6,689), in_universe
  1,078 -> 1,079, known 1,101 -> 1,102.  To be CONFIRMED by the
  follow-up flip-census reaudit Part, NOT claimed here.

## Next

k15 adoption reaudit (flip-census at the new head 54aaa796, template
k14 reaudit kit 4d58ff6c; measurer adapted, external battery, refresh
x3), then k16 = s5 415104 (key 1152921504640402465:0, legal 85) at
15M.

## Status guard

Adoption bookkeeping only; NO root verdict claimed or consumed.  The
standard 11x11 empty board: UNKNOWN.  All 19 central-reply roots:
UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair {100,108}:
UNKNOWN.  Every closure class (12264 included): UNKNOWN.  Nodes and
wall_s are bookkeeping.  This lane runs without access to the user's
computer (scheduled task); publication is via the GitHub API only.
