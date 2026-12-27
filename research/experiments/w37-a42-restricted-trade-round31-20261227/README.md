# Round31 restricted S0-contained `a=42` — explicit existence + full histogram scan

**Headline:** Under the inherited K3527/K3530/K3534 restricted model, **`a=42` exists**. The unique feasible `a=42` histogram is the `k=6` all-one profile `m_s=1` for all `s in F7*`, giving 7 points in each `b`-class (`|A|=42`). CP-SAT and HiGHS both return feasible/optimal 42-line assignments; reconstruction in tracked `W(3,7)` yields two explicit restricted trades: 42-line partial spreads `A` line-disjoint from 42-line subfamilies `R subset S0`, covering the same **336** points once each (`incidence_hist {'0':64,'1':336}`), passing `common.verify` with `equal_incidence=true`, `partial_spread=true`, `ok=true`, `indecomposable=true`.

**Full scan (462 positive histograms, sum m_s=6):**

| engine | infeasible | feasible/optimal | unknown/timeout |
|---|---:|---:|---:|
| OR-Tools CP-SAT 9.15.6755 | 461 | 1 (idx 461) | 0 |
| SciPy 1.18.0 / HiGHS MILP | 461 (status 2) | 1 (status 0) | 0 |

Counts by support `k=1..6`: 6, 75, 200, 150, 30, 1 = 462. All `k<=3` (analytic K3530 excluded) and all k4/k5 profiles are infeasible in both engines on the corrected model (`class sums=7*m_s`, `sum y=42`, all 8 directions); only k6 all-one is feasible. No disagreements, no validation failures, no timeouts. Positive controls relaxing directions to `u={1}` are feasible in both engines with 42 selected `x` for k6 all-one and for full-infeasible k2/k4/k5 profiles.

**Analytic proof of existence (independent of solvers):** with `lambda(x0+x1 w)=x0+x1`, `H=ker lambda`, `T=F49\H`, and `lambda(mu8)={1,3,4,6}`, the full cosets `A_s(c)={a:lambda(a)=c s}` for any `c in {0,2,5}` satisfy `{a+s u: s in F7*, a in A_s(c)}=T` for every `u in mu8`, with all cells nonsingular. This gives three explicit distinct `A` line sets (same `R`): CP-SAT returned `c=2`, HiGHS returned `c=5`, and `c=0` is a third. Therefore existence at `a=42` is a constructive theorem, not merely a solver status. Combined with the inherited lower bound `a>=42`, the minimum possible volume in this restricted model is exactly **42**.

## Canonical witness

* `witness.json` — CP-SAT primary restricted trade: histogram, all 42 selected `(s,a)` pairs, `T`, `A` and `R` tracked line indices/maps, HiGHS alternative (`A` differs, same `R`), verification summaries, hex.
* `witness_lines.json`, `witness_hex.json`, `witness_hex.txt` — tracked line lists and 400-bit bitmasks (`bit i = line index i`, 100 hex digits). Hex decode round-trip checked.
* `witness_validation.json` — full geometry checks and `common.verify` output for both CP-SAT and HiGHS witnesses; `common_verify_cpsat.json`, `common_verify_highs.json`.

CP-SAT `A` lines: `[66,75,84,86,95,104,108,117,128,137,146,148,159,168,170,179,190,199,210,212,221,230,232,241,254,272,274,283,292,301,305,314,316,334,343,345,356,358,367,376,385,396]`.
`R` lines (same for HiGHS): `[67,77,80,90,93,103,106,116,129,139,142,152,155,165,175,178,191,201,204,214,224,227,237,240,253,273,276,286,289,299,302,312,322,335,338,348,351,361,371,374,384,397]`.
HiGHS `A` lines are the `c=5` set `[65,73,81,89,97,105,110,118,127,135,143,151,156,164,172,180,196,197,209,217,218,226,234,242,255,271,279,287,288,296,308,309,317,333,341,349,354,362,370,378,379,395]` (disjoint from the CP-SAT `A` line set, same `R`).

## Reproduce

```
python scratch/a42-restricted-round31/certificate.py --workers 8 --time-limit 60
python scratch/a42-restricted-round31/witness_validate.py
python scratch/a42-restricted-round31/analytic_family.py
```

## Files

* `REPORT.md` — full report: corrected model, enumeration, statuses/times, explicit witness, geometry checks, analytic family, controls, scope/limits.
* `certificate.py`, `certificate.json`, `certificate.out` — authoritative all-462 two-engine scan, exact model validation, positive controls, verdict.
* `witness_validate.py`, `witness_validation.json`, `witness*.json`, `witness_hex.txt`, `common_verify_*.json`, `witness_validate.out` — reconstruction/validation of all feasible witnesses in tracked geometry.
* `analytic_family.py`, `analytic_family.json`, `analytic_family.out` — solver-independent explicit `c in {0,2,5}` family and geometry checks.
* `results_summary.json` — compact summary and SHA-256 hashes.
* `common.py` — scratch copy of shared verifier helper (tracked original untouched).
* `probe.py`, `raw_k6_witness_probe.json`, `geom_validation_*.json` — early single-case probe/first geometry files; superseded by authoritative artifacts.

## Warnings and limits

* Scratch only: new files under `scratch/a42-restricted-round31`; no tracked edits, no commits. Pre-existing tracked modifications belong to other work.
* Existence at `a=42` is constructive analytic plus exact tracked-geometry validation and two solver witnesses. Infeasibility of the other 461 histograms rests on exact CP-SAT and floating-point HiGHS MIP statuses (all feasible points rounded and validated); no DRAT/LRAT, rational Farkas or Lean proof was produced.
* Do not overstate orbit novelty/completeness: this is an explicit restricted extremal example resolving the first-possible `a=42` boundary. No classification of all k6 all-one `A`-sets, no claim for `a>42`, other spread orbits, non-Desarguesian spreads, general/nonpartial trades, or global trade minimum outside the restricted model.
