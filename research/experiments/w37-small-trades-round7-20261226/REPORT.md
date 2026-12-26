# small-trades-round7 — incidence trades in W(3,7): exact lower bounds and CP-SAT statuses

Scratch-only, no commits/tracked edits. All line indices are the canonical
`quotient.geometry(7)` ordering (verified equal to `frame_data` line ordering).
Root/lead artifacts under `research/experiments/w37-trades25-20261226/output/`
were read read-only for independent verification.

## Bottom line

- **No new trade was found by this teammate.** Our two nonempty general CP-SAT
  runs both ended **UNKNOWN** (not UNSAT, no witness):
  - general free model, `a=8`, 8 workers, 8 s limit: UNKNOWN, wall 11.624 s,
    solve 8.112 s, 30 conflicts, 6858 branches (`runs_free_general.jsonl`).
  - general free model, `a=23`, 6 workers, 120 s limit, hinted by root's a24
    normalized trade: UNKNOWN, wall 125.098 s, solve 120.054 s, 3739 conflicts,
    178812 branches (`runs_free_general.jsonl`).
- An earlier `mode=min` run was **invalid** (it returned the trivial empty
  a=0 OPTIMAL trade); it is quarantined as `runs_min_INVALID_empty.jsonl` and
  its `NEW_SUB25_TRADE` flag is a false positive. The min mode now has
  `sum(x)>=1` and `NEW_SUB25_TRADE` requires `0 < a < 25`; no valid min run
  was completed before wrap-up.
- Anchored CP-SAT code exists in `cpsat_trade.py` but no anchored run completed
  to a status; no anchored result is claimed.
- We independently verified root artifacts: **a24 trade is a valid
  partial-spread trade** (loads `{0:208,1:192}`, both sides 24 pairwise-skew
  lines, bipartite G 8-regular connected 24+24, hence indecomposable);
  **a28 trade is valid and is a counterexample to "every trade is a partial
  spread"** (loads `{0:192,1:192,2:16}`, both sides not partial spreads).
  Exact outputs in `verify_root_trades.json`; `verify_claims.py` rechecks them.

## Rigorous statements (scope qualified!)

Notation: `t = 1_A - 1_R`, `A,R` disjoint subsets of the 400 isotropic lines,
`|A|=|R|=a`, and `k_p = inc_A(p) = inc_R(p)` at each of the 400 points.
Every isotropic line has 8 points and every point lies on 8 isotropic lines.

### Elementary facts

1. `k_p in {0,1,2,3,4}`: the `k_p` A-lines and `k_p` R-lines through p are
   disjoint subsets of the 8 lines through p. `sum_p k_p = 8a`.
2. Let G be the simple bipartite graph on vertex classes A and R, edge iff the
   two lines meet. At point p, all `k_p^2` pairs (A-line, R-line through p)
   meet, and an A-line and R-line meet in at most one point, so
   `E(G) = sum_p k_p^2`. Also `E(G)=sum_{l in A} deg(l)` with
   `deg(l)=sum_{p in l} k_p`; since `k_p>=1` on every point of l, `deg(l)>=8`,
   and clearly `deg(l)<=a`. **Correction:** the inequality can be strict;
   `deg(l)<=8` is false when some `k_p>1`. Hence `k_p in {0,1}` is NOT a
   general consequence. Root's a28 trade shows it is false in general.
3. `a=1,2` are impossible (one line cannot be covered pointwise by 1 or 2
   other disjoint lines). `a=3..7` are excluded by K3296 (CaDiCaL UNSAT,
   complete free model). Those are external results not rerun here.

### a=8 is impossible for ALL trades (our proof, elementary + exhaustive triples)

For `a=8`, every A-line has `8 <= deg(l) <= a = 8`, so `deg(l)=8` and
`sum_{p in l} k_p=8`; each of the 8 terms `k_p>=1`, hence `k_p=1` for every
point on every A-line. The support is the union of A-lines, so `k_p in {0,1}`
on all points. Thus A and R are partial spreads and
`E=sum_{l in A}deg(l)=64=|A||R|`, so G is `K_{8,8}`. Every R-line meets all 8
A-lines; in particular any three pairwise-skew A-lines have all 8 R-lines as
isotropic common transversals. Exhaustive `analyze_triples.py` shows a
pairwise-skew isotropic triple has only 0 or 2 isotropic common transversals
over all 6,722,800 triples (histogram `{0:2881200, 2:3841600}`), contradiction.
So **no a=8 trade exists**, partial-spread or not.

### Partial-spread trades: a >= 15 (conditional theorem)

Assume `k_p in {0,1}` for all p (equivalently both sides are partial spreads;
they automatically cover the same support of 8a points). Then for every
A-line l, `deg(l)=sum_{p in l}k_p=8`; dually every R-line m meets exactly 8
A-lines. All A-lines are pairwise skew.

For each R-line m let `N(m)` be its 8 A-neighbours. Every 3-subset of `N(m)`
is a pairwise-skew isotropic triple having m as an isotropic common
transversal. For a fixed triple T of A-lines let `lambda_T` be the number of
R-lines containing T. By exhaustive `analyze_triples.py`, `lambda_T <= 2`
(the total number of isotropic common transversals of T is 0 or 2).
Double counting pairs `(m, 3-subset of N(m))`:

`a * C(8,3) = 56a = sum_T lambda_T <= 2 * C(a,3) = a(a-1)(a-2)/3`

hence `(a-1)(a-2) >= 168`, i.e. **a >= 15** (a=14: 13*12=156<168; a=15:
14*13=182>=168). This covers the explicit a24 and a25 partial-spread trades
and excludes all partial-spread trades of size a<=14. It says nothing about
trades with some `k_p>=2`.

### General trades: what is actually known

- a=1..7 excluded (above); a=8 impossible (above).
- Root's general CP-SAT minimization on `2a = sum p + sum n` with transitive
  normalization reports `best_bound 27.0` at the a24 run
  (`min_trade_cpsat_seeded_a24.json`, status FEASIBLE 601.7 s; objective 48.0
  = a24, best_bound 27.0). Since `2a` is an even integer, `2a>=27` means
  `a>=14`. This is a root computation, not independently rerun here.
- Root's general a28 trade (verified here: loads `{0:192,1:192,2:16}`) proves
  `k_p>1` trades exist. **Open general range: a=14..23** (a24 explicit).
  Partial-spread-only open range: a=15..23 remains possible (a24 explicit).

## Our computational status table (exact)

| run | model | a | workers | limit | status | wall_s | solve_s | conflicts | branches | witness |
|---|---|---|---|---|---|---|---|---|---|---|
| `general_a8_smoke` | free, general (`--general`; early JSONL predates the `general` field, tag marks it) | 8 | 8 | 8 s | UNKNOWN | 11.624 | 8.112 | 30 | 6858 | none |
| `free_general_a23_a24hint` | free, general (`--general`; early JSONL predates the `general` field, tag marks it), hint root a24 | 23 | 6 | 120 s | UNKNOWN | 125.098 | 120.054 | 3739 | 178812 | none |

`runs_min_INVALID_empty.jsonl`: invalid empty-trade minimization, excluded.
All cp-sat runs wrote JSON lines under `scratch/small-trades-round7/`; geometry
seed catalogue `geom.py` loads 14,165 catalogue records (all verified m4 and
invariant under their assigned cyclic representatives; duplicates across
sources not deduplicated here). Root/lead already completed the all-pairs
catalogue scan (max intersection 175 p5-p5, a25; none >175), so we did not
repeat it.

## Files

- `geom.py`: geometry, incidence, catalogue loader, invariance, exact trade
  verifier (requires nonempty), apply-to-cover check.
- `cpsat_trade.py`: free general / partial-spread and anchored models, min mode
  with nonempty constraint, JSONL output. `--general` disables partial-spread
  load<=1 constraints for the complete general trade model.
- `analyze_triples.py`, `triples.json`, `triples.log`: exhaustive pair/triple
  common-transversal counts (14.65 s).
- `analyze_good_transversals.py`: prepared exhaustive relation check of the
  two transversals of good triples; not completed before wrap-up, no result
  used in this report.
- `runs_free_general.jsonl`: valid runs. `runs_min_INVALID_empty.jsonl`:
  quarantined invalid run.
- `verify_root_trades.json`: our exact verification of root a24/a28 artifacts.
- `verify_claims.py`: independent recheck of all claims above; run
  `python scratch/small-trades-round7/verify_claims.py`.
