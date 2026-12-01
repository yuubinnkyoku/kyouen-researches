# W(3,5): no 28-point blocking set — SAT sweep over "spread + 2 extras"

**Status: EXHAUSTIVE-UNSAT.** `W(3,5) = GQ(5,5)` has no blocking set of size ≤ 28.
Together with the verified 29-point blocking set `W29`, this gives

```
tau(W(3,5)) = 29        K(5) = 156 - 29 = 127
```

The exhaustive claim covers **12090 / 12090** unordered extra-pairs (100 %), not a sample.

## Board

`research/experiments/w35-close-k1-tau-20261201/independent_tau/board.txt`, rebuilt and
re-verified here: 156 points, 156 lines, 6 points per line, 6 lines per point, 2340
collinear pairs, every two points on at most one line, `srg(156,30,4,6)` common-neighbour
counts exact (`gq.check_srg`).

## Method (complete reduction)

1. **Spread.** Greedy exact cover of the 156 lines gives 26 pairwise disjoint lines
   covering all 156 points (`gq.build_spread`; pairwise disjointness and coverage
   re-checked). Classes are the 26 six-point sets.
2. **Reduction.** Any blocking `C` with `|C| = 28` meets each of the 26 spread lines,
   so `C = T ∪ {e1,e2}` with `T` a transversal (exactly one point per class) and two
   further points. Conversely, every blocking set of size ≤ 28 that contains a pair
   `{e1,e2}` is a model of the instance built for that pair. So

   > all pairs UNSAT ⟺ no blocking set of size ≤ 28.

   28-sets split into the two shapes (both covered): extras in **one** class
   (3 points there, capacity 3) or in **two** classes (2 points each, capacity 2).
   27- and 26-sets are covered as well (their "doubled" class, resp. any two points of
   a transversal, give a valid pair).
3. **Orbit reduction (mine + parent's, independently re-verified).** A subgroup `K` of
   the stabiliser of the spread with 12 generators (random products of symplectic
   transvections over `F_5^4`, seed 20261202). `verify_orbits.py` re-derives it from
   scratch and checks, on my machine:

   * the board *is* the `F_5^4` symplectic model: `B(x,y)=0 ⟺ collinear`, 0 mismatches;
   * every one of the 12 generators is a bijection preserving **all 156** board lines
     (an automorphism) **and** mapping every spread line to a spread line;
   * unordered pairs fall into **7** orbits of sizes `78, 156, 156, 1950, 1950, 3900,
     3900`, summing to **12090** with representatives
     `[0,1] [0,6] [0,7] [0,9] [0,31] [0,36] [0,51]` — identical to `../pair_orbits.json`.

   Validity: `g ∈ K` maps the spread to itself, permutes the 26 classes, maps non-spread
   lines to non-spread lines and preserves collinearity, so it maps models to models;
   SAT/UNSAT is constant on an orbit.

## Encoding

156 variables (one per point), per instance:

* `≥ 1` point per spread class — 26 clauses of 6 literals;
* `at most 1` per class — 15 binary clauses, **except** `at most 2` / `at most 3`
  (CardEnc sequential counter) in the classes holding 1 / 2 extras;
* units for `e1`, `e2`;
* one clause per **non-spread** line — 130 clauses of 6 literals, each in 6 distinct
  classes (asserted).

Two variants, both sound, both run on all 7 representatives:

* **relaxed** — as above. Models = blocking sets of size ≤ 28 containing both extras,
  a *superset* of the 28-sets, so UNSAT here is the stronger statement.
* **strict** — additionally forces one **non-extra** point in each extra's class, i.e.
  `|C| = 28` exactly and the transversal point is never an extra (the shape the
  reduction is usually stated in). Also excludes the ovoid-type "wasted extra" case.

Solver: python-sat `Cadical153`. SAT models are verified directly against all 156 lines
before being believed.

## Results

| pair | relaxed | strict |
|---|---|---|
| `[0,1]` | UNSAT 135.8 s / 814156 conf | UNSAT 84.4 s / 630415 conf |
| `[0,6]` | UNSAT 84.3 s / 685465 | UNSAT 117.9 s / 729200 |
| `[0,7]` | UNSAT 116.0 s / 733996 | UNSAT 113.0 s / 678588 |
| `[0,9]` | UNSAT 98.3 s / 625041 | UNSAT 126.8 s / 735717 |
| `[0,31]` | UNSAT 137.6 s / 809560 | UNSAT 91.5 s / 630944 |
| `[0,36]` | UNSAT 51.4 s / 322399 | UNSAT 75.2 s / 421927 |
| `[0,51]` | UNSAT 43.6 s / 403637 | UNSAT 41.3 s / 339259 |

14/14 UNSAT, no timeouts, no SAT. Wall clock 143.5 s with 14 concurrent processes.
(Per-solve times are inflated by CPU contention; one pair alone takes ~23–34 s.)

## Controls (run first)

* **0 extras** (26-point transversal = ovoid): **UNSAT**, 23.1 s, 323569 conflicts
  — consistent with the non-existence of ovoids in `W(3,5)`.
* **3 extras = the W29 extras `[57, 90, 99]`**: **SAT** in 3.2 s, model size **29**,
  `verify_blocking` passes, contains the extras, line histogram
  `{1:145, 2:5, 3:5, 4:1}` — identical to the known `W29` profile. So the pipeline does
  find a 29-set; it is not systematically UNSAT.

## Cost of the naive sweep (why the orbit reduction matters)

* One pair, one core: ~450k conflicts, 23–34 s (`minisat22`/`glucose4` need only 217k
  conflicts but are slower per conflict: 38 s).
* 12090 pairs × 450k ≈ 5.4e9 conflicts ≈ **66–75 CPU-hours** (~4–5 h on 16 cores) —
  it does not fit the timebox; measured attempts are in `sweep_sample.jsonl`
  (20/20 UNSAT, median 674k conflicts) and `probe_sweep.jsonl`
  (400 pairs at a 6000-conflict budget: **0 resolved** — no pair is refuted cheaply).
* With the 7-orbit reduction: 7 solves per encoding, **143.5 s total**.

## Honesty notes

* The 14 decisive UNSAT answers come from CaDiCaL; **no DRAT/LRAT proof was logged**, so
  they are trust-the-solver results, not proof-checked ones. Everything around them
  (board, spread, orbit partition and generators, reduction, controls, verifier) is
  independently checked here.
* The relaxed encoding deliberately also admits 26/27-point models; that can only make
  UNSAT harder, never unsound.
* The `../k28_decided.json` artifact (parent) reported a "28-set witness" of size 36 —
  its instance lacked the at-most clauses for the extras' classes. It is not used here;
  under both of my encodings no set of size ≤ 28 was found.
* I did **not** add the cut "every line has ≤ 3 points of C" or `E ≤ 18`: the "≤ 3"
  argument needs "every line extends to a spread", which the fixed-spread instance does
  not supply, and `E ≤ 18` would rest on the identity rather than on the encoding. The
  runs above are clean of both.

## Files

| file | content |
|---|---|
| `gq.py` | board reader, `srg`/spread verification, blocking-set verifier |
| `satcore.py` | CNF builder (relaxed), solver wrapper |
| `controls.py` / `controls.json` | 0-extra and W29 3-extra controls |
| `verify_orbits.py` / `my_orbits.json` | independent re-derivation of the 7 pair-orbits |
| `reps.py` / `reps_result.json` | the decisive 7 × 2 solves |
| `verify_result.py` | re-checks every claim above from the artifacts (all PASS) |
| `sweep.py`, `probe_sweep.jsonl`, `sweep_sample.jsonl` | timeboxed wide-sweep attempts (cost data) |
| `analyze.py` / `progress.json` | aggregation of the sweep attempts |
| `result.json` | machine-readable result |

Repro:

```sh
cd research/experiments/w35-tau28-20261202/independent_sat
python verify_orbits.py     # orbits, generators, 12090 coverage
python controls.py          # ovoid UNSAT + W29 SAT
python reps.py              # 14 decisive solves
python verify_result.py     # all PASS
```
