# triple-parity-m4-round14

Scratch-only (gitignored) experiment for task-63: exhaustive test of the
DeepSeek triple-parity Boolean construction from **all explicit
asymmetric / trivial-stabilizer m4 line covers** of W(3,7), plus an optional
extension pairing them with every other explicit m4 cover.

No tracked files were edited and no commits were made.

## Answer in one line

**No 2-cover is produced.** Of 1,923,741 asymmetric×asymmetric pairs, only
28 have `r_p ∈ {1,2,3}` at all 400 points; all 28 are infeasible for `C`
(CP-SAT presolve, two SAT solvers, and the pure LP relaxation). Extending to
all other explicit m4 covers adds 76,576,860 pairs: 460 are eligible, and all
460 are again infeasible for `C` by CP-SAT and LP. Total: 78,500,601 pairs
with at least one asymmetric member, 488 eligible, **0 triple-parity 2-covers**.

## Geometry and inputs

* `research/experiments/w37-3ovoid-plane-20261205/wplane.py::build(7)` gives
  W(3,7): 400 points, 400 isotropic lines, 8 points/line, 8 lines/point. The
  same incidence as the tracked round10 asymmetry audit `common.py`; bit `l`
  of every cover mask is `iso_lines[l]`.
* A cover mask is 400 bits; exact m4 means 200 selected lines and every point
  on exactly 4 selected lines.
* The 1962 masks are loaded from four tracked `jsonl.gz` witness censuses
  (keys include `mask_hex`, `lines`, and `trivial_stabilizer_certified`):

| source | tracked file | rows |
|---|---|---:|
| round9 asymmetric | `w37-asymmetric-m4-census-round10-20261226/results/asymmetric_164_masks.jsonl.gz` | 164 |
| gen2 trivial | `w37-asymmetric-gen2-census-round11-20261226/trivial_gen2_aut.jsonl.gz` | 1646 |
| new236 trivial | `w37-asymmetric-new236-round12-20261226/trivial_new236_aut.jsonl.gz` | 136 |
| r10only82 trivial | `w37-asymmetric-new236-round12-20261226/r10only82/trivial_r10only82_aut.jsonl.gz` | 16 |
| **total** | | **1962** |

The new236 trivial file has **136 rows** (68 complement pairs), so the total
is 1962 as expected. All 1962 masks are distinct, match their stored `lines`
lists, and were re-verified to have loads `{4:400}`. "Asymmetric" is as
certified by the tracked trivial-stabilizer censuses; this experiment did not
re-run automorphism enumeration.

## Triple-parity fact (checked in `solve_cpsat.py::verify_triple`)

For m4 covers A,B and point p let `r = |A_p ∩ B_p|`. Among the 8 lines through p:
`r` are in both A,B; `r` are in neither (because 8 - |A_p∪B_p| = 8-(4+4-r)=r);
`4-r` are A-only and `4-r` are B-only. Thus the agreement set E_p (both or
neither) has size 2r.

* If `r=0`, E_p is empty, so `|C∩E_p|=0` cannot equal `r-1=-1`.
* If `r=4`, E_p is all 8 lines through p; an m4 C selects 4 of them, not
  `r-1=3`.
  Hence eligibility requires `r ∈ {1,2,3}` at every point.

If C is m4 and `|C∩E_p|=r-1`, write x = #(both-selected lines chosen by C),
y = #(neither lines chosen by C), z,w = #(A-only,B-only chosen by C).
Then x+y=r-1 and z+w=4-(r-1)=5-r. In H=A⊕B⊕C, a line in both/neither
contributes c, an A-only/B-only line contributes 1-c, so
`load_H(p) = x+y + (4-r-z) + (4-r-w) = (r-1)+8-2r-(5-r) = 2`.
Double counting incidences gives `8|H| = 400*2`, so |H|=100 automatically.
Thus any feasible C gives a 100-line valency-2 cover; conversely every such
triple-parity 2-cover arises this way.

## Files

| file | role |
|---|---|
| `screen_pairs.py` | load/validate 1962 masks, exact numpy screening of all 1,923,741 pairs, writes `results/screen_summary.json`, `results/eligible_pairs.json`, `results/unique_1962_masks.txt` |
| `solve_cpsat.py` | CP-SAT model of C (400 Bool line variables, 800 equality constraints), verifier for C m4 / agreement / H 2-cover; also reusable `geometry`, `solve_pair`, `verify_triple` |
| `verify_unsat_sat.py` | independent CNF encoding (exact-cardinality clauses) solved by CaDiCaL153 and Glucose42, plus HiGHS LP feasibility, for the 28 main eligible pairs |
| `prepare_cross.py` | reconstruct full explicit catalog 40992 masks, validate all m4, write 8-bit per-point pattern matrix and metadata |
| `cross_screen.c` / `cross_screen.exe` | fast exact C screening of 1962 asymmetric × 39030 other explicit covers (early exit on first r=0 or r=4) |
| `solve_cross.py` | CP-SAT + HiGHS LP for all 460 eligible cross pairs |
| `analyze_cross.py` | cross outcome/pattern/group breakdown |
| `verify_cross_sat.py` | CaDiCaL153 + Glucose42 CNF UNSAT cross-check for all 460 eligible cross pairs |
| `final_audit.py` | independent recomputation of all 488 r-vectors from masks, arithmetic checks, compact `results/final_summary.json` |

## Reproduce (PowerShell, from repo root)

```powershell
python scratch/triple-parity-m4-round14/screen_pairs.py
python scratch/triple-parity-m4-round14/solve_cpsat.py --time 20 --workers 8 --out results/cpsat_solutions.jsonl
python scratch/triple-parity-m4-round14/verify_unsat_sat.py
python scratch/triple-parity-m4-round14/prepare_cross.py
gcc -O3 -march=native scratch/triple-parity-m4-round14/cross_screen.c -o scratch/triple-parity-m4-round14/cross_screen.exe
.\scratch\triple-parity-m4-round14\cross_screen.exe scratch/triple-parity-m4-round14/results/cross_patterns_u8.bin 1962 40992 scratch/triple-parity-m4-round14/results/cross_eligible.txt scratch/triple-parity-m4-round14/results/cross_screen_summary.json
python scratch/triple-parity-m4-round14/solve_cross.py --time 1.5 --workers 8
python scratch/triple-parity-m4-round14/analyze_cross.py
python scratch/triple-parity-m4-round14/verify_cross_sat.py
python scratch/triple-parity-m4-round14/final_audit.py
```

`cpsat_solutions.jsonl` and `cross_cpsat.jsonl` are produced in append mode:
delete them first to rerun from scratch. `cross_screen.exe` was compiled with
MSYS2 gcc 15.2.0 on this Windows host; compile it again for another platform.

## Output map

* `results/eligible_pairs.json` — 28 main eligible pairs with full r-vectors (400 entries) and masks.
* `results/cpsat_solutions.jsonl` — per-pair CP-SAT verdict (all INFEASIBLE; no C/H hex exists).
* `results/unsat_crosscheck.json` — two-solver CNF and LP statuses for the 28.
* `results/cross_metadata.json` — full catalog accounting and masks in scan order.
* `results/cross_eligible.txt` — 460 eligible cross pairs: `i o r_0,...,r_399`.
* `results/cross_cpsat.jsonl` — 460 CP-SAT + LP records with r-vectors and verdicts.
* `results/cross_unsat_crosscheck.json` — two-solver CNF statuses for the 460.
* `results/final_summary.json` — compact final counts and provenance checks.
* `*.log`, `cross_analysis.json`, `screen_summary.json`, `cross_screen_summary.json` — run logs and detailed distributions.
