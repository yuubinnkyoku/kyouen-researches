# Round32 task-152 — exact residual third completions of high-overlap known10080 cores

Scratch-only experiment. No tracked edits, no commits. Inputs were read from tracked
assets; every generated file is under `scratch/core-completion-round32` (well below 100 MB).

## Headline

* **Requested top ten cores (`overlap c = 76,72,68,67,65,64,63,62,61,60`) have exactly two
  completions each: the original known10080 endpoints `s` and `t`.**  After excluding the two
  known residuals `s\C` and `t\C`, CP-SAT reports `INFEASIBLE` for every one of the ten cores
  (0.002–0.006 s).  This is an exact solver negative for the fitted residual model, not a timeout.
* **Independent human-checkable proof for `c=76` (pair `(0,2)`):** there are exactly two
  completions, `P=t\s` and `N=s\t`, and no third.  See §2.
* As an extension, the same exact residual model was run on **all 69 lex-first witnesses** of
  K3542.  **8 cores have additional completions beyond `s,t`; 12 additional completion covers
  were found in total.**  69 cores = 43 exact `INFEASIBLE` + 6 exact enumerated `OPTIMAL`
  + 2 bounded `FEASIBLE` + 18 `UNKNOWN`; exact statuses were obtained for **49/69** cores.
* **9 of the 12 additional completions are other literal members of tracked `known10080`**
  (additional known covers containing the same core; not new covers).
* **3 of the 12 are valid 100-line, load-2 covers outside the literal tracked `known10080`
  list**: two completing the `c=23`, pair `(0,68)` core and one completing the `c=8`,
  pair `(0,2522)` core.  All three are non-B-fixed and have exact skew-common-neighbour profile
  `H_A = {0:2356,1:1664,2:456,3:72,4:2}`.  They were independently re-verified, and **all
  three hit tracked `known1428` under the tracked transvection walk** at steps 42,888 / 82,018 /
  177,752.  They are therefore **known Sp-orbit transports (existing orbit family), not new
  orbits, new profiles, or asymmetric discoveries**.  They are nevertheless new explicit
  cover words relative to the literal B-fixed 10080 list and are the first third/fourth/fifth
  completions outside that literal list found here.
* **No genuinely new orbit / new cover class was found.**

## 1. Objects and exact residual model

Inputs (read-only, SHA-256 in `results/input_hashes.txt`):

* tracked `w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json`:
  10,080 distinct literal known10080 masks;
* tracked `w37-covertrade-catalogue-round31-20261227/witnesses.json`: the lexicographically
  first pair `(s_index,t_index)` for each of the 69 available nonzero overlaps;
* canonical W(3,7) geometry rebuilt via tracked `quotient.geometry(7)` + `common.get_geom()`,
  and independently via tracked `wplane.build(7)` (`scripts/independent_verify.py`);
* tracked `N.npy`, `H.npy`, `line_perm_B.npy` from `w37-bminus-round24-20261227/out`.

For each witness pair let `s,t` be the masks, `c=|s∩t|=overlap`, `C=s∩t` (the core, `c` lines),
`r=100-c`, and `d_p = 2 - inc_C(p)` the remaining point demand.  Any 2-cover `U` containing
all lines of `C` has `U = C ∪ X` with `X` a set of `r` lines outside `C`; necessarily every
`X` line avoids all saturated points (`d_p=0`) and satisfies

```
sum_{l ∈ X, p ∈ l} 1 = d_p        for every point p with d_p > 0,
|X| = r.
```

Conversely any such `X` gives a 100-line load-2 cover.  The candidate lines are all non-core
lines containing no `d_p=0` point.  The two known completions are `X=N=s\C` and `X=P=t\C`.
The CP-SAT model (`scripts/solve_cores.py`) uses one Boolean per candidate line, the 400 point
equations (only active points), `sum x = r`, and the two exclusion clauses

```
sum_{l∈N} x_l <= r-1,      sum_{l∈P} x_l <= r-1,
```

which forbid exactly the two known `r`-subsets.  All solutions returned are validated from
scratch by `scripts/validate_completions.py` and `scripts/independent_verify.py`.
`common.verify` is a trade-equality verifier, not a cover-load verifier; here the cover
certificate is instead explicit: 100 distinct lines, manual clean-room point incidence
`2` at all 400 points, tracked `N.npy` column sums `2`, residual loads equal `d` exactly,
containment of the core, and membership checks.

## 2. `c=76`, pair `(0,2)`: elementary proof of exactly two completions

For `c=76`, `r=24`: `d_p∈{0,1}` only, with 192 points of demand 1 and 208 saturated points.
Eligible lines are 48 lines, each covering 8 demand-1 points.  Each demand-1 point lies on
exactly 2 eligible lines, so it gives an inequality `x_a + x_b = 1` between those two line
variables.  Form the graph on the 48 eligible lines with one edge per demand-1 point.
Computed in `scripts/c76_colorproof.py`:

* 48 vertices, 192 edges, **one connected component**, bipartite;
* the two colour classes each have 24 lines and are exactly `P=t\s` and `N=s\t`.

A feasible residual is a 0/1 assignment making the endpoints of every edge different.
A connected bipartite graph has exactly 2 such assignments (the two colourings), so the only
completions of this core are `s=C∪N` and `t=C∪P`.  The independent CP-SAT `INFEASIBLE`
result for `c=76` agrees.

## 3. Controls and a caught pilot pitfall

**Caught invalid pilot.**  The first pilot omitted OR-Tools' `enumerate_all_solutions=True`.
With callback enumeration off, CP-SAT returned only one of the two known residuals (and with
multiple workers printed a duplicate), which produced a spurious `INFEASIBLE` at 0.003 s and a
misleading duplicate-solution log.  These superseded files are archived under
`logs/superseded_pilots/` and must not be used.  Root flagged the suspicious output; the cause
was isolated in `scripts/debug_enum.py` and `scripts/debug_exclusions.py`.  All results quoted
in this report use `--enumerate --workers 1` (the script now refuses multi-worker enumeration).

**Positive controls.**  With the two known residuals *allowed*, c=76,72,68,67,65,64,63,62,61,60
each return exactly **2 solutions**, distinct, and exactly equal to `N=s\C` and `P=t\C`
(`results/control_include_known_top10_enum_30s.json`; earlier first-five run in
`results/control_include_known_enum_30s.json`).  The clean-room verifier additionally
cross-checked both known residuals as valid covers for all 69 cores (138 controls).

**Single-exclusion controls** (`logs/debug_exclusions.log`, first ten cores):

| exclusion | result |
|---|---|
| none | `OPTIMAL`, 2 solutions = `N`, `P` |
| exclude `N` only | `OPTIMAL`, 1 solution = `P` |
| exclude `P` only | `OPTIMAL`, 1 solution = `N` |
| exclude both | `INFEASIBLE`, 0 solutions |

The both-excluded result is unchanged with presolve disabled (1–2 branches only), so it is not
an artifact of presolve.  As an extra check, c=76 has the direct proof of §2.

## 4. Results by core (69 lex-first witnesses)

Each row's residual model was run with `max_time=60 s` for the top ten and `15 s` for the
remaining 59, single worker, enumeration on, at most 10 solutions, both known residuals
excluded.  Full machine-readable statuses and solution lines are in
`results/status_by_core.json` / `.tsv`, `results/third_top10_enum_60s.json`,
`results/third_remaining59_enum_15s.json`.

| status | count | overlap cores `c` (descending) | meaning |
|---|---:|---|---|
| `INFEASIBLE` | 43 | 76,72,68,67,65,64,63,62,61,60,59,58,57,56,55,54,53,51,50,49,48,47,46,45,44,43,42,41,40,39,38,37,36,34,33,31,30,29,27,26,24,22,19 | exact: **no** completion other than the two known residuals |
| `OPTIMAL` | 6 | 52,35,32,28,25,23 | exact: all additional completions enumerated (1–3 each) |
| `FEASIBLE` | 2 | 21,8 | bounded: ≥1 additional completion found, enumeration incomplete at 15 s |
| `UNKNOWN` | 18 | 20,18,17,16,15,14,13,12,11,10,9,7,6,5,4,3,2,1 | bounded timeout, no verdict/no additional found |

**Exact statuses: 49/69 cores (43 `INFEASIBLE` + 6 `OPTIMAL`).**  The 2 `FEASIBLE` and 18
`UNKNOWN` results are time-bounded and are **not** negative proofs.

### 4.1 Top ten requested cores: exactly the two known completions

`c=76,72,68,67,65,64,63,62,61,60`: excluded-both `INFEASIBLE` (0.002–0.006 s; c=76 direct proof
§2).  Total completions of each core: exactly 2, namely `s` and `t`.  Positive controls for
the same ten: exactly those two distinct residuals, `OPTIMAL`.

### 4.2 Cores with additional completions (all found solutions)

`N` and `P` are the two original endpoints (always present but excluded from this table).

| `c` | lex pair | `r` | CP-SAT status | additional completions beyond `s,t` | classification |
|---:|---|---:|---|---:|---|
| 52 | (0,423) | 48 | `OPTIMAL` complete, 0.074 s | 2 | literal known10080 indices **421**, **2** |
| 35 | (0,39) | 65 | `OPTIMAL` complete, 0.018 s | 1 | literal known10080 index **80** |
| 32 | (0,11) | 68 | `OPTIMAL` complete, 0.361 s | 2 | literal known10080 indices **9**, **2** |
| 28 | (0,17) | 72 | `OPTIMAL` complete, 0.438 s | 1 | literal known10080 index **62** |
| 25 | (0,15) | 75 | `OPTIMAL` complete, 7.282 s | 1 | literal known10080 index **2** |
| 23 | (0,68) | 77 | `OPTIMAL` complete, 7.321 s | 3 | **outside** known10080 (H_A, hit 42,888); literal known10080 index **20**; **outside** known10080 (H_A, hit 82,018) |
| 21 | (0,119) | 79 | `FEASIBLE` bounded 15.003 s | ≥1 (1 seen) | literal known10080 index **2**; enumeration incomplete |
| 8 | (0,2522) | 92 | `FEASIBLE` bounded 15.004 s | ≥1 (1 seen) | **outside** known10080 (H_A, hit 177,752); enumeration incomplete |

All other 61 cores: either exact two-only (remaining `INFEASIBLE` cores) or `UNKNOWN` with no
additional completion found in the bound.

### 4.3 Additional completions that are literal `known10080` covers (9)

These are **not new covers**.  They show that for those cores there are more than two known
covers containing the whole core.  Clean-room certificate: 100 distinct lines, load 2 at all
400 points, B-fixed, literal mask appears in the tracked 10,080 list at the stated index.
Hex masks, SHA-256 and index are in `results/additional_known10080_completions.json`.

| `c` | lex pair | known10080 index | B-fixed | mask SHA-256 (first 16) |
|---:|---|---:|---|---|
| 52 | (0,423) | 421 | true | `229d74a07570284c` |
| 52 | (0,423) | 2 | true | `f55740dd4c8086e7` |
| 35 | (0,39) | 80 | true | `0648449dc52dd05e` |
| 32 | (0,11) | 9 | true | `c25a494988c316c6` |
| 32 | (0,11) | 2 | true | `f55740dd4c8086e7` |
| 28 | (0,17) | 62 | true | `4fe9f94dfd7c4f03` |
| 25 | (0,15) | 2 | true | `f55740dd4c8086e7` |
| 23 | (0,68) | 20 | true | `09363963e304a821` |
| 21 | (0,119) | 2 | true | `f55740dd4c8086e7` |

(The same literal mask, known index 2, occurs as an additional completion of five cores.)

### 4.4 The three valid non-B-fixed covers outside literal `known10080`

All three have profile `H_A`, are non-B-fixed, and hit `known1428`.  Full lines, hashes,
B-diagnostics and walk terminal data are in `results/candidates_new_explicit.json`.

| id | core `(c,pair)` | residual `r` | U mask hex (100 hex digits) | mask SHA-256 |
|---|---|---:|---|---|
| A1 | (23,(0,68)) | 77 | `02105219141204111112182610028233009288020a908621181014300a30182805140543220201380605241680c820d16024` | `4d8fb36941db84ec70720c5c5f3c1942592784b7150a1602b3f34c3ac6fc6a6f` |
| A2 | (23,(0,68)) | 77 | `02406415048308045110982500828461209280820a9084a1120114500630182025051149204042230903c0321240b050e0c0` | `6a48c6bd7ca646c616efe5374aa55f2b3f16d275074540f88a774895005dbcd2` |
| A3 | (8,(0,2522)) | 92 | `8204424a088a60021092882512020340c600a860049019811841023082a08c22004a0949822080249211c1121280a8513014` | `7505fb9be1704fcc136b3a86042be00954169b262b8592b324b5db5019b63fa4` |

Verified facts (all true in `results/independent_verification.json` and `results/validation_raw.json`):

* `|U|=100`, 100 distinct lines in 0..399, `C⊂U`, residual `X=U\C` has size `r`, all X loads
  equal `d=2-inc_C`; manual clean-room `wplane` incidence gives load exactly 2 at all 400
  points; tracked `N.npy` column sums also exactly 2; tracked H/geometry cross-checks pass.
* U is **not** in the literal tracked `known10080` set.
* U is **not** B-fixed under tracked `line_perm_B.npy` (fixed lines selected / mixed B-pairs /
  both-selected pairs / neither pairs): A1,A2 = (5,43,26,127); A3 = (2,40,29,127).
* Exact skew-common-neighbour histogram over non-intersecting line pairs = ordered JSON
  `{"0":2356,"1":1664,"2":456,"3":72,"4":2}` = known `H_A` for all three.
* No claims about a separate "metabolites" table: that term was not found in the tracked
  repository text; the B-fixed/mixed-pair invariants and literal memberships above are the
  membership/property diagnostics performed.

**Orbit membership (decisive for novelty).**  Tracked `w37-cegar-asym-round19-20261226/src/spwalk.c`
(SHA-256 `12bd1d09…1c18d1`) was compiled to `bin/spwalk.exe` (build artifact hash in
`results/input_hashes.txt`) and run with tracked `transvections.bin` (SHA-256 `864964c9…0417b1`,
2,400 permutations, agreeing with tracked meta), tracked `known1428_hex.txt` (SHA-256
`ebfdd531…594b`, 1,428 literal masks) and cap 20,000,000 steps, seed 180300, 16 threads
(`results/spwalk_membership.tsv`, `logs/spwalk_membership.err`):

| id | starting cover index | hit step | terminal in literal known1428 | terminal load 2 |
|---|---:|---:|---|---|
| A1 | 0 | **42,888** | true | true |
| A2 | 1 | **82,018** | true | true |
| A3 | 2 | **177,752** | true | true |

A hit gives an invertible product of symplectic transvections sending U to a literal
`known1428 ⊂ known10080` mask.  Hence each U is an Sp-transport of a known-orbit cover:
**existing orbit family, not new orbit/asymmetric**.  Their explicit non-membership in the
literal B-fixed 10080 list is consistent with them being non-B-fixed transports.

## 5. Meaning and limits

* Exact negative for the ten requested high-overlap cores: each has only the defining pair of
  known10080 completions.  This is conditional on the exact residual encoding (lines are
  subsets of the 400 canonical W(3,7) lines; every 2-cover containing C is such a residual).
* Extension to all 69 lex-first cores shows recombination of high-overlap known pairs does
  produce additional completions once `c≤52`, including known10080 members and non-B-fixed
  known-orbit covers.  It produced no outside-known-orbit/new-profile cover.
* Only the 69 **lex-first** witness pairs are treated.  The 50,798,160 known pairs and other
  cores (including cores not equal to an intersection of a known pair) are not exhausted.
* `c=21` and `c=8` are lower bounds only; 18 cores are `UNKNOWN`; no timeout is reported as an
  impossibility.  No DRAT/LRAT proof was generated; exact statuses are CP-SAT solver statuses
  for these small exact models, backed for c=76 by the independent argument of §2.
* The three outside-literal covers are known-orbit transports, not new orbit/profile/asymmetric
  discoveries; no new 2-cover orbit, Y0-disjoint cover, or new family is claimed.

## 6. Reproduce

From repository root (Python 3.12.13, OR-Tools 9.15.6755, NumPy 2.5.1):

```powershell
python scratch/core-completion-round32/scripts/explore.py
python scratch/core-completion-round32/scripts/c76_colorproof.py
python scratch/core-completion-round32/scripts/solve_cores.py --cores 76,72,68,67,65,64,63,62,61,60 --time 60 --workers 1 --enumerate --out scratch/core-completion-round32/results/third_top10_enum_60s.json
python scratch/core-completion-round32/scripts/solve_cores.py --cores 76,72,68,67,65,64,63,62,61,60 --time 30 --workers 1 --enumerate --include-known --out scratch/core-completion-round32/results/control_include_known_top10_enum_30s.json
python scratch/core-completion-round32/scripts/solve_cores.py --cores 59,58,57,56,55,54,53,52,51,50,49,48,47,46,45,44,43,42,41,40,39,38,37,36,35,34,33,32,31,30,29,28,27,26,25,24,23,22,21,20,19,18,17,16,15,14,13,12,11,10,9,8,7,6,5,4,3,2,1 --time 15 --workers 1 --enumerate --max-solutions 10 --out scratch/core-completion-round32/results/third_remaining59_enum_15s.json
python scratch/core-completion-round32/scripts/validate_completions.py
gcc -O3 -march=native -fopenmp -o scratch/core-completion-round32/bin/spwalk.exe research/experiments/w37-cegar-asym-round19-20261226/src/spwalk.c
scratch/core-completion-round32/bin/spwalk.exe research/experiments/w37-cegar-asym-round19-20261226/out/transvections.bin research/experiments/w37-orbit-flips-round27-20261227/out/known1428_hex.txt scratch/core-completion-round32/results/outside_known_covers_hex.txt 20000000 180300 16
python scratch/core-completion-round32/scripts/finalize_candidates.py
python scratch/core-completion-round32/scripts/independent_verify.py
```

`--enumerate` requires `--workers 1`; the script enforces this.  All outputs are deterministic
except solver timing fields.  See `README.md` for the file inventory.
