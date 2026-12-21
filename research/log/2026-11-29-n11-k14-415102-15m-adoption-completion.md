# Completion: n11 k14 415102 15M canonical LOSS-row adoption (2026-11-29)

Single-owner publish-then-execute, COMPLETE.  Declaration `22b9efce`
(in-kit DECLARATION.md, canonical log copy in the same commit), kit
`5785b832` (13 files: DECLARATION.md b57998f7 / README.md
ccedb56a / MANIFEST-sha256.txt / adoption-manifest b183f06b /
increment 17b2353f / merged 2aa66d04 / merge-audits
97bc30c1/15faafeb/86c5c13f / scripts maker bb0f930e + battery
b6000cdf + tamper log 5255224a) plus canonical log copy
research/log/2026-11-29-n11-k14-415102-15m-adoption-declaration.md
(byte-identical to the published declaration), all fetched back from
main and sha-verified byte-identical (curl + sha256sum + cmp).  The
290,161-byte merged head-of-record cache initially arrived truncated
at 64KB because the reader's default chunk limit cut the file during
push; it was repushed full in fix commit `6778fc57` and verified
end-to-end at 2aa66d04, no truncation (kit completion verified at
6778fc57).

## What was adopted

Exactly ONE row: k14 `1152921504615236641:0` (s5 index 415102, legal 92,
serving class 12264), LOSS(2) nodes 4,440,435 = 29.6% of the 15M budget -
the SIXTH worklist-head LOSS row of the k01-k14 chain (WIN-stop did NOT
fire).  The canonical head of record advances from
merged-exact-s5-chain-plus-k13-415101-15m-20261129.cache (a53b5863,
6,921 rows WIN 234 / LOSS 6,687) to
merged-exact-s5-chain-plus-k14-415102-15m-20261129.cache (2aa66d04,
6,922 rows WIN 234 / LOSS 6,688), byte-identical to the published
premeasure SCEN scratch cache (commit 51075bfc), enforced by the
G6-expected-sha maker gate (hand-merge AMENDMENT; merger s5_union_merge.py
not republished, calibration lineage k10->k11 dd36b1df, k11->k12
ad76f552 and k12->k13 a53b5863 all re-verified byte-exact on this host
before the declaration).

## Post-declaration verification (fresh, zero deviation)

- Maker run fresh post-declaration x2: MAKER-PASS every time,
  increment 17b2353f / merged 2aa66d04 / manifest b183f06b /
  merge-audit run1 97bc30c1 identical to the published kit; kitout
  byte-identical across runs (G1 live gate re-run GATE-PASS
  92,15000000,2,4440435 raws byte-identical 46094590 both runs).
- Pre-declaration disclosure (all in the kit): scratch maker x2
  MAKER-PASS with identical shas; battery 10 tamper cases (N1-N3
  manifest no-repin, T1 raws-vs-gate pair, T2 scratch-disclosed G2c,
  T3 live-gate, T4 quarantine, T5 freshness with coherent repin, T6
  third-impl G2d) ALL fail-closed + clean control re-PASS kitout
  byte-identical (tamper-battery-stdout.log 5255224a).
- Census-side expectations remain PRE-REGISTERED ONLY (from premeasure
  51075bfc): ZERO class-status flips (census 34,334/186/39/390),
  12264 rank-1 unknown_now 28 -> 27 via its OWN row, owner union
  [12264, 12277, 12278, 34336] (only 12264 on the closure ladder, and
  only 12264 shared with the k13 row's union [12264, 12275, 12276,
  34702]; co-owners 12277 108->107, 12278 111->110, 34336 110->109),
  update8 307 -> 308 at idx 123 (baseline position 12021), worklist
  64,233 -> 64,232 (new head s5 415103 key 1152921504623625249:0 legal
  78, second s5 415104 key 1152921504640402465:0 legal 85), joint
  greedy 43,170 -> 43,169 (root 5 only).  To be CONFIRMED by the
  follow-up flip-census reaudit Part, NOT claimed here.

## Next

k14 adoption reaudit (flip-census at the new head 2aa66d04, template
k13 reaudit kit c21f2a67), then k15 = s5 415103 (key
1152921504623625249:0, legal 78) at 15M.

## Status guard

Adoption bookkeeping only; NO root verdict claimed or consumed.  The
standard 11x11 empty board: UNKNOWN.  All 19 central-reply roots:
UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair {100,108}:
UNKNOWN.  Every closure class (12264 included): UNKNOWN.  Nodes and
wall_s are bookkeeping.  This lane runs without access to the user's
computer (scheduled task); publication is via the GitHub API only.
