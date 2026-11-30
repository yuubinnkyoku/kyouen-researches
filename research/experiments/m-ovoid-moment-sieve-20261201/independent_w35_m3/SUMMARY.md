# 3-ovoids of W(3,5) = GQ(5,5) through a fixed point — exact enumeration

Date: 2026-12-01. Directory: `research/experiments/m-ovoid-moment-sieve-20261201/independent_w35_m3/`.
Machine: Windows, `gcc 15.2.0 -O2`, `python 3.12`, 16 cores. **No git commands were run; no existing file was modified.**

## 1. Answer

| quantity | value |
|---|---|
| **3-ovoids through the fixed point p = index 0** | **k = 302,900,000** |
| **implied total (point-transitivity), N = 2k** | **N = 605,800,000** |
| enumeration complete? | **yes** — all 1,000,000 starting configurations covered, 228/228 orbits |
| total CPU time | 128 s (35.8 s wall on 12 processes for the main run) |

The requested `3*k` (= 908,700,000) is **not** the right multiplier. Double counting incidences
`(3-ovoid, point)`: a 3-ovoid has 78 = 156/2 points, and W(3,5) has 156 points, so
`78·N = 156·k` gives **N = 2k**. Both values are in `result.json`
(`implied_total` = 2k, `implied_total_requested_3k` = 3k, with the derivation).

## 2. Board (independently rebuilt twice)

* points = the 156 one-dimensional subspaces of `F_5^4`, canonical representative (first nonzero
  coordinate = 1), `B(x,y) = x0y1 - x1y0 + x2y3 - x3y2`, `p = <e0> = (1,0,0,0)`.
* lines = totally isotropic 2-spaces = the 156 pairs `{i,j}` with `B(pi,pj)=0` closed under span.
* verified: 156 points, 156 lines, every point on 6 lines, every line with 6 points, every line
  totally isotropic, every collinear pair on exactly one common line, every point has exactly
  30 collinear partners and 31 points in its perp (the orthogonality graph is the collinearity graph).
* 3-ovoid = point set meeting every line in exactly 3 points (=> 78 points, 12-regular induced graph);
  in the literature these are the *hemisystems* of W(3,5), since (q+1)/2 = 3.

## 3. Method

1. The 6 lines through p are disjoint outside p, so each needs exactly 2 more points:
   `C(5,2)^6 = 10^6` starting configurations (the task text's `C(5,2)^6 = 15,625` is an arithmetic
   slip: C(5,2) = 10, so 10^6 = 1,000,000).
2. Each configuration is closed under unit propagation (line with count 3 => remaining free points
   OUT; line with count + free = 3 => free points IN; prune on count > 3 or count + free < 3) and
   then an exact DFS branching on a free point of the most constrained open line. Depth-first count,
   no enumeration of the ovoids themselves.
3. **Why the 10^6 loop is affordable:** `|PSp(4,5)_p| = |PSp(4,5)|/156 = 4,680,000/156 = 30,000`.
   The C program builds the point stabiliser from symplectic transvections
   `t_u(x) = x + B(x,u)u` (u in `e0^⊥`) plus diagonal elements fixing `p`, closes the permutation
   group, and **obtains order exactly 30,000** — i.e. the full point stabiliser, an independent check
   of the group construction. Its orbits on the 10^6 configurations are exactly **228**
   (sizes 300×2, 500×2, 600×4, 1000×8, 2000×8, 3000×84, 6000×120; they sum to 1,000,000).
   Because `g ∈ PSp(4,5)_p` maps 3-ovoids through p to 3-ovoids through p and configurations to
   configurations, **the count is constant on each orbit**, so
   `k = Σ_orbits |orbit| · count(representative)`, which is exact and only needs 228 DFS runs.

### Exactness argument
* A leaf of the DFS is a state in which every line already has 3 chosen points, so the IN-set is a
  3-ovoid (the incidence count then forces 78 points). Conversely every 3-ovoid through p that
  agrees with the configuration determines a unique DFS path, so it is counted once.
* Two distinct leaves cannot have the same IN-set (at the first divergence the branched point has
  different status), so no double counting.
* Every 3-ovoid through p restricts to exactly one of the 10^6 configurations, so the
  configuration loop partitions the solution set.

## 4. Checks performed

| check | outcome |
|---|---|
| board verification inside C (degrees, isotropic lines, unique line per collinear pair) | OK |
| C vs Python, two independent implementations (Python: bitmask propagation) | exact agreement |
| config 0: C count 0, DFS nodes 159,378 — Python count 0, nodes 159,378 | identical |
| config 5: C count 210, nodes 122,456 — Python count 210, nodes 122,456 | identical |
| invariant multiset for config 5 (25 signatures × 210 solutions) | C and Python multisets **identical** |
| every sampled solution has exactly 78 points, 468 collinear pairs, hist sum C(78,2)=3003 | OK (31,200 solutions) |
| orbit-invariance probe: 60 random configurations, counts grouped by orbit (oid) | consistent on every repeated orbit (181→440/440, 98→460/460, 73→355/355, 88→415/415, 139→345/345/345, 69→340/340, 14→275/275, 12→280/280, 3→0/0, …) |
| re-running the full count with invariants enabled | bit-identical totals |
| independent magnitude check: mean over the 60 probed *random* configurations = 310.6 vs exact mean 302.9 | agrees within sampling noise |
| group order | 30,000 = full point stabiliser ✔ |

## 5. Distribution over configurations

Per-configuration solution counts take 36 distinct values: 20 of the 228 orbits (≈ 3.9 % of the
1,000,000 configurations) have **no** solution at all, the rest range from 170 to 700
(most frequent: 340 and 210; mean 302.9). Full histogram in `result.json` →
`per_config_count_distribution`.

## 6. Invariant split

Exact split for a subsample of **31,200 solutions** (up to 150 consecutive solutions per
configuration-orbit, spread over all 228 orbits) — a full split would need ≈ 3 ms per solution,
i.e. ≈ 6 days for 3.03·10^8 solutions, so it is out of budget.

* Every sampled solution has **468** collinear pairs (induced graph 12-regular) and every
  common-neighbour histogram sums to 3003 — both forced by the 3-ovoid property.
* Collinear pairs always have exactly **1** common neighbour inside the ovoid; non-collinear pairs
  between 0 and 6.
* **Number of 4-cycles of the induced collinearity graph:** 35 distinct values in **[1596, 1980]**
  (35 classes for 31,200 solutions — the invariant is *not* coarse; the heaviest classes are 1710 →
  3109, 1668 → 2262, 1650 → 2069, 1728 → 1708).
* **Common-neighbour histogram:** 70 distinct classes (strictly finer than the 4-cycle count).
* Both splits are recorded in full in `result.json` → `invariant_split` (`by_4cycles`,
  `by_cn_histogram`).

## 7. Comparison with the literature's 2^13 = 8192

`N = 605,800,000`. Neither `N` nor `k = 302,900,000` is a multiple of 8192
(`N/8192 = 73950.195…`, `k mod 8192 = 800`). So:

* **compatible** in the weak sense only: a regulus partition really does give a genuine family of
  2^13 = 8192 3-ovoids, and 8192 ≪ 605,800,000, i.e. it is a valid lower-bound construction;
* but such a family would account for at most `8192/N = 0.00135 %` of all 3-ovoids, and the total is
  ≈ **73,950 × 8192**. Regulus-partition families therefore come nowhere near exhausting the
  3-ovoids of W(3,5), and 8192 is not a meaningful fraction or divisor of the count.

## 8. Files

| file | content |
|---|---|
| `m3.c` | standalone enumerator: board build + verification + per-configuration DFS (reference) |
| `m3g.c` | orbit-reduced enumerator (point stabiliser, orbit BFS, counting, invariants, probe modes) |
| `m3.exe`, `m3g.exe` | builds (`gcc -O2`) |
| `crosscheck.py` | independent Python implementation (bitmask propagation) + solution/invariant validation |
| `compare.py` | compares the C and Python signature multisets |
| `aggregate.py` | aggregates the per-orbit results |
| `make_result.py` | writes `result.json` |
| `result.json` | machine-readable result |
| `out_*.txt` | per-orbit counts, 12 workers (main run) |
| `inv_*.txt`, `sig_*.txt` | per-orbit counts with the invariant sample and its signatures |
| `probe_*.txt` | orbit-invariance probe (60 configurations) |
| `orbits.txt` | the 228 orbit representatives and sizes |
| `py_crosscheck.json`, `one5_c.txt`, `crosscheck_result.json` | C↔Python cross-check evidence |
| `aggregate.json` | aggregated counts, per-orbit table, all signatures |

### Reproduce

```powershell
gcc -O2 -o m3g.exe m3g.c
.\m3g.exe orbits                       # group order 30000, 228 orbits, sizes
# 12 workers, orbits split in stripes of 19:
.\m3g.exe count <lo> <hi> 600 out_<p>.txt            # exact counts
.\m3g.exe count <lo> <hi> 600 inv_<p>.txt 150 sig_<p>.txt   # + invariant sample
python aggregate.py; python make_result.py
python crosscheck.py 0 5; python compare.py
```
