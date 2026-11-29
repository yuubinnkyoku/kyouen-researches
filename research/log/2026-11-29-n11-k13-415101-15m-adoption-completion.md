# Completion: n11 k13 415101 15M canonical LOSS-row adoption (2026-11-29)

Single-owner publish-then-execute, COMPLETE.  Declaration `11be4796`
(at HEAD pin 548d959f), kit part A `eee95d36` (merged cache a53b5863
290117B + maker 7170fc3b + battery), battery typo fix `601f73f6`
(T5 6886/6887 -> 6686/6687; final battery sha eb4ab2dc, byte-verified
against the locally executed battery), kit part B `0362ef27` (README +
MANIFEST + adoption-manifest f053c967 + increment 5388a828 +
merge-audits caa5ba82/aab4493d/1eaafdda + battery log 8d1a4eba +
log-copy declaration).  12 kit files + the log copy, all fetched back
from main and sha-verified byte-identical (curl, full length - the
290,117-byte merged cache verified end-to-end, no truncation).

## What was adopted

Exactly ONE row: k13 `1152921504611042337:0` (s5 index 415101, legal 87,
serving class 12264), LOSS(2) nodes 3,565,863 = 23.8% of the 15M budget -
the FIFTH worklist-head LOSS row of the k01-k13 chain (WIN-stop did NOT
fire).  The canonical head of record advances from
merged-exact-s5-chain-plus-k12-415100-15m-20261129.cache (ad76f552,
6,920 rows WIN 234 / LOSS 6,686) to
merged-exact-s5-chain-plus-k13-415101-15m-20261129.cache (a53b5863,
6,921 rows WIN 234 / LOSS 6,687), byte-identical to the published
premeasure SCEN scratch cache (commit 548d959f), enforced by the
G6-expected-sha maker gate (hand-merge AMENDMENT; merger s5_union_merge.py
not republished, calibration lineage k10->k11 dd36b1df and k11->k12
ad76f552 both re-verified byte-exact on this host).

## Post-declaration verification (fresh, zero deviation)

- Maker run fresh post-declaration x2: MAKER-PASS every time,
  increment 5388a828 / merged a53b5863 / manifest f053c967 /
  merge-audit run1 caa5ba82 identical to the published kit; kitout
  byte-identical across runs (G1 live gate re-run GATE-PASS
  87,15000000,2,3565863 raws byte-identical dddafcc2 both runs).
- Pre-declaration disclosure (all in the kit): scratch maker x2
  MAKER-PASS with identical shas; battery 10 tamper cases (N1-N3
  manifest no-repin, T1 raws-vs-gate pair, T2 scratch-disclosed G2c,
  T3 live-gate, T4 quarantine, T5 freshness with coherent repin, T6
  third-impl G2d) ALL fail-closed + clean control re-PASS kitout
  byte-identical (tamper-battery-stdout.log 8d1a4eba).
- Census-side expectations remain PRE-REGISTERED ONLY (from premeasure
  548d959f): ZERO class-status flips, 12264 rank-1 unknown_now 29 -> 28
  via its OWN row, owner union [12264, 12275, 12276, 34702] (only
  12264 on the closure ladder; co-owners 12275 107->106, 12276
  111->110, 34702 107->106), update8 306 -> 307 at idx 122, worklist
  64,234 -> 64,233 (new head s5 415102 key 1152921504615236641:0 legal
  92, second s5 415103 key 1152921504623625249:0 legal 78), joint
  greedy 43,171 -> 43,170 (root 5 only).  To be CONFIRMED by the
  follow-up flip-census reaudit Part, NOT claimed here.

## Next

k13 adoption reaudit (flip-census at the new head a53b5863, template
k12 reaudit kit 5b6307d9), then k14 = s5 415102 (key
1152921504615236641:0, legal 92) at 15M.

## Status guard

Adoption bookkeeping only; NO root verdict claimed or consumed.  The
standard 11x11 empty board: UNKNOWN.  All 19 central-reply roots:
UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair {100,108}:
UNKNOWN.  Every closure class (12264 included): UNKNOWN.  Nodes and
wall_s are bookkeeping.  This lane runs without access to the user's
computer (scheduled task); publication is via the GitHub API only.
