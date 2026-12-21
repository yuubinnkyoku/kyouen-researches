# W(3,7) 3-safe sets: new lower bound K(3) >= 149 (independent_k3_push)

Date: 2026-12-02. Board: `research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt`
(400 points, 400 lines, every line 8 points, every point 8 lines: W(3,7) = GQ(7,7)).

A set `S` is **3-safe** iff every one of the 400 lines meets `S` in at most 3 points.

## Verdict

**K(3) >= 149.** Verified 3-safe sets of every size 143, 144, ..., 149 were found
(previously 142 was the best known):

| n | line histogram | deficit `1200-8n` | file |
|---|---|---|---|
| 149 | `{3: 392, 2: 8}` | 8 | `climbA_149.json` |
| 148 | `{3: 384, 2: 16}` | 16 | `climbA_148.json` |
| 147 | `{3: 376, 2: 24}` | 24 | `climbA_147.json` |
| 146 | `{3: 368, 2: 32}` | 32 | `climbA_146.json` |
| 145 | `{3: 360, 2: 40}` | 40 | `climbA_145.json` |
| 144 | `{3: 352, 2: 48}` | 48 | `climbA_144.json` |
| 143 | `{3: 344, 2: 56}` | 56 | `climbA_143.json` (= `wils62.json`) |

Every one of them is checked twice: by the search's own verifier
(`common.verify_set`, which cross-checks the two incidence tables) and by
`verify.py`, which re-parses the raw board text and recounts all 400 lines with
plain set intersections (no code shared with the search). All pass with
`max_line_count = 3`, `min_line_count = 2`, `incidence_sum = 8n`.

**n = 150 (a 3-ovoid: every line exactly 3) was not found.** From the 149-set it
is impossible by adding one point (0 free points, see below); many 30k-move
fixed-size search runs at n = 150 all ended with 7 overfull lines. This is a
heuristic statement): it is consistent with BLP Question 9.1 (no 3-ovoid for
q > 5) but does not prove it.

## 1. Exact counting facts (the reason 149 is so constrained)

Let `S` be 3-safe, `n = |S|`, `c_L = |S cap L|`. Counting incidences,

    sum_L c_L = 8n,        D(S) := sum_L (3 - c_L) = 1200 - 8n.

The **deficit is forced**: `D = 8(150-n)`. Consequences:

* `n = 150` (`D = 0`): every line exactly 3 — a 150-set *is* a 3-ovoid, nothing else.
* `n = 149` (`D = 8`): exactly 8 lines carry 2 points and 392 carry 3 (a line
  with <= 1 point would cost >= 2 of the 8 units). Equivalently for the
  complement `T` (`|T| = 251`, every line >= 5):
  `sum_L (|T cap L| - 5) = 8`, i.e. 392 lines meet `T` in exactly 5 and 8 in
  exactly 6. **A 3-ovoid minus one point is the special case in which the 8
  deficient lines are concurrent at the deleted point** (then adding it back
  gives a 3-ovoid). If they are not concurrent, adding back is impossible.
* `n = 148` (`D = 16`): 16 lines at 2, or 8 lines at 1, or mixtures.
* Locally: for `p in S` at most 16 points of `S` are collinear with `p`, and for
  `q not in S`, `q` is addable iff all 8 lines through `q` hold exactly 2 points
  of `S`; each such addition lowers the deficit by exactly 8.

Structure of the verified 149-set: its 8 deficient lines are
`[4, 110, 117, 124, 131, 138, 145, 152]` and they **are** concurrent — at point
**205**, which is *in* `S`. Each deficient line holds `205` plus exactly one
further point (`0, 261, 90, 203, 91, 265, 85, 199`). So this 149-set is **not**
"3-ovoid minus a point": the pencil centre is already used, and there is **no
free point at all** (checked: 0 points `q not in S` have all 8 lines <= 2).
Equivalently, deleting 205 gives a 148-set whose 16 deficient lines are the 8
pencil lines plus the 8 lines through the point 324 (which is exactly
`climbA_148.json` = `climbA_149.json` minus 324): the small sets form a nested
chain of pencils.

## 2. Calibration

`verify.py` (independent recount off the raw board) reproduces the two known
ladder37 objects exactly:

| object | expected | verified |
|---|---|---|
| 2-ovoid `m2_run_csp` | 100 points, every line exactly 2 | yes, `{2: 400}` |
| current witness `s3_set_142_run` | 142 points, `{3:336, 2:64}` | yes, 3-safe |

Both are stored re-verified as `seed100_2ovoid.json` / `seed142.json` and were
the starting points of the search.

**Warning for the rest of the repo.** Counting `|S cap L|` as
`bincount(LINES[S])` is *wrong* here: `LINES[S]` selects **rows** of the line
table, and this board's incidence matrix is **not symmetric**. The correct table
is the point->lines table, `bincount(INC[S])`. Every "3-safe" check in this
project must use the point->lines table (or a plain double loop over lines).
Two of my own first runs produced false positives from exactly this mistake
(plus a second one: passing *line* indices to the point->lines table when
selecting removal candidates).

## 3. Method

`tabu.py` — fixed-size tabu search, `|S| = n` fixed, minimising

    E(S) = wE * excess(S) - lowk(S),  excess = sum_L max(0, c_L-3),
                                      lowk   = #{L : c_L <= 2}.

The `lowk` term is what makes it work: at fixed `n`, `sum_L c_L = 8n` gives
`lowk <= 1200 + excess - 8n`, hence `E >= (wE-1)*excess - (1200-8n)`, so excess
reduction always pays at least `wE-1`, while `lowk` supplies a gradient on the
otherwise flat plateau (a valid `n`-set must have exactly `1200-8n` two-point
lines, so raising `lowk` is steering towards the target shape).

Exact O(1) swap delta (remove `r in S`, add `a not in S`), including the unique
shared line:

    d_excess = T2[a] - D4[r] - e3
    d_lowk   = K3[r] - K2[a] - e3 + k2
    T2[a] = #{lines of a with c>=3},  D4[r] = #{lines of r with c>=4}
    K2[a] = #{lines of a with c==2},  K3[r] = #{lines of r with c==3}
    e3 = [c_shared == 3], k2 = [c_shared == 2]   (0 for non-collinear pairs)

Neighbourhood: rows = points of overfull lines that belong to `S` (every
improving move has `D4[r] >= 1`, so it lives there), columns = points `a not in
S` with small `T2[a]` plus random padding. `--selftest` compares the delta
matrix with a brute-force recomputation (64 pairs per audit step, 0 mismatches).

`ils.py` — iterated local search that keeps `S` 3-safe at all times and
maximises `|S|`: drop `k` random points, *force-add* a cheap missing point `a`
(evicting one random point from each of `a`'s 3-point lines), then greedy refill
with points whose 8 lines all hold <= 2. This is what first reached 143
(237k iterations, 130 s, from the 142 seed). Greedy alone from empty gives 116;
plain fixed-`n` descent from random is far too slow because a random 143-set has
excess ~174.

`climb.py` — the actual climb: repeatedly run the tabu at `n = |cur| + 1` seeded
with the current set (plus one random extra point) and *independently* re-verify
every level off the raw text before accepting it and continuing.

## 4. Results

| run | start | result |
|---|---|---|
| ILS, seed 62, 130 s | 142-set | **143** (`{3:344, 2:56}`), 237k iterations |
| ILS, seeds 61/63/64/65 | 142 / 143 | 142, 143 (no further gain) |
| tabu n=144, 4 seeds | 143-set | **144** in 1.2k-2.2k moves (3 seeds) |
| `climb.py` seed 101 | 143-set | **145, 146, 147, 148, 149** (0-1 moves each), 150 failed |
| tabu n=143 from 142 (4 seeds, 250k moves each) | 142-set | excess 1-2, never 0 |
| tabu n=100 from random (calibration) | random | excess 2, 2-ovoid not reached |

Total moves: ~1.9M (250k x 4 at n=143, 80k x 3 at n=144, plus the ILS runs at
~1.5k it/s and the climb). 6 processes, ~40 min wall clock in total for the
decisive runs (the last 20 min of the budget produced 143..149).

The 145..149 steps needed 0-1 moves each *because* the 143/144 sets already
contain the nested pencils described in section 1: adding one point to a
149-set is impossible, but the chain of sets each has a pencil that can be
completed by one point.

## 5. Status of the ceiling

* `K(3) >= 149` (this experiment, verified).
* `K(3) <= 150` is trivial (a 150-set would need every line exactly 3).
* `150` (= 3-ovoid) is **not** decided here. All fixed-size searches at n=150
  ended with 7 overfull lines, and the 149-set has no free point, but that is
  only a heuristic failure. If a 3-ovoid exists it is a completely different
  global structure from the nested-pencil family found here.
* If a 3-ovoid (150) exists, every one of its 150 one-point deletions is a
  149-set whose 8 deficient lines are concurrent at the deleted point. The
  149-set found here has a different shape (the pencil centre is *inside* `S`),
  so it cannot be extended; it is not evidence about the existence of a 3-ovoid.

## 6. Files

| file | role |
|---|---|
| `common.py` | board parser + sanity checks (degrees 8, partial linear space), two-table counting, verification |
| `verify.py` | independent verifier: re-parses the raw text, recounts with plain set intersection |
| `tabu.py` | fixed-`n` tabu search (`wE*excess - lowk` energy), exact swap deltas, `--selftest` audit |
| `ils.py` | ILS on 3-safe sets, maximising `|S|` |
| `climb.py` | climb n -> n+1 with independent verification of every level |
| `climbA_143.json` ... `climbA_149.json` | **the verified witnesses** (143 = the ILS product `wils62.json`) |
| `wils62.json`, `wils63/64/65.json`, `wils61.json` | ILS outputs (143, 143, 143, 142) |
| `climbA_144.json` etc. | see the table in section 0 |
| `seed142.json`, `seed100_2ovoid.json` | the two ladder37 witnesses, re-verified, used as seeds |
| `w143_s*.json`, `w144_s*.json`, `wit_n143_s13.json`, `wit_2ovoid_found.json` | partial (non-witness) states from intermediate runs, kept as records of the failed attempts |
| `log_*.txt` | raw search logs |

Reproduce the headline result:

    python verify.py climbA_149.json          # independent check, max_line_count 3
    python climb.py --start wils62.json --top 150 --steps 30000 --seed 101
