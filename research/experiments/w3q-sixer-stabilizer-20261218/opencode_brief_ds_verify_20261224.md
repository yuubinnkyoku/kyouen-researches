# OpenCode brief: independent verification of round-3 results (2026-12-24)

You are a research subagent (`deepseek-v4.1-flash-free`). Independently recompute and
critically verify TWO new outputs in the repo. The repo is READ-ONLY for you.

Repo root:
`C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches`
Experiment dir:
`C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches\research\experiments\w3q-sixer-stabilizer-20261218`
Your output dir (write ONLY here): `C:\Users\yuubi\zeta_round3\`
Run python from the experiment dir with `uv run --locked python <script>`.

## HARD CONSTRAINTS

- Do NOT modify/create/delete anything in the repo; no git mutations.
- Write only under `C:\Users\yuubi\zeta_round3\`:
  - `round3_independent_ds.py`, `round3_independent_ds.json`,
    `round3_ds_answer.md` (state your model name), optional `.log`.

## Task A: verify `config_point_statistics.py` / `output/config_point_statistics.json`

Setting: for S in {27 lines, 36 double sixes, 45 tritangent planes, 72 sixers},
pi_S(C) = #fixed points of a Frobenius element g in class C on S.  P_C(q) =
q^4 + a_C q^3 + b_C q^2 + c_C q + d_C from `output/field_spectrum.json` (Das),
and the form-weighted expectation over all smooth cubic surfaces over F_q is
  E[X_S] = sum_C |C| P_C(q) pi_S(C) / (51840 q^4),  X_S = #S(F_q),
  E[X_S^2], E[t X_S] with t = trace = 1+chi6.
Since P_C has degree 4, each moment = sum_{j=0}^4 c_j q^{-j}.

Claims to verify independently (recompute pi_S from the primary data:
`field_spectrum.json` for 27 lines; `scheme_zeta_functions.json` rows for 45/72;
`root_double_six_zeta.json` rows for 36):
1. Means: lines 1; tritangents 1; double sixes 1-q^-1; sixers 1-q^-1+q^-4.
2. E[X^2] coefficient arrays:
   lines [3,-1,1,-2,3]; ds [3,-6,4,-1,1]; tri [3,-2,4,-4,1]; sixers [5,-10,11,-16,23].
3. E[tX] arrays: lines [2,0,0,-1,1]; ds [1,-1,0,0,2]; tri [1,0,0,-1,2];
   sixers [2,-2,1,-1,3].
4. Variance arrays (degree up to u^8): lines [2,-1,1,-2,3,0,0,0,0];
   ds [2,-4,3,-1,1,0,0,0,0]; tri [2,-2,4,-4,1,0,0,0,0];
   sixers [4,-8,10,-16,21,2,0,0,-1].
5. Checks: coefficient formula equals direct evaluation at 24 q values; q=2 equals
   the 36-orbit orbit-size weighted mean; Haar limits (3,3,5,3) for second moments and
   (2,1,2,1) for E[tX].
Also sanity-check the Cauchy-Schwarz/positivity of the variance for small q.

## Task B: verify `weyl_root_separation.py` / `output/weyl_root_separation.json`

Question: in classical Weyl groups W(A4)=S5, W(A5)=S6, W(B4), W(B5), W(B6), W(D4),
W(D5), W(D6), compare (i) reflection characteristic polynomial and (ii) cycle type on
the root system (roots as vectors); count distinct values, collisions, and whether one
partition refines the other. Our claimed table:

| group | order | classes | roots | distinct charpoly | distinct root cycle type |
|---|---:|---:|---:|---:|---:|
| A4 | 120 | 7 | 20 | 7 | 7 |
| A5 | 720 | 11 | 30 | 11 | 9 |
| B4 | 384 | 20 | 32 | 14 | 12 |
| B5 | 3840 | 36 | 50 | 24 | 18 |
| B6 | 46080 | 65 | 72 | 40 | 35 |
| D4 | 192 | 13 | 24 | 9 | 5 |
| D5 | 1920 | 18 | 40 | 16 | 14 |
| D6 | 23040 | 37 | 60 | 28 | 13 |

E6 reference: 25 classes, 25 distinct reflection charpolys (K3054), 25 distinct root
cycle types (K3062/K3064). Interpretation: root cycle type is NOT generally finer than
charpoly; only A4 and E6 (among these) have both separating; in B4/B5/B6/D5/D6 they
cross-cut; in D4 charpoly refines root cycle type.

Recompute independently:
- enumerate W(B_n)/W(D_n) as signed permutations g(e_i)=s_i e_{perm(i)}, |product s|=1
  for D; W(A_n)=S_{n+1} as permutations;
- form conjugacy classes (e.g. union-find by conjugation with generators — or any
  exact method), and assert class counts/orders above;
- reflection charpoly: characteristic polynomial of g on the reflection representation
  (B/D: signed permutation matrix n x n; A: permutation rep minus trivial);
- root cycle type: cycle type of g on the root set (B_n: ±e_i, ±e_i±e_j; D_n:
  ±e_i±e_j; A_{n-1}: ±(e_i-e_j)); encode roots canonically up to sign;
- recompute the table, collisions and refinement flags; compare with our JSON.
- Check whether the D4 collision group example is consistent with Carter Lemma 27
  (three A3-type classes etc.; optional).

## Deliverable

`C:\Users\yuubi\zeta_round3\round3_ds_answer.md`: confirm/refute each claim with exact
numbers, list any discrepancy vs our JSON, state caveats. JSON with your computed
tables. Be critical; exactness matters.
