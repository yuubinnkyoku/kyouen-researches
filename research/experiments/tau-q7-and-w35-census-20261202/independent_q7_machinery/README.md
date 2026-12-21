# W(3,7) machinery for τ ∈ {53,54,55}: board, spreads, cap lemma, orbit reduction, k=53 CSP

Experiment date 2026-12-02. Directory
`research/experiments/tau-q7-and-w35-census-20261202/independent_q7_machinery/`.
Independent machinery (own board builder, own spread code, own DFS) for the q = 7 problem:
`τ(W(3,7)) ∈ {53,54,55}` (Klein–Metsch 2005 Thm 1.3 gives ≥ 53; the double-pencil theorem
K1483 gives ≤ q²+q−1 = 55).

Everything here was produced from coordinates in this directory; nothing is imported from
`w37-small-blocking-20261202/` or `w35-tau28-20261202/`. No git commit/push, no PDF/HTML.

## 1. Board (`build_q7.py` → `board_w37.txt`)

Points = 1-dim subspaces of F₇⁴, canonical representative = first nonzero coordinate 1,
point id = lexicographic rank of the canonical tuple. Lines = totally isotropic 2-spaces.
Form B(x,y) = x₀y₁−x₁y₀+x₂y₃−x₃y₂.

`board_w37.txt` = `400 400` then 400 rows of 8 point ids (task format).

Verified (`w37_geom.json`):

| invariant | value |
|---|---|
| points / lines | 400 / 400 |
| points per line, lines per point | 8, 8 |
| collinear pairs, each on exactly one line | 11200 = 400·56/2, multiplicity 1 |
| common neighbours of adjacent pairs (λ) | **6** for all 11200 pairs |
| common neighbours of non-adjacent pairs (μ) | **8** for all 68600 pairs |

So the collinearity graph is **srg(400, 56, 6, 8)**, exactly as required. (Note the physical
λ = q−1 = 6: two collinear points share the other 6 points of their unique line.)

All 400 points have 57-point perp (a PG(2,7)).

## 2. Spreads (`spreads.py` → `spreads.json`, `spread_w37.txt`)

A spread = 50 pairwise disjoint lines covering all 400 points (exact cover, DFS with MRV on
the uncovered points).

* **A spread exists**: lines
  `0 9 18 27 36 45 54 63 107 113 126 132 138 144 150 156 162 175 181 187 193 199 205 211
   224 230 236 242 248 254 260 273 279 285 291 297 303 309 322 328 334 340 346 352 358 371
   377 383 389 395`
  (verified: 50 lines, pairwise disjoint, union = all 400 points).
* **Every line lies in at least one spread**: checked for all 400 lines by completing each
  fixed line to a spread (400/400 succeeded, 56000 nodes total).
  This is what the cap lemma of §3 needs.
* **Counting.** The exact-cover enumeration of *all* spreads produced **1176 solutions**.
  This number is **not reconciled** with the group data of §5 (see the open discrepancy
  there); it is reported as "1176 enumerated solutions" rather than as a settled count.
  Note 1176 = 8·147, so it is consistent with 147 spreads per line and |Stab| = 117600.

## 3. Cap lemma (recorded, `q7_sweep.c` checks it on witnesses)

**Lemma.** Let S be a spread of W(3,q) and C a blocking set. The 50 spread lines partition
the point set and each meets C, hence

```
sum_{L in S} (|C cap L| - 1) = |C| - 50,        so  |C cap L| <= |C| - 49  for every L in S.
```

Because every line of W(3,7) lies in some spread (§2), the bound holds for **every** line:

```
|C cap L| <= |C| - 49        (|C| = 53 -> 4 ;  54 -> 5 ;  55 -> 6).
```

Check: the 55-point double-pencil witness of K1483 attains it — `MAX_LINE_HIT 6` and
`cap bound 6` in `q7_sweep` output for the m = 5 positive control.

Remark (used below): for a *fixed* spread the bound is automatically satisfied by the
decomposition C = T ∪ E of §4, because |E ∩ L| ≤ m always. So the cap lemma is a genuine
structural fact but not an extra pruning rule for k = 53.

## 4. Reduction for fixed extras (`q7_sweep.c`)

Fix a spread S. For a blocking C with |C| = 50 + m (m = 3 ↔ k = 53, m = 4 ↔ k = 54):

```
C = T u E,  T a transversal of S (exactly one point per spread class),
            E = C \ T,  |E| = m,  T(class(e)) != e for e in E.
```

(Choose T as one point per class *inside* C; the excess is Σ(|C∩Lᵢ|−1) = m.)
Every spread line is met by T. With E **fixed**, T must cover every *required* line =
non-spread line disjoint from E. A partial assignment covering all required lines always
extends to a full transversal (each class keeps ≥ 7 admissible points), so

```
CSP(E) satisfiable  <=>  a blocking set of size 50+m whose E-part is E exists.
```

Sweeping E over orbit representatives therefore decides size 50+m **completely**.

**Two prunes implemented.**
1. Cover propagation (as in the q = 5 pair-major DFS): `cnt[L]` = number of still-unassigned
   classes that could hit L; a required line reaching 0 unsatisfied kills the node.
2. **Capacity / waste prune.** A point lies on q+1 = 8 lines, exactly one of them its spread
   line, so a transversal point carries 7 *non-spread* line markers and T carries 350 of
   them; there are exactly 350 non-spread lines and all must end up covered. E contributes
   7m more markers, so the number of markers landing on an already covered line is at most
   (in fact exactly, for a solution) 7m. Waste is monotone, so **waste > 7m prunes**
   (21 for k = 53, 28 for k = 54). Consequence: T has at most 7m collinear pairs — T is a
   *near-ovoid*, and W(3,7) has no ovoid for odd q.

**Positive control.** The K1483 55-point double-pencil witness is blocking on this board
(0 of 400 lines missed, and its 5 excess points w.r.t. `spread_w37.txt` are
E = {71, 78, 85, 92, 99}). Running `q7_sweep ... single 5 71 78 85 92 99` returns
`status=FOUND`, `WITNESS n=55`, `VERIFY OK`, `MAX_LINE_HIT 6` in 48 s / 19M nodes. So the
whole pipeline (decomposition, DFS, verifier, cap check) is validated end to end.

## 5. Orbit reduction (`rebuild` of the q = 5 `pair_orbits.py` idea)

`stab_q7.c` enumerates spread-preserving similitudes: g is determined by its values on a
basis made of two spread lines, so enumerating (image line of L₀, ordered basis) ×
(image line of L₁, ordered basis) = 50·56·49·56 = 7 683 200 frames, keeping those with
B(Gx,Gy) = λB(x,y) (λ ≠ 0) and g(S) = S, gives point permutations. `stab_q7.bin` holds
**1302** such permutations (deduplicated, identity included).
`group_closure.c` closes them under composition; the four generators at indices 1, 7, 14, 56
generate a group of reported order 235 200. All four generators were independently checked
to be (i) bijections of the 400 points, (ii) **collinearity preserving** (g(adj(p)) =
adj(g(p)) for all p), (iii) spread preserving. Hence the group they generate acts by genuine
automorphisms of W(3,7) that fix the spread, and the orbit reduction is sound.

Orbit counts on m-subsets of the 400 points (`orbits_q7.c`):

| m | orbits (BFS with the 4 generators) | Burnside over the 235200-element set | C(400,m) |
|---:|---:|---:|---:|
| 1 | **1** | 1 | 400 |
| 2 | **9** | 10 | 79 800 |
| 3 | **86** | 96 | 10 586 800 |
| 4 | not enumerated (1.05·10⁹ subsets) | 5194 | 1 050 739 900 |
| 5 | – | 375 643 | 8.3·10¹⁰ |
| 6 | – | 25 149 144 | 5.5·10¹² |

The BFS numbers are the ones the sweep uses; they are exact orbit counts for the group
generated by the four verified generators, obtained by marking every visited subset, so the
86 triple orbits **partition all 10 586 800 triples**. For m = 4 only the Burnside value is
available (5194), plus a sampling check: 300 random 4-subsets hit 293 distinct orbits.

**Open discrepancy (flagged, not resolved).** The numbers do not close:
|PSp(4,7)| = 138 297 600; with 1176 spreads an orbit of 1176 gives |Stab| = 117 600 and
147 spreads through each line (integral, consistent), but the closure reports a group of
order 235 200, which would force ≤ 588 spreads and 73.5 spreads per line — impossible. The
Burnside column (96 triple orbits) vs the BFS column (86) is the same tension: the
235 200-element set appears to be larger than a genuine spread stabiliser. The 86-orbit
figure is the one that is *verified* (explicit BFS over all triples with four verified
automorphisms), so it is what the sweep uses; the exact spread count and the exact order of
the spread stabiliser should be re-derived before the orbit numbers are quoted as minimal.

## 6. k = 53 attack (`q7_sweep.c`, `reps_m3.txt`)

Sweep over the 86 triple orbits, 4 processes, uniform node cap. Per-orbit results are in
`sweep_a.txt` … `sweep_d.txt` with node counts and status.

**Status summary: see §7 (the run was still in progress at hand-off).** No 53-point blocking
set was found; every orbit reported TIMEOUT (node cap reached), i.e. **no orbit is decided
UNSAT**. The sweep therefore does *not* prove non-existence at k = 53; it is a partial
exploration with honest node counts.

Reproduce:

```sh
python build_q7.py                     # board + srg verification
python spreads.py                      # spread existence / 400-line completion
python write_side_files.py             # points_w37.txt, spread_w37.txt
gcc -O2 -o stab_q7.exe stab_q7.c && ./stab_q7.exe          # 1302 symmetries
gcc -O2 -o group_closure.exe group_closure.c && ./group_closure.exe
gcc -O2 -o orbits_q7.exe orbits_q7.c && ./orbits_q7.exe    # orbit counts, reps_m3.txt
gcc -O3 -o q7_sweep.exe q7_sweep.c
./q7_sweep.exe board_w37.txt spread_w37.txt single 5 71 78 85 92 99   # positive control
./q7_sweep.exe board_w37.txt spread_w37.txt batch 3 reps_m3.txt 0 86 2000000
```

## 7. Files

| file | role |
|---|---|
| `build_q7.py` | builds W(3,7) from coordinates, verifies srg(400,56,6,8), writes `board_w37.txt` |
| `w37_geom.json` | points + lines + all invariants |
| `points_w37.txt`, `spread_w37.txt` | plain-text side files for the C programs |
| `spreads.py`, `spreads.json` | spread existence, 400/400 line-completion, 1176 enumerated spreads |
| `stab_q7.c`, `stab_q7.bin` | 1302 spread-preserving similitudes (point permutations) |
| `group_closure.c` | closure of the permutations (reported order 235 200) |
| `orbits_q7.c`, `reps_m3.txt` | Burnside + BFS orbit counts; 86 triple representatives |
| `q7_sweep.c` | complete DFS for size 50+m with the two prunes; batch sweep mode |
| `q7_triple.c` | first single-shot version of the same DFS (superseded by `q7_sweep.c`) |
| `check_group.py`, `spread_orbit.c` | cross-checks of the group action on the spread |
| `sweep_a..d.txt` | per-orbit sweep logs: status + node counts |
| `control_E5.txt` | the 5 excess points of the K1483 55-point witness (positive control) |
