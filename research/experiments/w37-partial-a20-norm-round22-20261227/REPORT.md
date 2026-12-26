# task-98 REPORT — partial-a20-round22

Scope: new files only under `scratch/partial-a20-round22/` (gitignored; 24
files, 7.41 MB total). No tracked edits, no commits. Tracked round21 files were
read only; `common.py` is a byte-identical copy into scratch.

## Headline

1. **Stronger WLOG normalization proved rigorously and verified
   computationally.** Every partial-spread trade (any a>=8, after P0 -> line0)
   can be mapped by a symplectic element so that
   `P0=1, N0=0, N1=1, P1=0, N13=1, P13=0, N19=1, P19=0`.
   Lines 1, 13, 19 are three distinct N-lines crossing line0 at points
   0, 1, 2 respectively. The proof is a stabilizer-chain transitivity check
   with explicit symplectic transvections; see below.
2. **Positive controls accept the normalized models.**
   - CP-SAT full normalized model with the conjugated a24 hint and extra fixes
     13,19: **OPTIMAL**, 26.83 s, 49,960 conflicts, 173,645 branches,
     `certificate_valid=true`, `common.verify` ok, sizes 24/24, disjoint,
     equal partial-spread incidence `{0:208, 1:192}`.
   - PySAT/CaDiCaL CNF encoding normalized with fixes 13,19: **SAT**, 61.414 s,
     `nvars=15152`, `nclauses=363216`, `certificate_valid=true`,
     `common.verify` ok `{0:208, 1:192}`.
   Neither model is overconstrained.
3. **a=20 is UNKNOWN in both completed CP-SAT runs; no FOUND, no INFEASIBLE.**
   Full normalized CP-SAT: UNKNOWN at 420.384 s (10 workers), 0 conflicts,
   4,554 branches. Channel normalized CP-SAT: UNKNOWN at 150.111 s (6 workers),
   513 conflicts, 582,169 branches. The PySAT/CaDiCaL a20 solve (330 s timer)
   did not return a status before the driver terminated it at the deadline and
   produced no artifact; it is recorded as ABORTED/no result, not as evidence.
   **Partial a20 remains open; no bound is claimed from this task.**
4. a19 control with normalized full model: UNKNOWN at 80.125 s (6 workers),
   390 conflicts, 90,227 branches; this is only a short shared-load control, not
   a negative and not contradicting tracked round9 a19 INFEASIBLE.

## 1. Verified normalization

Geometry: canonical `quotient.geometry(7)` via `common.get_geom()`: 400 points
(canonical nonzero F7^4 vectors), 400 isotropic lines for
`bilin(x,y)=x0*y2-x2*y0+x1*y3-x3*y1`, 8 points per line, 8 lines per point.
In this ordering `lines[0] ∩ lines[1] = {point 0}`; the pencil through point 0
is `[0,1,2,3,4,5,6,7]`.

Generators: symplectic transvections `T_v(x)=x+bilin(x,v)v` (v nonzero) were
checked to preserve `bilin` on a basis and to permute the 400 lines. Five
selected transvections generate G <= Sp(4,7); sympy 1.14.0 permutation-group
computation gives |G| = 138,297,600 (index 2 in Sp(4,7); G is still transitive
on the required flags).

Symmetry chain (from `symmetry.py`/`symmetry_stage1.json` and `stage2.py`/
`symmetry_stage2.json`/logs):

| set fixed | order of pointwise stabilizer | next orbit size | candidate set size |
|---|---:|---:|---:|
| (none) | 138,297,600 | line0 orbit 400 | 400 lines |
| line0 | 345,744 | line1 orbit under stab(line0): 56 | 56 lines meeting line0 |
| (line0,line1) = K1 | 6,174 | 13 orbit under K1: 49 | 7 points * 7 lines = 49 |
| (line0,line1,13) = K2 | 126 | 19 orbit under K2: 42 | 6 points * 7 lines = 42 |
| (line0,line1,13,19) | 3 | residual symmetry only | - |

Transitivity justification for the candidate sets:
- A trade with P0=line0 has exactly 8 N-lines crossing line0, one through each
  point of line0 (each point is covered once by P0 and once by N; N is a
  partial spread so no two crossing lines coincide). Orbit 400 -> set P0=line0;
  orbit 56 -> map the crossing N-line at point 0 to line1; then `N0=P1=0` and
  all other lines through point 0 are excluded on both sides.
- For a second crossing line through a point p in line0\{0}: any already fixed
  crossing line meets line0 at another point, so by the GQ axiom the unique
  line through p meeting it is line0 itself. Thus all 7 isotropic lines through
  p other than line0 are skew to line1, and lines through different points of
  line0 are pairwise skew. So there are 7*7=49 admissible candidates. K1 has
  orbit of size 6174/126=49 on line13 (which meets line0 at point1 and is skew
  to line1), hence K1 is transitive on all 49: normalize a second N-crossing
  line to 13.
- For a third crossing line through one of the remaining 6 points of line0:
  the same GQ argument makes all 7 lines through that point (other than line0)
  skew to both line1 and line13; 6*7=42 candidates. K2 order 126, stabilizer
  of line19 in K2 order 3, so orbit size 126/3=42 equals the candidate count:
  K2 is transitive on all 42. Normalize a third N-crossing line to 19.
- Orbit sizes were independently observed directly: ordered intersecting pairs
  22,400 = 400*56; triples (line0,line1,R2) 1,097,600 = 22,400*49. Sympy orders
  gave |G|, 345,744, 6,174, 126, 3 and K2 orbit of line19 = 42 of 42.

Conjugated a24 positive-control hint: tracked
`w37-trades25-20261226/output/a24_normalized_hint.json` (P already contains
line0; its N-lines crossing line0 at points 0..7 are 7,13,20,27,34,40,48,50)
is moved by one transvection (generator word `[2]`) to crossing lines
1,13,19,25,31,36,43,51 at points 0..7. The conjugated hint
(`a24_hint_normalized.json`) satisfies P0=1,N0=0,N1=1,P1=0,N13=1,P13=0,
N19=1,P19=0 and all pencil exclusions, and verifies ok `{0:208,1:192}`.

WLOG conditions used by the normalized models:
```
P0=1; N0=0; N1=1; P1=0; N13=1; P13=0; N19=1; P19=0
P_l=0 for l in through[p] \ {0}, p in {0,1,2}
N_l=0 for l in through[0]\{1}, through[1]\{13}, through[2]\{19}
exactly one N line through each point of line0 (and exactly one P line, P0)
```

## 2. Encodings

### CP-SAT (`model_v2.py`, `direct_partial_trade_round22_v2`)

P,N,c Bool (1200 vars). `sum P=sum N=a`; `P_l+N_l<=1`; for every point p:
`sum_{l ni p}P_l == c_p == sum_{l ni p}N_l`. Normalization fixes above and
explicit crossing equations for points of line0.
`full` adds only consequences: `sum c=8a`; for each line l,
`sum_{p in l}c_p >= 8P_l` and `>=8N_l`; exact adjacency identity
`sum_{m adj l}P_m + 8P_l == sum_{p in l}c_p` (same for N); and
`sum_{m adj l}P_m<=8, <=56(1-P_l)` (same N).
`channel` drops the adjacency identities and upper bounds; `minimal` keeps
sizes/channel only. `--no-flag-fix` reduces to P0=1,N0=0.

### PySAT/CaDiCaL CNF (`cnf_v2.py`, `partial_a20_round22_cnf_v2`)

P_l=1..400, N_l=401..800, c_p=801..1200. Clauses: pairwise AMO per point pencil
per side (pairwise skew); `P_l+N_l<=1` per line (disjointness); c_p iff some P
line through p and iff some N line through p (`~P_l v c_p`, `~N_l v c_p`,
`~c_p v OR P_l`, `~c_p v OR N_l`); exactly a P and a N via `CardEnc.equals`
totalizer; normalization units and crossing clauses. Decoded models are
independently verified with common.verify. The saved a24 control CNF is 7.3 MB
(`output/control_a24_cnf_cadical.json.cnf`); no large caches remain.

## 3. Run results (exact artifacts in `output/`, aggregate `results.json`)

| run | encoding | workers | limit s | status | wall s | conflicts | branches | valid |
|---|---|---:|---:|---|---:|---:|---:|---|
| a24 control | CP-SAT full norm + hint | 8 | 60 | OPTIMAL | 26.83 | 49,960 | 173,645 | true |
| a24 control | CaDiCaL CNF totalizer norm | 1 | 60 | SAT | 61.414 | - | - | true |
| a19 control | CP-SAT full norm | 6 | 80 | UNKNOWN | 80.125 | 390 | 90,227 | - |
| a20 main | CP-SAT full norm | 10 | 420 | UNKNOWN | 420.384 | 0 | 4,554 | - |
| a20 | CP-SAT channel norm | 6 | 150 | UNKNOWN | 150.111 | 513 | 582,169 | - |
| a20 | CaDiCaL CNF totalizer norm | 1 | 330 intended | ABORTED/no result | start 03:02:23, terminated ~03:09:12 | - | - | - |

a20 full CP-SAT details: seed 2026122722, 1200 vars, 4469 constraints, 960
Booleans after presolve, propagations 108,534, integer propagations 113,088,
LP iterations 149,897, restarts 0, deterministic time 1789.73. The solver summary
reports 0 conflicts and only 4,554 branches in 420 s, while LP iterations are
large (149,897); this normalized full encoding is not effective at a20 in this
budget.
a20 channel CP-SAT: seed 2026122723, 1200 vars, 2069 constraints; UNKNOWN with
513 conflicts and 582,169 branches in 150 s.
The a20 CaDiCaL process was terminated by the driver at the timebox deadline;
the Python timer interrupt did not yield a solver status. It has no JSON
result/model; recorded in `output/a20_v2_cnf_cadical_w1_330_ABORTED.json` as
ABORTED/no result. By contrast the a24 CNF control returned SAT and decoded to
a verified partial trade, validating the CNF encoding itself.

## 4. Honest conclusion

- The stronger normalization is rigorous (under the explicitly checked
  transvection group G, which is flag-transitive for the three normalization
  steps), and both normalized encodings pass positive a24 controls.
- No partial-spread trade a=20 was found; no a=20 INFEASIBILITY was proved.
  CP-SAT full and channel both hit time limits (UNKNOWN); CaDiCaL was aborted
  without result. Therefore **partial a20 remains UNKNOWN/open**, no bound
  a>=21 follows, and the tracked conditional a19 statements are unchanged.
- Scratch-only deliverable; no tracked file modified, no commit made.
