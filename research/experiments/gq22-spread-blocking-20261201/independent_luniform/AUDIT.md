# AUDIT — uniform block size \(L\), \(s \ge L\) is degenerate

Audit date: 2026-12-01.  Target: the claim

> On a board \((P,\mathcal B)\) in which every block has the same size \(L\), the
> Kyouen parameter \(s \ge L\) is degenerate: every set \(S\) satisfies
> \(|S\cap B| \le s\) for all \(B\), hence every set is safe, the only maximal safe
> set is \(P\) itself, and \(\mathrm{Grundy}(S) = (|P|-|S|) \bmod 2\) for every \(S\)
> (a pure parity game with no decision content).

All board families audited here are finite, as in K1058/K1298.  The audit is
read-only with respect to the repository; the only new files are under
`research/experiments/gq22-spread-blocking-20261201/independent_luniform/`.

## 0. Verdict (short)

1. **The claim is mathematically true, and the proof is one line.**  For every
   \(B\) of size \(L\) and every \(S\subseteq P\),
   \(|S\cap B| \le |B| = L \le s\).  Hence the safe family is \(2^P\), every
   superset of a safe set is safe, the unique maximal safe set is \(P\), and
   every maximal play from \(S\) has exactly \(|P|-|S|\) moves.  By induction on
   \(|P|-|S|\), \(\mathrm{Grundy}(S) = \operatorname{mex}\{(|P|-|S|-1)\bmod 2\}
   = (|P|-|S|)\bmod 2\).  Base \(S=P\): no move, value \(0\).
2. **The repository's data agree.**  Exactly three named boards are recorded at
   \(s=L\): PG(2,2) \(s=3\) (\(L=3\)), AG(2,2) \(s=2\) (\(L=2\)), and W\(_{24}\)
   \(s=8\) (\(L=8\)).  In all three: safe \(=2^{|P|}\), the only maximal safe set
   is \(P\), and the recorded Grundy values obey the parity formula.
3. **No named board with \(s>L\) was found.**  The published auxiliary sweep of
   tiny uniform hypergraphs does contain \(s>L\) instances: 3,210 board
   instances with \(s\ge L\), all formula-checked with 0 violations (§4.3).
4. **Independent brute force confirms the claim** on PG(2,3) \(s=4\) and
   AG(2,3) \(s=3\) (all subsets), and additionally on the repo's W\(_{24}\)
   \(s=8\) board (all \(2^{24}\) subsets).
5. **The boundary \(s=L-1\) is different and is not degenerate.**  There
   safety is "no block is contained in \(S\)", equivalently the complement is a
   blocking set (K1365).  The full set \(P\) is then unsafe, and the maximal
   safe sizes are the complements of minimal blocking sets; Grundy values
   \(>1\) occur.  So the threshold \(s\ge L\) is sharp.

## 1. Board table

`uniform` means every block has exactly the listed size \(L\).  `s computed`
lists the s-parameter values for which a Grundy result (or an explicitly
recorded census/theorem-based solution) exists in the repository.  `K` is the
maximum safe size; after `K`, each `size (count)` entry lists one recorded
maximal-safe-set size and its multiplicity.  Paths are repo-relative.

### 1.1 Projective and affine planes

| board | \|P\| | L | uniform | s computed | K and maximal sizes (recorded) | primary record |
|---|---:|---:|---|---|---|---|
| PG(2,2) | 7 | 3 | yes | 2, 3 | s=2: K=4, 4 (7); s=3: K=7, 7 (1) | `research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json`; `research/experiments/projective-blocking-kyouen-20261125/output/grundy_pg2q2.txt` |
| PG(2,3) | 13 | 4 | yes | 2, 3 | s=2: K=4, 4 (234); s=3: K=9, 7 (234), 9 (13) | `research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json`; `research/experiments/projective-blocking-kyouen-20261125/output/grundy_pg2q3.txt` |
| PG(2,4) | 21 | 5 | yes | 2, 3, 4 | s=2: K=6, 6 (168); s=3: K=9, 7 (360), 9 (11,480); s=4: K=16, 12 (280), 13 (10,080), 14 (360), 16 (21) | `research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json`; `research/experiments/pg2q4-s3-20261128/output/pg2q4_s3_spectrum.json`; `research/experiments/s-parameter-kyouen-20261125/output/stats_pg2q4_s4.txt` |
| PG(2,5) | 31 | 6 | yes | 2, 3 | s=2: K=6, 6 (3,100); s=3: K=11, 9 (93,000), 10 (248,000), 11 (65,100) | `research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json`; `research/experiments/s-parameter-kyouen-20261125/output/grundy_pg2q5_s3.txt` |
| PG(2,7) | 57 | 8 | yes | 2 | K=8, 6 (625,632), 8 (16,758) | `research/experiments/pg2q7-cap-game-20261125/output/grundy_pg2q7_s2.txt` |
| PG(2,8) | 73 | 9 | yes | 2 (census + K1298) | K=10, 6 (2,060,352), 10 (32,704) | `research/experiments/pg2q8-cap-game-20261125/report.md` |
| PG(2,9) | 91 | 10 | yes | 2 (census only; no Grundy) | K=10, 6 (707,616), 7 (2,021,760), 8 (5,307,120), 10 (58,968) | `research/experiments/pg2q9-cap-game-20261125/output/census_pg2q9.txt` |
| AG(2,2) | 4 | 2 | yes | 2 | K=4, 4 (1) | `research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json` |
| AG(2,3) | 9 | 3 | yes | 2 | K=4, 4 (54) | `research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json` |
| AG(2,4) | 16 | 4 | yes | 2, 3 | s=2: K=6, 4 (120), 6 (48); s=3: K=9, 8 (120), 9 (1,120) | `research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json` |
| AG(2,5) | 25 | 5 | yes | 2, 3, 4 | s=2: K=6, 5 (600), 6 (1,000); s=3: K=11, 9 (12,500), 10 (28,000), 11 (9,000); s=4: K=16, 14 (1,500), 15 (6,600), 16 (28,375) | `research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json`; `research/experiments/ag2q5-s4-20261128/output/ag2q5_s4_gsize.json` |
| AG(2,7) | 49 | 7 | yes | 2 | K=8, 6 (271,656), 7 (2,352), 8 (6,174) | `research/experiments/pg2q7-cap-game-20261125/output/grundy_ag2q7_s2.txt` |
| AG(2,8) | 64 | 8 | yes | 2 (census + K1298) | K=10, 6 (959,616), 8 (20,160), 10 (12,544) | `research/experiments/pg2q8-cap-game-20261125/report.md` |
| AG(2,9) | 81 | 9 | yes | 2 | K=10, max sizes 6,7,8,9,10 | `research/experiments/ag2q9-cap-game-20261128/output/ag2q9_spectrum.json` |

Notes: the `grundy_general.json` file holds 11 games (AG(2,2..5) s=2,
AG(2,4)/AG(2,5) s=3, PG(2,2..5) s=2, PG(2,4) s=4).  PG(2,8)/AG(2,8) are
"census + K1298" solutions, not full DP; PG(2,9) s=2 has only the maximal-arc
census (the file records `SAFE 128917712` and the maximal sizes above), so no
Grundy distribution exists for it.

### 1.2 Steiner 3-designs (Witt designs and AG(d,2))

| board | \|P\| | L | uniform | s computed | K and maximal sizes (recorded) | primary record |
|---|---:|---:|---|---|---|---|
| AG(3,2) | 8 | 4 | yes | 3 | K=4, 4 (56) | `research/experiments/design-kyouen-witt-20261125/output/grundy_ag32.txt` |
| AG(4,2) | 16 | 4 | yes | 3 | K=6, 6 (448) | `research/experiments/design-kyouen-witt-20261125/output/grundy_ag42.txt` |
| W\(_{11}\) | 11 | 5 | yes | 3, 4 | s=3: K=3, 3 (165); s=4: K=6, 6 (66) | `research/experiments/design-kyouen-witt-20261125/output/grundy_w11_s3.txt`, `research/experiments/design-kyouen-witt-20261125/output/grundy_w11_s4.txt` |
| W\(_{12}\) | 12 | 6 | yes | 3, 4, 5 | s=3: K=3, 3 (220); s=4: K=4, 4 (495); s=5: K=6, 6 (792) | `research/experiments/design-kyouen-witt-20261125/output/grundy_w12_s3.txt`, `research/experiments/design-kyouen-witt-20261125/output/grundy_w12_s4.txt`, `research/experiments/design-kyouen-witt-20261125/output/grundy_w12_s5.txt` |
| W\(_{22}\) | 22 | 6 | yes | 2, 3, 4, 5 | s=2: K=2, 2 (231); s=3: K=7, 7 (352); s=4: K=10, 8 (61,050), 10 (616); s=5: K=15, 11 (1,344), 12 (22,176), 15 (352) | `research/experiments/design-parity-census-20261129/output/w22_s2_stats.txt`; `research/experiments/design-kyouen-witt-20261125/output/grundy_w22.txt`; `research/experiments/design-kyouen-witt-20261125/output/grundy_w22_s4.txt`; `research/experiments/design-kyouen-witt-20261125/output/grundy_w22_s5.txt` |
| W\(_{23}\) | 23 | 7 | yes | 3, 5, 6 | s=3: K=3, 3 (1,771); s=5: K=11, 9 (7,590), 11 (1,288); s=6: K=16, 12 (16,744), 16 (253) | `research/experiments/design-kyouen-witt-20261125/output/grundy_w23.txt`, `research/experiments/design-kyouen-witt-20261125/output/grundy_w23_s5.txt`, `research/experiments/design-kyouen-witt-20261125/output/grundy_w23_s6.txt` |
| W\(_{24}\) | 24 | 8 | yes | 1, 2, 3, 4, 5, 6, 7, **8** | s=1: K=1, 1 (24); s=2: K=2, 2 (276); s=3: K=3, 3 (2,024); s=4: K=4, 4 (10,626); s=5: K=6, 6 (113,344); s=6: K=12, 12 (2,576); s=7: K=13, 12 (1,020,096), 13 (30,912); s=8: K=24, 24 (1) | `research/experiments/design-kyouen-witt-20261125/output/grundy_w24_s1.txt` … `research/experiments/design-kyouen-witt-20261125/output/grundy_w24_s7.txt`; `research/experiments/witt-s-spectrum-20261125/output/spectrum.json`; s=8: `research/experiments/witt-s-spectrum-20261125/report.md` |

W\(_{24}\) \(s=8=L\) is the **only named board at \(s\ge L\) that is not a tiny
plane**, and it is recorded **analytically**, not by full DP: the report states
`s=8` safe \(=16,777,216\), maximal \(24\) (1), parity even, \(G(\emptyset)=0\),
misère 1, max Grundy 1, and explicitly says "s=8 は解析的（全集合が安全、K=24、
`Grundy=|S| mod 2`）で、全数計算はしていない。"  The machine-readable
`spectrum.json` contains only `s=2..7`; there is no `"8"` key.  See §4.2 for the
brute-force completion of this row.

### 1.3 Inversive (Miquelian) planes \(M(q)\)

All circles have \(L=q+1\) points and the game is the fixed parameter \(s=3\)
("no four concyclic"), so \(s=L-1\) only at \(q=3\).

| board | \|P\| | L | uniform | s computed | K (recorded) | primary record |
|---|---:|---:|---|---|---|---|
| M(3) | 10 | 4 | yes | 3 | K=5 | `research/experiments/finite-field-kyouen-20261120/output/grundy_q3.txt` |
| M(5) | 26 | 6 | yes | 3 | K=6 | `research/experiments/finite-field-kyouen-20261120/output/grundy_q5_recheck.txt` |
| M(7) | 50 | 8 | yes | 3 | K=6 | `research/experiments/finite-field-kyouen-20261120/output/grundy_q7.txt` |
| M(8) | 65 | 9 | yes | 3 | K=7 | `research/experiments/finite-field-kyouen-20261120/output/grundy_q8.txt` |
| M(9) | 82 | 10 | yes | 3 | K=9 | `research/experiments/finite-field-kyouen-20261120/output/grundy_q9.txt` |

### 1.4 The classical integer board

The classical Kyouen rule (K0001) has as blocks **all forbidden 4-point sets**
(collinear or concyclic), so every block has \(L=4\) and the game is the fixed
parameter \(s=3=L-1\).  It is therefore *never* in the degenerate regime; its
safe sets are exactly the sets containing no forbidden four, i.e. the
complements of blocking sets for the 4-uniform block family.

## 2. Consistency of the three recorded \(s=L\) cases

### 2.1 PG(2,2) \(s=3\) (\(|P|=7, L=3\))

`research/experiments/projective-blocking-kyouen-20261125/output/grundy_pg2q2.txt`
records verbatim:

```
POINTS 7
CIRCLES 7
SAFE 128
ROOT 1 0
SIZE 0 1 0 0
...
SIZE 7 1 1 1
GRUNDY 0 64
GRUNDY 1 64
```

* safe \(=128=2^7\): every set safe.
* maximal column is non-zero only at size 7, count 1: the unique maximal safe
  set is \(P\).
* the `SIZE` rows give `grundy0 = 0, 7, 0, 35, 0, 21, 0, 1` for sizes
  \(0,\dots,7\): \(G=1\) on all 64 even-size sets and \(G=0\) on all 64
  odd-size sets, i.e. \(G(S)=(7-|S|)\bmod 2\) for **every** \(S\).
* \(G(\emptyset)=1=(7-0)\bmod 2\).
* K1295 records the same row (`128`, `7 (1)`, `0:64, 1:64`).

### 2.2 AG(2,2) \(s=2\) (\(|P|=4, L=2\))

`research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json`
entry `AG2(2)_s2` records:

```
n=4, blocks=6, s=2, safe=16, max_size=4,
maximal_by_size={"4":1}, root_grundy=0,
grundy_dist={"0":8,"1":8}
```

* safe \(=16=2^4\): every set safe.
* unique maximal safe set is the full 4-set (count 1).
* the recorded aggregate `grundy_dist={"0":8,"1":8}` is exactly the even/odd
  subset split, consistent with \(G(S)=(4-|S|)\bmod 2\); this file records the
  aggregate rather than per-size values, so the per-position check is supplied
  by the independent DP in §4.4.
* \(G(\emptyset)=0=(4-0)\bmod 2\).
* K1300 row `AG(2,2) s2 | 4 | 2 | 16 | 4 | 4 (1) | 偶数 | 0 | 1 | 0:8, 1:8`.

### 2.3 W\(_{24}\) \(s=8\) (\(|P|=24, L=8\))

`research/experiments/witt-s-spectrum-20261125/report.md` (table and §2) records
for `s=8`: `16,777,216` safe, maximal `24 (1)`, parity even, \(G(\emptyset)=0\),
misère `1`, Grundy max `1`, and the analytic statement quoted in §1.2 above.
K1293 has the same row: `| 8 | 16,777,216 | 24 (1) | 偶数 | 0 | 1 | 1 |`.

* safe \(=16,777,216=2^{24}\): every set safe.
* unique maximal safe set is \(P\) (`24 (1)`).
* \(G(\emptyset)=0=(24-0)\bmod 2\); formula recorded as `Grundy=|S| mod 2`, which
  equals \((24-|S|)\bmod 2\) because 24 is even.
* The repo does not record the split \(G=0/G=1\).  This audit's brute force
  (§4.2) gives exactly \(8,388,608/8,388,608\), the parity split of \(2^{24}\).

**No named board with \(s>L\) exists in the repo data audited here.**  The
cross-s summary tables K1357 (s=3) and K1358 (all s) contain no row with
\(s\ge L\): their largest rows stop at \(L-1\) (PG(2,4) s=4 with L=5, AG(2,5)
s=4 with L=5, W\(_{22}\) s=5 with L=6, W\(_{23}\) s=6 with L=7, W\(_{24}\) s=7
with L=8).  K1358 also omits the W\(_{24}\) s=8 row and the two tiny planes.

## 3. The boundary \(s=L-1\) (sharpness)

At \(s=L-1\), for a block \(B\) of size \(L\),

\[
|S\cap B|\le L-1 \iff B\nsubseteq S.
\]

Writing \(C=P\setminus S\),

\[
B\nsubseteq S \iff B\cap C\neq\varnothing,
\]

so \(S\) is safe iff its complement \(C\) meets every block, i.e. \(C\) is a
blocking set (a transversal).  Inclusion reverses, so

\[
S\text{ maximal safe} \iff C\text{ minimal blocking}.
\]

This is exactly K1365 (`|S∩L| ≤ s ⇔ |C∩L| ≥ l−s` at \(s=l-1\)), and it is
confirmed numerically by K1364, K1366, K1367:

| board | L | s=L−1 | maximal safe sizes (counts) | complement = minimal blocking sizes | record |
|---|---:|---:|---|---|---|
| PG(2,3) | 4 | 3 | 7 (234), 9 (13) | 6 (234), 4 (13) | `research/experiments/projective-blocking-kyouen-20261125/output/grundy_pg2q3.txt`; K1295 |
| PG(2,4) | 5 | 4 | 16 (21), 14 (360), 13 (10,080), 12 (280) | 5 (21), 7 (360), 8 (10,080), 9 (280) | K1366 |
| AG(2,4) | 4 | 3 | 9 (1,120), 8 (120) | 7 (1,120), 8 (120) | K1367 |
| AG(2,5) | 5 | 4 | 16 (28,375), 15 (6,600), 14 (1,500) | 9 (28,375), 10 (6,600), 11 (1,500) | K1364 |

At \(s=L-1\) the full set \(P\) is **not** safe (every block is contained in it),
\(K<|P|\), maximal safe sizes vary, and Grundy values above 1 occur (AG(2,5)
s=4: max \(G=3\), distribution `{0:7,967,001, 1:7,919,925, 2:159,000,
3:204,000}`; PG(2,4) s=4: max \(G=3\); AG(2,4) s=3: max \(G=2\)).  Thus
\(s=L-1\) is not degenerate, and the \(s\ge L\) threshold is exactly where the
block family stops constraining the game.

## 4. Independent verification

All files and scripts for this section are in
`research/experiments/gq22-spread-blocking-20261201/independent_luniform/`.

### 4.1 Brute force on PG(2,3) \(s=4\) and AG(2,3) \(s=3\)

Boards were constructed from scratch over \(\mathbb F_3\) (PG(2,3): 13 points =
1D subspaces of \(\mathbb F_3^3\), 13 lines = 2D subspaces, each 4 points;
AG(2,3): 9 points, 12 affine lines, each 3 points).  The independently
constructed line sets are **identical** to the published board files
`research/experiments/projective-blocking-kyouen-20261125/output/board_pg2q3.txt` (13 blocks) and
`research/experiments/s-parameter-kyouen-20261125/output/board_ag2q3.txt` (12 blocks).

For every subset the script recomputes the safety predicate and the Grundy value
by descending-mask DP.

| board | \|P\| | L | s | subsets | safe | maximal safe | G=0 / G=1 | formula violations | G(∅) |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|
| **PG(2,3)** | 13 | 4 | **4** | 8,192 | 8,192 | **1** (only \(P\)) | 4,096 / 4,096 | **0** | 1 |
| **AG(2,3)** | 9 | 3 | **3** | 512 | 512 | **1** (only \(P\)) | 256 / 256 | **0** | 1 |
| PG(2,3) (extra) | 13 | 4 | 5 (>L) | 8,192 | 8,192 | 1 | 4,096 / 4,096 | 0 | 1 |
| AG(2,3) (extra) | 9 | 3 | 4 (>L) | 512 | 512 | 1 | 256 / 256 | 0 | 1 |

Against \((|P|-|S|)\bmod 2\): 0 violations in all four instances.  Raw numbers:
`output/bruteforce_results.json`.

### 4.2 Brute force on the repo's W\(_{24}\) \(s=8\) board

`w24_s8_bruteforce.c` reads
`research/experiments/design-kyouen-witt-20261125/output/board_w24.txt`
(24 points, 759 blocks), verifies every block has size 8 and runs the full
\(2^{24}\)-state DP.  Output:

```
board: n=24 blocks=759 block_sizes=8..8 uniform=1
safe_sets=16777216 (all subsets)
maximal_safe_sets=1
grundy_dist: g0=8388608 g1=8388608 g2=0 g3=0
root_grundy=0
formula_violations=0
result=PASS
```

This closes the analytic s=8 row of the repo: safe \(=2^{24}\), the unique
maximal safe set is \(P\), and \(G(S)=(24-|S|)\bmod 2\) for all \(2^{24}\)
subsets.

### 4.3 The published tiny-board sweep

`research/experiments/parity-characterization-20261125/report.md` enumerates all
k-uniform block families on \(n=4,5\) points (k=2,3,4, \(s=2,3\)) and records
8,360 boards / 5,263 parity-uniform / 0 violations in aggregate, without
separating the trivial \(s\ge L\) instances.  Regenerating exactly those
exhaustive families (`count_sweep_s_ge_L.py`) gives **3,210 board instances
with \(s\ge L=k\)**:

| family | instances with s≥L |
|---|---:|
| n=4, k=2 | 126 |
| n=4, k=3 | 15 |
| n=5, k=2 | 2,046 |
| n=5, k=3 | 1,023 |
| **total** | **3,210** |

A fresh DP on all 3,210 found 0 violations of "all sets safe", "unique maximal
set \(P\)", and \(G(S)=(|P|-|S|)\bmod 2\)
(`output/sweep_s_ge_L_count.json`).  The random mixed-size families of the same
sweep are not part of this count because the claim assumes a uniform block
size.

### 4.4 Cross-check of the repo rows by independent reconstruction

The same script reconstructs the repo's \(s=L\) and \(s=L-1\) small rows from
the published board files; every value matches the recorded engine output:

| row | recorded in repo | independent recomputation |
|---|---|---|
| PG(2,2) s=3 | 128 safe; 7 (1); G `0:64,1:64`; G(∅)=1 | identical |
| AG(2,2) s=2 | 16 safe; 4 (1); G `0:8,1:8`; G(∅)=0 | identical |
| PG(2,3) s=3 | 4,330 safe; 7 (234), 9 (13); G `0:2,184,1:2,146`; G(∅)=1 | identical |
| AG(2,3) s=2 | 172 safe; 4 (54); G `0:91,1:81`; G(∅)=0 | identical |

For PG(2,3) \(s=3\) and AG(2,3) \(s=2\) the script also checks **all** subsets
of the boundary equivalences: 0 mismatches for
`safe ⇔ no block inside ⇔ complement blocking`, and the complements of maximal
safe sets are exactly the minimal blocking sets (PG(2,3): 247 = 13 lines of size
4 + 234 six-sets; AG(2,3): 54 five-sets).

## 5. Evidence paths used

Knowledge items:

- `research/knowledge/items/K1298-parity-graded-grundy.md` — parity theorem and the local corollary.
- `research/knowledge/items/K1295-projective-blocking-kyouen.md` — PG(2,2) \(s=3\) row; PG(2,3) \(s=3\) row; blocking duality for \(q=3,4\).
- `research/knowledge/items/K1300-s-parameter-kyouen.md` — the 11-game table; AG(2,2) \(s=2\), AG(2,3) \(s=2\), AG(2,5) \(s=4\), PG(2,4) \(s=4\).
- `research/knowledge/items/K1293-design-kyouen-witt.md` — design table incl. W\(_{24}\) \(s=8\).
- `research/knowledge/items/K1343-w24-small-s-uniform-parity.md` — W\(_{24}\) \(s=1..6\).
- `research/knowledge/items/K1357-s3-maximal-parity-table.md`, `K1358-all-s-maximal-parity-table.md` — cross-s tables (no \(s\ge L\) row).
- `research/knowledge/items/K1340-pg2q4-s4-grundy-decomposition.md`, `K1341-w22-s5-grundy-decomposition.md`, `K1354-ag2q9-grundy-spectrum.md`, `K1355-pg2q4-s3-complete-spectrum.md`, `K1356-pg2q3-s3-complete-spectrum.md`, `K1364-ag2q5-s4-grundy-decomposition.md`, `K1381-w22-s4-game-uniform-parity.md`, `K1382-design-parity-census.md`.
- `research/knowledge/items/K1365-blocking-duality.md`, `K1366-pg2q4-maximal-blocking-duality.md`, `K1367-ag2q4-maximal-blocking-duality.md` — \(s=L-1\) duality.
- `research/knowledge/items/K1253-inversive-game-complete-grundy.md` — inversive planes.
- `research/knowledge/items/K0001-complete-call-rules.md` — classical 4-point block rule.
- `research/knowledge/items/K1058-finite-field-and-inversive-plane-boards.md` — game definition / §6 same-size case.

Experiment records (primary data):

- `research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json`, `research/experiments/s-parameter-kyouen-20261125/output/stats_pg2q4_s4.txt`, `research/experiments/s-parameter-kyouen-20261125/output/grundy_pg2q5_s3.txt`, `research/experiments/s-parameter-kyouen-20261125/output/board_ag2q2.txt`, `research/experiments/s-parameter-kyouen-20261125/output/board_ag2q3.txt`.
- `research/experiments/projective-blocking-kyouen-20261125/output/grundy_pg2q2.txt`, `research/experiments/projective-blocking-kyouen-20261125/output/grundy_pg2q3.txt`, `research/experiments/projective-blocking-kyouen-20261125/output/grundy_pg2q4.txt`, `research/experiments/projective-blocking-kyouen-20261125/output/board_pg2q2.txt`, `research/experiments/projective-blocking-kyouen-20261125/output/board_pg2q3.txt`.
- `research/experiments/pg2q3-s3-20261128/output/pg2q3_s3_spectrum.json`; `research/experiments/pg2q4-s3-20261128/output/pg2q4_s3_spectrum.json`.
- `research/experiments/ag2q5-s4-20261128/output/ag2q5_s4_gsize.json`, `research/experiments/ag2q5-s4-20261128/output/gsize_ag2q5_s4.txt`.
- `research/experiments/pg2q7-cap-game-20261125/output/grundy_pg2q7_s2.txt`, `research/experiments/pg2q7-cap-game-20261125/output/grundy_ag2q7_s2.txt`.
- `research/experiments/pg2q8-cap-game-20261125/report.md`; `research/experiments/pg2q9-cap-game-20261125/output/census_pg2q9.txt`; `research/experiments/ag2q9-cap-game-20261128/output/ag2q9_spectrum.json`.
- `research/experiments/design-kyouen-witt-20261125/output/grundy_ag32.txt`, `grundy_ag42.txt`, `grundy_w11_s3.txt`, `grundy_w11_s4.txt`, `grundy_w12_s3.txt`, `grundy_w12_s4.txt`, `grundy_w12_s5.txt`, `grundy_w22.txt`, `grundy_w22_s4.txt`, `grundy_w22_s5.txt`, `grundy_w23.txt`, `grundy_w23_s5.txt`, `grundy_w23_s6.txt`, `grundy_w24_s1.txt` … `grundy_w24_s7.txt`, `board_w24.txt`.
- `research/experiments/witt-s-spectrum-20261125/output/spectrum.json`, `report.md` (s=8 row).
- `research/experiments/design-parity-census-20261129/output/w22_s2_stats.txt`.
- `research/experiments/finite-field-kyouen-20261120/output/grundy_q3.txt`, `grundy_q5_recheck.txt`, `grundy_q7.txt`, `grundy_q8.txt`, `grundy_q9.txt`.
- `research/experiments/parity-characterization-20261125/report.md`, `output/verification.json` (aggregate of the tiny sweep).

This audit's files:

- `research/experiments/gq22-spread-blocking-20261201/independent_luniform/bruteforce_uniform.py`
- `research/experiments/gq22-spread-blocking-20261201/independent_luniform/w24_s8_bruteforce.c`
- `research/experiments/gq22-spread-blocking-20261201/independent_luniform/count_sweep_s_ge_L.py`
- `research/experiments/gq22-spread-blocking-20261201/independent_luniform/output/bruteforce_results.json`
- `research/experiments/gq22-spread-blocking-20261201/independent_luniform/output/sweep_s_ge_L_count.json`

## 6. Limits and caveats

- The claim is a theorem for **finite** boards.  For infinite \(P\) the game is
  not a finite impartial game and the Grundy/parity statement is not defined in
  the usual sense; all repo boards are finite.
- The phrase "no decision content" is informal.  There are still \(|P|-|S|\)
  choices at each step; what is true is that every move is legal, every play has
  the same length, and the outcome depends only on the parity of \(|P|-|S|\).
- The repo's W\(_{24}\) \(s=8\) row is analytic, not a full DP; the full DP was
  supplied by this audit.  The machine-readable `spectrum.json` has no s=8 key.
- There is no named \(s>L\) board in the repo; the 3,210 tiny uniform instances
  are the only \(s\ge L\) data beyond the three named s=L rows, and they are
  abstract hypergraphs rather than geometric boards.
