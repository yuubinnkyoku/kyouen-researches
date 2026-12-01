# K(1)(W(3,7)): corrected fibre-DP round — audit of the two-pencil bound

2026-12-02, independent follow-up to `independent_k1_fibre` (sibling) and
`independent_k1` (MILP 32/45). **Status: alpha(H) not settled at q = 7.**
What this round does settle:

1. **The sibling's fibre-DP was unsound**, which is why it could not reproduce
   q = 5. Its "one pencil" bound used the *intersection* of the allowed value
   sets of the pencil's fibres, which is **not** an upper bound on the number of
   pairwise-disjoint values that can be chosen there. After replacing it by the
   exact bipartite b-matching bound (below), the same DFS is **sound and exact**:
   q = 3 -> alpha = 6 (211 nodes), q = 5 -> **alpha = 17** (7,139,751 nodes,
   22.7 s, tree exhausted). Both reproduce the known values.
2. **The suggested "exact two-pencil" inequality `a + b <= 12` is false.** The
   exact maximum of an independent set inside two pencils is q + 2 = 5 at q = 3,
   **2q = 10 at q = 5**, and **>= 13 = 2q - 1 at q = 7** (explicit 13-point set
   below, verified). With the trivial upper bound `M2 <= 2q = 14`, pairing the
   8 pencils gives at best `4*14 - 3*1 = 53` (and even the optimistic value
   M2 = 13 only gives 49), i.e. no improvement over the clique/Hoffman bound 49.
   The two-pencil route cannot reach 33; it is a dead end, not a missing
   implementation.
3. The 32-point chart witness (alpha >= 32, K(1) >= 33) is re-verified **twice**
   with the *correct* coordinate convention (see the warning about the sibling
   verifier below): 32 isotropic chart points, 0 orthogonal pairs; and, against
   `research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt`, every
   one of the 400 lines contains at most one witness point,
   histogram `{0: 144, 1: 256}` (256 = 8*32 incidences, as required).
4. q = 7 branch and bound: seeded with the 32-point witness, it runs at
   ~5.2e4 nodes/s; the reported run was stopped by wall clock after
   **15,728,641 nodes**, best 32, **no closure** (see `dp_q7.log`; a node cap of
   5e8 was not reached, so this is not an exhaustion claim).

```
alpha(H) in [32, 42]     (32: witness verified here; 42: Tallini q^2-q+1 for K(1), literature, not reproved here)
K(1)     in [33, 43]     (K(1) = 1 + alpha(H))
```

The DP's own q = 7 root bound is 49 on alpha (= 50 on K(1)), so it certifies
nothing better than the pre-existing Tallini bound 43 on K(1).

## 1. Structure and notation

`H = H(q)` is the chart `x1 != 0` of `W(3,q)`: points `(t,u2,u3) in F_q^3`,
adjacency

```
(t,u) ~ (s,v)  <=>  t - s + w(u,v) = 0,   w(u,v) = u2 v3 - u3 v2.
```

Verified: `q^2` fibres `F_u = {(t,u) : t in F_q}` (size q, independent); between
`F_u, F_v` the adjacency is the perfect matching `s = t + w(u,v)`; the pencils
`P_lam = {u : w(u,lam) = 0}` are the `q+1` lines through 0 in `F_q^2`, each with
`q-1` nonzero fibres plus the common fibre `F_0`, and within a pencil `w = 0`,
so its `T_u` are pairwise disjoint. `H` is 48-regular at q = 7
(`q^2-1 = 48`), and `K(1)(W(3,q)) = 1 + alpha(H)` by point transitivity.

## 2. Why the sibling bound is unsound

`fibre_dp.c` computed, for each pencil, `popcount(intersection of allowed masks
of its fibres)` and added it to the bound. Counterexample to validity: two
remaining fibres of one pencil with allowed values `{1}` and `{2}` - the
intersection is empty (bound 0) but 2 points can be chosen (disjoint values).
Since bounds must be **upper** bounds, this can prune the optimum. For q = 5 the
sibling DFS returned 16 and "failed to reproduce 17"; the true value is 17
(HiGHS exact and K1477), so the missing point is explained by invalid pruning,
not by search budget.

## 3. Bounds actually used (all proofs are one line)

Let `S` be the current partial set, `T_u` the chosen values in fibre `u`,
`M = max_u |T_u|` over processed fibres, `c0 = |T_0|`, `A_f` the allowed value
mask of a remaining fibre `f`, and `p_i` the number of already chosen points in
pencil `i`.

* **(B1) fibre cap.** For any chosen `u` and any other fibre `v`,
  `|T_v| <= q - |T_u|`: the matching is a bijection `t -> t + w(u,v)`, and
  `T_v` must avoid the image of `T_u`. Hence every remaining fibre has
  `cap_f = min(|A_f|, q - M)`.
* **(B2) pencil capacity.** All `T_u` inside one pencil are pairwise disjoint
  subsets of `F_q`, so the pencil total is `<= q`.
* **(B3) pencil completion = b-matching.** With the masks `A_f` and caps
  `cap_f`, the maximum number of points placeable in the pencil's remaining
  fibres is the max-flow value in the bipartite graph
  (fibres -> allowed values, fibre capacity `cap_f`, value capacity 1), and by
  max-flow/min-cut it equals
  `min_{S subset fibres} [ sum_{f not in S} cap_f + |union_{f in S} A_f| ]`
  (checked exhaustively over `2^{q-1} <= 64` subsets).
* **(B4) assembly.** `bound = |S| + sum_i min( match_i , q - c0 - p_i )`, where
  `match_i` is (B3) for pencil `i` and the second term is (B2).
* **(SB) symmetry.** `H` is vertex transitive, so some maximum independent set
  contains the identity point `(0,0,0)`: `T_0` contains value 0. The stabiliser
  of the identity acts on `T_0` as `t -> alpha t` (`alpha = det A` for
  `(u,t) -> (Au, alpha t)`), so if `|T_0| >= 2` one may assume `1 in T_0`.

At q = 7 the root bound after (SB) and `c0 = 1` is `1 + 8*6 = 49`: each pencil
has `q-1 = 6` nonzero fibres and capacity `q - c0 = 6`.

## 4. Solver, runs, node counts

`fibre_bb.c` (C, gcc -O2), DFS over fibres (fibre 0 first, then pencil by
pencil), subset branching in decreasing size, bounds (B1)-(B4), symmetry (SB),
optional seed witness. Command: `fibre_bb q node_max [seed] [out] [wall_s]`.
Every found set is checked for independence before being accepted.

| q | known alpha | solver result | nodes | exhausted? | time |
|---|---|---|---|---|---|
| 3 | 6 | **6** | 211 | **yes -> exact** | <0.01 s |
| 5 | 17 (K1477, HiGHS) | **17** | 7,139,751 | **yes -> exact** | 22.7 s |
| 7 | in [32,42] | 32 (seeded, verified witness) | 15,728,641 | no (wall 300 s) | 303.8 s |

q = 3 and q = 5 logs: `q3.log`, `q5.log`. The q = 5 run is the demanded
validation and it passes: the corrected DP **reproduces alpha = 17 exactly in
22.7 s**. (The unseeded q = 5 run finds 17 itself; the seed is not used there.)

## 5. Exact two-pencil (and k-pencil) maxima — the recommended bound is too weak

`pairs.py` computes the exact maximum independent set of the subgraph induced by
k pencils (MILP, HiGHS "Optimal"), `pencil_maxima.json`:

| q | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 |
|---|---|---|---|---|---|---|---|---|
| 3 | 3 | 5 | 6 | 6 | - | - | - | - |
| 5 | 5 | **10** | 15 | 16 | 17 | 17 | - | - |
| 7 | 7 | **13 <= M2 <= 14** | ? | ? | ? | ? | ? | ? |

So at q = 5 two pencils alone carry 10 points (2q), and at q = 3 five (2q-1).
At q = 7 the following 13-point independent set inside two pencils
(`mu = (1,0)`, `lambda = (0,1)`) is **valid** (`verify.py`, `two_pencil_13`):
take `t = {1:0, 2:1, 3:5, 4:6, 5:3, 6:4}` and the set

```
X_x = (t[x], 1, x, 0)  (x = 1..6),   Y_y = (t[y], 1, 0, y)  (y = 1..6),
C   = (2, 1, 0, 0)                                            (13 points)
```

(`U_X = U_Y = {0,1,3,4,5,6}`, intersection 6, plus the fibre-0 point value 2;
all `6+6+1` points pairwise non-orthogonal, checked). Hence

**`a + b <= 12` is false; the exact two-pencil value at q = 7 is 13 or 14.**
The upper bound 14 is `2q` (from `c0 + A' <= q`, `c0 + B' <= q`). Grouping the
8 pencils into 4 pairs and subtracting the triple-counted fibre 0 gives at best
`4*14 - 3*1 = 53` (with the proven `M2 >= 13`: `4*13 - 3 = 49`), never 33.

The sibling's partial statement "`a >= 4` forces the other `<= 3`" is the valid
*per-fibre* cap (B1) `|T_v| <= q - |T_u|`, and it is already used by the DP;
it does not aggregate to a pencil-level bound because a pencil's points may be
spread over its 6 fibres.

## 6. Witness: alpha(H) >= 32, verified twice

`witness_q7_32.txt` (32 chart points, copied from the parent run's 33-point
partial ovoid minus `p0=(1,0,0,0)`), `verify_q7_32.json`:

1. coordinates: vectors `(t,1,u2,u3)`, all isotropic, distinct, and
   **0 orthogonal pairs** out of `C(32,2) = 496`;
2. board file only: my independent rebuild of W(3,7) has the **same 400 lines**
   as `w37_board.txt` (`board_file_same: true`), and each of the 400 lines
   contains at most one witness point, histogram `{0:144, 1:256}`.

**Warning about the previous verifier.** `independent_k1_fibre/verify_board.py`
embeds a chart witness as `(1,t,u2,u3)`, but the witness files produced by its
`fibre_dp.c` use `(t,1,u2,u3)`. On `witness_q7_32.txt` its own script reports
`coordinate_pairs_orthogonal: 63` and `coordinate_witness_ok: false`; with the
correct embedding the same file gives 0. The board-file check is invariant (it
is a graph isomorphism) and passes in `verify.py`. So the witness is genuine,
but the sibling SUMMARY's "verified twice from coordinates" claim is not
reproducible with that script as committed.

## 7. Honest status and what would close q = 7

* `alpha(H) in [32, 43]`, `K(1) in [33, 43]`; nothing in this round moves either
  end. The DP root bound (49) is weaker than Tallini's 43 and is not used.
* Deliberate conclusion from the audit: **pencil-level bounds saturate**.
  q = 5 shows `M3 = 3q` already (three pencils can each be full), and the
  LP with all line (clique) rows is exactly 49 at q = 7 (K1513). Two-pencil,
  k-pencil, or clique-cover refinements cannot reach 33. A closure needs a
  genuinely global argument - e.g. the moment identity of K1511 combined with
  the fibre/pencil structure - or a search with a much stronger relaxation
  (SDP/Lasserre or exact branch-and-cut with odd-cycle cuts).
* What this round does deliver: the correct, validated exact solver for the
  fibre model (q = 3, q = 5 exact in 0.01 s / 22.7 s), the refutation of the
  recommended two-pencil inequality with an explicit 13-point certificate, the
  pinpointed unsoundness of the previous fibre-DP, and a twice-verified
  32-point witness.

## 8. Files

| file | content |
|---|---|
| `fibre_bb.c` | corrected fibre branch and bound (bounds B1-B4, symmetry SB); source of all node counts |
| `verify.py` | independent W(3,7) rebuild, two-path witness verifier, 13-point two-pencil certificate |
| `pairs.py` | exact k-pencil maxima via MILP |
| `h.py` | graph builder + exact alpha by MILP (calibration) |
| `witness_q7_32.txt` | 32-point chart witness |
| `verify_q7_32.json` | its two-path verification |
| `pencil_maxima.json` | exact M_k table and the q=7 two-pencil lower bound |
| `q3.log`, `q5.log`, `dp_q7.log` | solver runs |

No git commit, no PDF/HTML; `.exe` and `__pycache__` removed.
