# trade-round9 — final report (task-36)

Scope: scratch-only new files under `scratch/trade-round9/` (600 KB, clean);
no commits, no tracked edits. No trade with `a<24` was found.

## Final bounds

| scope | status |
|---|---|
| all trades `a<=14` | **impossible rigorously** (`56a+42I<=2C(a,3)`, 784>728 at a=14) |
| all trades `a=15` | **impossible**: nonpartial excluded rigorously (`k_p=2 => a>=16`, `k_p>=3 => a>=24`); only partial-spread `k<=1` survives, and both CP-SAT encodings return INFEASIBLE (1.33 s and 16.96 s) |
| general lower bound | **a>=15 rigorous**; **a>=16** if the exact CP-SAT UNSAT for a=15 partial-spread is accepted |
| partial-spread `k<=1` | a=15,16,17,18,19 **INFEASIBLE exact** (2.26, 19.33, 35.31, 46.33 s for 16..19; a=15 above); a=20..23 **UNKNOWN** (90 s and 180 s runs); hence partial-spread requires **a>=20 computationally** |
| nonpartial `k<=2`, fixed `n2` | a=16 n2=1..4 UNKNOWN 150 s; a=17 n2=1..5 UNKNOWN 150 s (no witness); a=15 n2=1 INFEASIBLE; nonpartial patterns restricted to `n3=n4=0`, `n2<=3,5,8,11,14,18,22,26` for a=16..23 |
| explicit trades | partial-spread a=24 (two), a=25 (three types), nonpartial a=28 (`n2=16`) only |

## Rigorous results (details/proofs in README.md)

1. **GQ adjacency:** any line meeting two lines through `p` meets both at `p`;
   verified directly over all 11200 adjacent line pairs (`check_gq.py`, bad=0).
2. **`k_p=j>=2 => a>=8j`:** each of the `j` A-lines through `p` has at least 7
   R-neighbours outside `R_p`; these sets are pairwise disjoint by (1), giving
   `7j <= a-j`. Consequences: for `a<=23`, `k_p in {0,1,2}`; `a=15` has only
   `k<=1`; `a=16` makes `Gamma_A,Gamma_R` matchings.
3. **Triple-transversal inequality `56a+42I<=2C(a,3)`** for every trade:
   `LHS=sum_{m in R}e3(k|m) >= 56a+42I`; each pairwise-skew triple has at most
   2 common isotropic transversals (round7 exhaustive census), and every pair
   `(m,T)` gives 3 distinct points of `m`. No overlapping-pair count is used.
   At `a=14`, `784>728`, so `a>=15` for ALL trades rigorously.
4. **Refined `k<=2` necessary inequality** `(★)` in README with `Gamma_A`
   triangle-free, `n=n2` edges, degrees `r_l,s_m`; edge inequality
   `r_u+r_v<=a-14`, degree cap `a-15`, `sum d_i^2<=n(a-14)`. Pattern table in
   `output/pattern_bounds.json`; these are necessary conditions only.

## Exact CP-SAT statuses

All runs `runs/*.json`, logs `runs/*.json.log`; consolidated
`output/runs_summary.json` (28 rows, `any_found=false`). OR-Tools 9.15.6755.
- `k2_trade.py --partial --n2 0 --a A` (k<=1, point sums equal <=1, P+N<=1,
  sum=a, P0=1,N0=0): a=15..19 INFEASIBLE; a=20..23 UNKNOWN. The model accepts
  the known a=24 first trade as a complete hint (OPTIMAL 4.9 s).
- `pattern_trade.py --partial --a 15` (second independent encoding): INFEASIBLE
  16.96 s.
- `k2_trade.py --a A --n2 n` (k in {0,1,2}, fixed count n of double points,
  plus proven degree/local constraints): a=15 n=1 INFEASIBLE; a=16 n=1..4 and
  a=17 n=1..5 UNKNOWN at 150 s.
- UNKNOWN is a time limit only, never a negative.

## Honest conclusion

`a<=14` impossible rigorously; `a=15` impossible rigorously for nonpartial and
computationally exact for the only remaining partial-spread pattern; hence
general lower `a>=15` rigorous and `a>=16` conditional on CP-SAT exactness.
Partial-spread trades `a=15..19` excluded, `a=20..23` open. General nonpartial
`a=16..23` open, restricted to double points `k=2` with `n2` within the bounds
above. No new trade or certificate was found.

## Files

`README.md` (full proofs), `REPORT.md` (this file), `pattern_bounds.py`,
`check_gq.py`, `k2_trade.py`, `pattern_trade.py`, `validate_model2.py`,
`runs_summary.py`, `output/pattern_bounds.json`, `output/runs_summary.json`,
`runs/` JSON summaries and solver logs.
