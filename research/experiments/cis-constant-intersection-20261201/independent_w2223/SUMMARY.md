# Constant-intersection spectrum of W₂₂ = S(3,6,22) and W₂₃ = S(4,7,23)

Experiment: `research/experiments/cis-constant-intersection-20261201/independent_w2223/`
Boards read (never modified): `research/experiments/design-kyouen-witt-20261125/output/board_w22.txt`,
`board_w23.txt`. Format: line 1 = `v b`, then `b` lines `k p1 … pk` with 0-based point labels.

**Question.** For each `t = 0..k`, determine every point set `S ⊆ [v]` with
`|S ∩ B| = t` for **every** block `B` ("constant-intersection sets", CIS).

---

## 1. Result

| board | design | v | b | k | r | λ | rank(A) | spectrum | counts |
|---|---|---|---|---|---|---|---|---|---|
| W₂₂ | S(3,6,22) | 22 | 77 | 6 | 21 | 5 | **22** | **{0, 6}** | t=0: 1, t=6: 1, all others: 0 |
| W₂₃ | S(4,7,23) | 23 | 253 | 7 | 77 | 21 | **23** | **{0, 7}** | t=0: 1, t=7: 1, all others: 0 |

For both boards the only constant-intersection sets are the two trivial ones:

* `t = 0` → `S = ∅`
* `t = k` → `S = [v]` (the whole point set)

**No non-trivial constant-intersection set exists in either design**, for any `t`.

### W₂₂ — per-t table

| t | rank(A) | consistent | d_t = v − rank | unique rational solution | is 0/1? | #0/1 solutions | method |
|---|---|---|---|---|---|---|---|
| 0 | 22 | yes | 0 | 0·**1** | **yes** | **1** | DFS (23 nodes, complete) |
| 1 | 22 | yes | 0 | (1/6)·**1** | no | 0 | moment 1: \|S\| = 11/3 ∉ ℤ |
| 2 | 22 | yes | 0 | (2/6)·**1** | no | 0 | moment 1: \|S\| = 22/3 ∉ ℤ |
| 3 | 22 | yes | 0 | (3/6)·**1** = ½·**1** | no | 0 | DFS (69 nodes, complete) + exhaustive C(22,11) scan + moment 2 |
| 4 | 22 | yes | 0 | (4/6)·**1** | no | 0 | moment 1: \|S\| = 44/3 ∉ ℤ |
| 5 | 22 | yes | 0 | (5/6)·**1** | no | 0 | moment 1: \|S\| = 55/3 ∉ ℤ |
| 6 | 22 | yes | 0 | 1·**1** | **yes** | **1** | DFS (23 nodes, complete) |

### W₂₃ — per-t table

| t | rank(A) | consistent | d_t = v − rank | unique rational solution | is 0/1? | #0/1 solutions | method |
|---|---|---|---|---|---|---|---|
| 0 | 23 | yes | 0 | 0·**1** | **yes** | **1** | DFS (24 nodes, complete) |
| 1 | 23 | yes | 0 | (1/7)·**1** | no | 0 | moment 1: \|S\| = 23/7 ∉ ℤ |
| 2 | 23 | yes | 0 | (2/7)·**1** | no | 0 | moment 1: \|S\| = 46/7 ∉ ℤ |
| 3 | 23 | yes | 0 | (3/7)·**1** | no | 0 | moment 1: \|S\| = 69/7 ∉ ℤ |
| 4 | 23 | yes | 0 | (4/7)·**1** | no | 0 | moment 1: \|S\| = 92/7 ∉ ℤ |
| 5 | 23 | yes | 0 | (5/7)·**1** | no | 0 | moment 1: \|S\| = 115/7 ∉ ℤ |
| 6 | 23 | yes | 0 | (6/7)·**1** | no | 0 | moment 1: \|S\| = 138/7 ∉ ℤ |
| 7 | 23 | yes | 0 | 1·**1** | **yes** | **1** | DFS (24 nodes, complete) |

`**1**` = all-ones vector. In every case `d_t = 0`, i.e. the system `A x = t·1` is
**consistent with a unique rational solution** `x = (t/k)·1`, which is 0/1 exactly
for `t ∈ {0, k}`. There is therefore no `t` with `d_t > 0`, so
"kernel enumeration + filtering" degenerates to the empty kernel everywhere.

## 2. Why the answer is forced (structural reason)

Both boards are **2-designs with uniform replication** `r`, so

```
AᵀA = (r − λ) I + λ J     ⇒     det(AᵀA) = (r − λ)^(v−1) · r · k  > 0
```

`AᵀA` nonsingular ⇒ `rank_Q(A) = v` (full column rank) ⇒ `x ↦ Ax` is injective. Since
`x = (t/k)·1` always satisfies `A x = t·1` (every block has exactly `k` points), it is
the **unique** solution. This is confirmed exactly, not numerically:

| board | det(AᵀA) digits | det(AᵀA) == (r−λ)^(v−1)·r·k | rank(AᵀA) | rank_Q(A) |
|---|---|---|---|---|
| W₂₂ | 28 | yes (exact integer, Bareiss) | 22 | 22 |
| W₂₃ | 42 | yes (exact integer, Bareiss) | 23 | 23 |

So for **any** Steiner system / 2-design (`k < v`) the constant-intersection spectrum is
trivially `{0, k}` with one set each. Consequently `d_t = 0` for every `t` on both boards,
and step 4 of the task (enumerating 0/1 points of an affine space of dimension `d_t > 0`)
has no instances here — the DFS was nevertheless run on every `t` with integral `|S|`
to confirm the count independently of the linear algebra (all 4 cases agree:
`enum_matches_uniqueness = true` for the `t = 0` and `t = k` entries, and the DFS finds
0 solutions where the unique rational solution is not 0/1).

## 3. Moment (design) check — which `t` each moment kills

Parameters were re-derived from the board files (all `i`-subsets covered, counts uniform)
and agree with `λ_i = b·C(k,i)/C(v,i)`:

| board | r = λ₁ | λ₂ | λ₃ | λ₄ | design strength |
|---|---|---|---|---|---|
| W₂₂ | 21 | 5 | 1 | 3/19 (not integral) | **3** |
| W₂₃ | 77 | 21 | 5 | 1 | **4** |

Moment `i`: `Σ_B C(|S∩B|, i) = λ_i · C(|S|, i)`, valid for `i ≤ t` and `i ≤` strength.
`i = 1` gives `Σ_B |S∩B| = t·b = r·|S|`, i.e. `|S| = t·b/r`, which must be an integer.

### W₂₂ — `|S| = 11t/3`, λ₂ = 5, λ₃ = 1 (3-design)

| t | \|S\| = 11t/3 | moment 1 | moment 2 | moment 3 | verdict |
|---|---|---|---|---|---|
| 0 | 0 | ok (0 = 0) | ok (0 = 0) | ok (0 = 0) | **survives** |
| 1 | 11/3 ∉ ℤ | **killed** | — | — | excluded by moment 1 |
| 2 | 22/3 ∉ ℤ | **killed** | — | — | excluded by moment 1 |
| 3 | 11 | ok: 77·1 = 21·11 = 231 | **killed: 77·C(3,2)=231 ≠ 5·C(11,2)=275** | — | excluded by moment 2 |
| 4 | 44/3 ∉ ℤ | **killed** | — | — | excluded by moment 1 |
| 5 | 55/3 ∉ ℤ | **killed** | — | — | excluded by moment 1 |
| 6 | 22 | ok: 462 = 462 | ok: 1155 = 1155 | ok: 77·C(6,3)=1540 = 1·C(22,3)=1540 | **survives** |

### W₂₃ — `|S| = 23t/7`, λ₂ = 21, λ₃ = 5, λ₄ = 1 (4-design)

| t | \|S\| = 23t/7 | moment 1 | moments 2,3,4 | verdict |
|---|---|---|---|---|
| 0 | 0 | ok | ok, ok, ok (all 0 = 0) | **survives** |
| 1 | 23/7 ∉ ℤ | **killed** | — | excluded by moment 1 |
| 2 | 46/7 ∉ ℤ | **killed** | — | excluded by moment 1 |
| 3 | 69/7 ∉ ℤ | **killed** | — | excluded by moment 1 |
| 4 | 92/7 ∉ ℤ | **killed** | — | excluded by moment 1 |
| 5 | 115/7 ∉ ℤ | **killed** | — | excluded by moment 1 |
| 6 | 138/7 ∉ ℤ | **killed** | — | excluded by moment 1 |
| 7 | 23 | ok: 1771 = 1771 | ok 21·C(23,2)=5313 = 253·21; ok 5·C(23,3)=8855 = 253·35; ok 1·C(23,4)=8855 = 253·35 | **survives** |

**Verdicts.**
* W₂₂: moment 1 excludes `t = 1,2,4,5` (`|S| ∉ ℤ`); moment 2 excludes `t = 3`
  (231 ≠ 275 — the moment-1 integrality does *not* catch `t = 3`, so the second moment
  is genuinely needed here). `t = 0, 6` pass all three moments, matching the exact answer.
* W₂₃: moment 1 alone excludes **every** `t = 1..6` (`|S| = 23t/7 ∉ ℤ`). Moments 2, 3, 4
  exclude nothing beyond that — `t = 0, 7` pass all four moments, matching the exact answer.
* No `t` is killed by a moment that actually admits a solution (moments are necessary
  conditions, and here they are sharp on `{0,k}` and never "over-kill").

## 4. Independent validation (`validate.py`, 0 failures)

1. **V1** — 78 (random hypergraph, `t`) pairs with `v ≤ 9`, brute force over all `2^v`
   subsets vs. the DFS enumerator and the rational solver: exact agreement, including
   rank-deficient instances with `d_t > 0`. *(This check found and fixed a sign bug in the
   DFS undo path before the final run — the recorded numbers come from the corrected code.)*
2. **V2** — GF(p) ranks of `A`: W₂₂ → `{2:11, 3:21, 5..101:22}`, W₂₃ →
   `{2:12, 7:22, else 23}`; GF(101) equals the rational rank, and all p-ranks ≤ v as they
   must be. (The small-prime drops are the expected Witt-design p-ranks, e.g. W₂₃ mod 2 = 12
   matches the binary Golay code dimension — an extra sign that these are the genuine boards.)
3. **V3** — W₂₂, `t = 3`: **full exhaustive scan of all C(22,11) = 705 432** candidate
   sets, block-by-block: **0 hits** (1.3 s). Completely independent of DFS and linear algebra.
   The trivial solutions are also verified block by block.
4. **V4** — board sanity: block counts/sizes, every point degree `r`, `λ₂, λ₃, λ₄` uniform
   and equal to `b·C(k,i)/C(v,i)`, every `i`-subset covered — all match the claimed
   parameters of S(3,6,22) and S(4,7,23).

## 5. Files

| file | content |
|---|---|
| `cis_solve.py` | exact solver (Fractions): boards, `rank`, `A x = t·1`, DFS enumeration, moments; writes `result.json` |
| `validate.py` | 4 independent validations above; writes `validate_log.txt` |
| `result.json` | machine-readable result, keys per board: `v,b,k,r,lambda,rank_A,per_t,spectrum,counts,moment_check,seconds` (+ extras `b, det_ATA, …`) |
| `run_log.txt`, `validate_log.txt` | console logs of the final runs |

Reproduce: `python cis_solve.py` then `python validate.py` (both < 2 s total; the whole
task is far inside the 6-minute budget). No git commands were run and no existing file
was modified.

## 6. Caveat on "nontrivial" spectra

A non-trivial constant-intersection spectrum requires `rank_Q(A) < v`, i.e. a hypergraph
that is not a 2-design (or a 2-design with `r = λ`, a trivial "all blocks = whole set"
degenerate case). For Steiner systems the spectrum is *always* `{0, k}` by §2, so any
interesting CIS search must leave the Steiner/2-design class.
