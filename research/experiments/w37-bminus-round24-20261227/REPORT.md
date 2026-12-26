# Round24 B-anti search: nonzero ternary `e ∈ L∩E_-` and a valid non-B-fixed representative of the known 1428 orbit

Scope: **scratch-only**, no commits and no tracked edits. All new files are under `scratch/bminus-round24/`.

> **Corrected conclusion (after root's tracked spwalk membership test).**
> Direct CP-SAT found a valid 100-line, line-side 2-cover of W(3,7) that is non-B-fixed (`k=82` mixed B-pairs). It is **not** a new cover/orbit/profile: root's tracked spwalk from the candidate hex hit tracked **known1428 at step 34540** (2400 transvections, max 20M steps, seed 180300, 16 threads, wall 0.014 s). The candidate is an **Sp-transport of known1428, hence in the same known orbit**. Its literal non-membership in the tracked known10080 mask list only reflects that the 10080 list is the B-fixed census; non-B-fixed transports are generally absent from it. The graph Aut4/moved96/fixed4 observed by root is consistent with the geometric conjugate pseudo-involution `h=gBg^-1` (8 fixed lines on the 400 lines, 4 selected), not an abstract anomaly.
>
> **Therefore: no breakthrough, no new orbit, no new profile.** The exercise confirms that `e≠0` (nonzero B-anti component) does **not** imply outside the known Sp orbit. A B-minus search alone cannot certify novelty; walk-membership/orbit testing is required. Earlier drafts of this REPORT that called the candidate a "new cover outside the known orbit" are retracted.

## 1. Geometry, B action, and sanity checks (`01_build.py`)

Canonical geometry: `research/experiments/w37-quotient-exact-20261206/quotient.py::geometry(7)`, 400 points/400 lines, line size 8, point degree 8. Same ordering as the round23 experiment.
`B = [0,0,6,0, 0,0,0,6, 1,0,0,0, 0,1,0,0]` (row-major), applied with `quotient.action`.

- B is an involution on points and lines; **0 fixed points** (200 point transpositions) and **8 fixed lines + 196 line transpositions**.
- Fixed lines (canonical indices): `[180, 186, 223, 241, 272, 290, 327, 333]`.
- Every point transposition {p,Bp} lies on at most one fixed line: 32 of the 200 point pairs lie on one fixed line, 168 on none. Equivalently each fixed line carries 4 point pairs.
- `N` (400x400 point-by-line incidence) rebuilt; `H = N^T N - 8I` rebuilt as 0/1 line-intersection adjacency.
- All 10080 masks from tracked `w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json["mask_hex"]` were parsed and re-verified: 10080 distinct, size 100, every point load exactly 2, and **all B-fixed** (`s[:,lp] == s`). This is a B-fixed census, not the whole known Sp orbit: covers in the same orbit transported by `g` not commuting with `B` need not be B-fixed.
- Reduced matrices saved:
  - `M0` (200x196): for one representative per B-point-pair, `M0[p,P] = N[p,l_P] - N[p,B l_P]`. For `x∈Z^196`, put `e_l = x_P, e_{Bl} = -x_P`, `e=0` on fixed lines; then `(N e)_p = (M0 x)_p`, and rows for B-mates are negatives, so `Ne=0 ⇔ M0x=0`.
  - `K` (200x204): columns = 196 non-fixed line pairs followed by 8 fixed lines. For a B-invariant line vector `w_+`, `(N w_+)_p = (K z)_p` where `z_P` is the common value on pair P and `z_j` the fixed-line value. Row sums of K are 8; non-fixed pair columns sum to 8; fixed-line columns sum to 4.

## 2. Reduced `e` system and B-invariant `w_+` system

### 2.1 Ranks / nullities (`03_ranks.py`, `out/ranks.json`)

| matrix | shape | real rank | real nullity | SVD gap | modular ranks |
|---|---|---|---|---|---|
| `M0` (Ne=0 on 196 pair coords) | 200x196 | **112** | **84** | 3.7417 vs 2.6e-15 | 112 for p=2,3,5,7,1000003,1000033,1000037,998244353 |
| `K` (B-invariant w_+, 204 coords) | 200x204 | **113** | **91** | 3.1623 vs 3.9e-15 | 113 for all those p |

`N mod 1000003` has rank 225 (cross-check of round23). Since rank over Q is sandwiched between modular rank and real rank, both ranks are exact over Q. Nullity(M0)=84 matches `dim(E_-^B)=84`; nullity(K)=91 matches `dim(E_+^B)=91`. This is an explicit verification of the round23 B-split on the reduced integer matrices.

### 2.2 Ternary kernel solutions `x∈{-1,0,1}^196`, `M0 x=0` (`05_ternary_cpsat.py`, log `out/log_ternary_min_s1.txt`)

CP-SAT: two Boolean variables `p_P,n_P` per pair, `p_P+n_P<=1`, `x=p-n`, 200 equations `M0 x=0`, `sum(p+n)>=2`, objective minimize `sum(p+n)` (the pair support k). Time limit 100 s, 8 workers, seed 1.

- Status **FEASIBLE** (not optimal): objective **24**, best bound **9**, wall 100.23 s.
- Two incumbents found: support **k=28** at t=0.8 s, support **k=24** at t=3.5 s.
- Independently checked (`07_verify.py`, `out/verify.json`): both have entries in `{-1,0,1}` and `M0 x = 0` exactly (max abs 0). The k=24 vector is saved in `out/ternary_min_s1.json["best_x"]`.
- These are genuine nonzero ternary vectors of the reduced kernel lattice (`k=|support|`, signed e has 2k nonzero entries). Minimality is **not** claimed (`best_bound=9`); and these two particular short vectors were not tested for liftability.
- The CP-SAT cover below gives a liftable kernel vector with support **k=82** (`out/candidate_reduced.json`: `M0x=0` exact, `Kz=0` exact). It is a known-orbit representative, not evidence of a new orbit.

### 2.3 Lift pattern (derived and checked on the candidate)

For a cover `s`, `w=4s-1`, `e=s-Bs`, `w_+ = w-2e = (w+Bw)/2`. Then `w_+` is B-invariant with:
- `+1` on every line of a mixed pair (exactly 2k line coords; in the 204-coordinate z vector these are k entries equal to +1),
- `3` on both lines of a selected pure pair and on selected fixed lines,
- `-1` on both lines of an unselected pure pair and on unselected fixed lines.
It satisfies `N w_+ = 0` (needed because `Nw=0` and `Ne=0`), which is `K z=0`. Conversely a binary cover is recovered from a consistent `(e,w_+)`. In pair coordinates the candidate's `z` is: `-1:111, +1:82, +3:11` (111 = 107 unselected pure pairs + 4 unselected fixed lines; 11 = 7 selected pure pairs + 4 selected fixed lines), and `Kz=0` exactly.
Nonzero `e` is only the B-anti component of `w`; it measures failure to be fixed by this particular B, not novelty under Sp(4,7).

## 3. Direct CP-SAT with explicit non-B-fixed constraint (`02_direct_cpsat.py`): valid known-orbit representative

Model: 400 BoolVars `x_l`; 400 exact-load equations `sum_{l∋p} x_l = 2`; redundant `sum x=100`; for each of 196 B-pairs a BoolVar `m_P` with `AddBoolXOr([x_l, x_Bl, Not(m_P)])`, which enforces `m_P = x_l XOR x_Bl`; constraint `sum m_P >= 2` (for a 2-cover k is even and nonzero) and `<=100`. Selected fixed lines constrained to {0,2,4,6,8}. Objective: maximize `sum m_P`.
The constraint excludes the tracked known10080 B-fixed masks (`m=0`), but it does **not** exclude non-B-fixed covers belonging to the same known Sp orbit (transports by g not commuting with B). The found candidate is exactly such a transport.

### 3.1 Run inventory (honest statuses)

| tag | settings | status | outcome |
|---|---|---|---|
| `maxmix_s1` | maxmix, 420 s, 8 workers, seed 1 | **runtime error in callback at t≈103 s** | CP-SAT produced a solution, but our callback's bogus validation line `int(N @ xs)` raised TypeError before saving/printing it. No certificate from this run; not a negative. Error in `out/err_maxmix_s1.txt`. |
| `maxmix_fix_s1` | fixed callback, 45 s, 8 workers, seed 1 | UNKNOWN (0 solutions) | `out/direct_maxmix_fix_s1.json`; short budget only. |
| `maxmix_fix2_s1` | fixed callback, 180 s, 8 workers, seed 1 | **FEASIBLE, 1 solution** | SOLUTION #1 at **t=72.1 s**, k=82; final status FEASIBLE at wall 180.2 s. `out/direct_maxmix_fix2_s1.json`, `out/log_maxmix_fix2_s1.txt`, certificate `out/CANDIDATE_maxmix_fix2_s1.json`. |
| `feas_s11`, `minmix_s2`, `feas_s12` | intended variants | **never launched** | PowerShell `Start-Process` argument-concatenation error in the launch command; no process existed, no result. |
| `maxmix_fix_s1` second launch? | n/a | n/a | not run |

No claims of optimality or of completing the search space: k=82 is the single incumbent from one 180 s run; the solver's bound at first solution was 100. The solver found **a** non-B-fixed cover; it did not and cannot by itself establish orbit novelty.

### 3.2 Certificate and independent validity check

File `out/CANDIDATE_maxmix_fix2_s1.json` contains 100 line indices in canonical ordering:
`[5,7,9,11,17,21,22,24,31,33,38,40,43,45,54,56,59,63,65,71,72,83,88,90,94,95,99,103,108,111,117,120,121,132,136,137,141,144,149,154,156,161,162,169,171,180,184,186,193,195,199,202,205,208,216,220,224,225,232,237,240,242,248,249,253,254,263,269,272,274,285,286,290,291,296,301,302,305,313,316,321,325,335,336,338,339,345,347,351,353,360,368,371,375,379,384,387,390,394,398]`
(hex mask `4449088901028a0d80221202610c60052080630521031101248a05100a061421231003209088c50801828940294281620aa0`).

Independent verification `09_independent_check.py` recomputes geometry, B action and load counts from tracked `quotient.geometry(7)` and reads known masks from tracked `orbit_closure.json` directly (it does not use `N.npy`, `M0.npy` or `K.npy`). Result (`out/independent_check.json`):

| check | result |
|---|---|
| distinct lines / size | 100 / 100 |
| point loads (direct from geometry) | `{2: 400}` |
| selected fixed lines | 4 (`180,186,272,290`) |
| B-pair states | mixed 82, both-selected 7, neither-selected 107 (82+7+107=196) |
| size identity | 4 + 2*7 + 82 = 100 |
| B-fixed? | **False** (k=82 mixed pairs) |
| `e=s-Bs` on lines | `+1:82, -1:82, 0:236`; antisymmetric on every pair; zero on fixed lines |
| pair-coordinate `x` | support 82, entries in `{-1,0,1}`, **M0 x = 0 exact** |
| `w=4s-1` | entries `3:100, -1:300`, norm^2 1200 |
| `Nw=0`, `Hw=-8w` | both exact (direct point/line sums) |
| `w_+=(w+Bw)/2` | B-invariant; entries `+1:164 (=2k), +3:18, -1:218`; norm^2 **544 = 1200 - 8*82**; `+1` exactly on mixed-pair lines; `Kz=0` exact |
| literal membership in tracked 10080 masks | **False** |
| intersection with tracked known10080 | min **8**, max **45** (histogram in file); with `known[0]` (Y0): 32 |
| induced line graph (100 vertices; adjacency = intersecting) | connected, 8-regular, 400 edges; skew pairs 4550 |
| skew common-neighbour histogram | **exactly `{0:2356, 1:1664, 2:456, 3:72, 4:2}`** (= the known `H_A` histogram; max CN 4) |
| abstract graph Aut (root, NetworkX exact) | order **4** = identity + 3 nonidentity, each moving 96/fixing 4 vertices |

### 3.3 Membership test, graph profile/automorphisms, and meaning

Root's results:
- **Tracked spwalk membership:** starting from the candidate mask, tracked spwalk to tracked known1428 with 2400 transvections, max 20M steps, seed 180300, 16 threads, found a **HIT at step 34540** (wall 0.014 s). Thus the candidate equals an Sp image of a known1428 cover; it is in the **same known orbit**, not a new orbit. Its profile matching known `H_A` exactly is consistent with this.
- **NetworkX abstract line-graph Aut:** order 4; three nonidentity automorphisms each move 96 and fix 4 of the 100 selected-line vertices (run 95.23 s). Our own computation (`out/candidate_profile.json`) gives degree histogram `{8:100}`, 400 edges, connected, skew-CN histogram `{0:2356,1:1664,2:456,3:72,4:2}` (4550 skew pairs).

Interpretation: for a transported cover `s=g(s_known)` with `B` not commuting with `g`, the relevant pseudo-involution is the conjugate `h=gBg^-1`; the observed Aut4 with 8 fixed lines on the 400 lines (4 of them selected) is consistent with this geometric conjugate pseudo-involution `h`, not with an abstract anomaly. The earlier suggestion that the cover might be non-geometric/asymmetric is retracted; the candidate is a known-orbit cover with the expected transported symmetry.

Consequences (verified):
- The candidate is a **valid 2-cover** and a **valid non-B-fixed representative**; its `e=s-Bs` is a nonzero ternary vector of `L∩E_-` with k=82. Hence **K3481's `e≠0` does NOT imply outside the known Sp orbit**. Nonzero B-anti component only detects non-invariance under this particular B.
- Literal non-membership in the B-fixed census of 10080 masks is **not** evidence of novelty. The B-fixed census misses non-B-fixed transports of the same known orbit, and such transports exist and are found by a non-B-fixed search.
- No new orbit, no new profile, no new cover class: membership test hit known1428. Earlier "breakthrough/new orbit" claims are retracted.
- The candidate is not disjoint from known covers (intersections with tracked known10080 range 8..45; 32 with Y0/first known mask), consistent with a known pseudo-involution family; it does not resolve fixed-Y0 disjointness.
- Methodological conclusion: B-minus/reduced-e search can generate valid non-B-fixed covers but **cannot certify novelty by itself**; every candidate must be passed through a walk-membership/orbit test against known families (and/or canonical/orbit invariants).

## 4. PySAT exact-2-of-8 CNF (`04_pysat.py`, `08_pysat_debug.py`): encoding corrections and scope

Three stages, to avoid citing an invalid UNSAT:
1. `cadical_s1` (first encoding): **INVALID encoding**, UNSAT in 0.119 s discarded. Two bugs: (a) every point's `CardEnc.atmost/atleast` reused auxiliary ids starting at 400, giving only 620 variables instead of 10196; (b) our four XOR clauses were written with the wrong literal signs. Source corrected.
2. `cadical_fixed_s1`: auxiliary ids fixed (top advanced per point: 10196 variables, 19985 clauses), but XOR clauses still wrong; started 05:23:28 with 120 s limit, still running at >150 s and terminated by us; no verdict. Also a direct check showed the known cover did not satisfy the then-current XOR clauses, confirming the encoding bug.
3. `cadical_fixedv2_s1`: both bugs corrected. Clause signs now forbid exactly (x,y,m)=001,010,100,111. `08_pysat_debug.py` confirms the known cover with its `m=0` satisfies the corrected formula (`known cover with m=0: True`, 0 bad clauses). A 60 s run was launched; its Python interrupt did not stop CaDiCaL within ~60 s wall (CPU >79 s at check), it produced no result, and it was terminated by us. Status: **no verdict (time-limited, terminated)**; log `out/log_pysat_cadical_fixedv2_s1.txt` contains only the CNF header. No SAT/UNSAT claim is made from PySAT.

The PySAT branch was intended only as an independent encoding and is unrelated to the membership correction above.

## 5. Files

- `01_build.py`, `peek.py` (initial format inspection), `03_ranks.py`, `05_ternary_cpsat.py`, `02_direct_cpsat.py`, `04_pysat.py`, `07_verify.py`, `08_pysat_debug.py`, `09_independent_check.py`.
- `out/N.npy`, `out/H.npy`, `out/S_known.npy`, `out/line_perm_B.npy`, `out/point_perm_B.npy`, `out/geom.json`.
- `out/M0.npy`, `out/K.npy`, `out/ranks.json`, `out/ternary_min_s1.json`, `out/verify.json`.
- `out/CANDIDATE_maxmix_fix2_s1.json` (valid non-B-fixed representative; **known orbit, Sp-transport of known1428**), `out/direct_maxmix_fix2_s1.json`, `out/direct_maxmix_fix_s1.json`, `out/independent_check.json`, `out/candidate_reduced.json`, `out/candidate_e_pairs.npy`, `out/candidate_wplus_z.npy`.
- `out/candidate_profile.json` (induced line-graph degree/connectivity/skew-CN histogram/spectrum), `out/membership_walk_correction.json` (root walk HIT record as reported).
- Solver logs `out/log_*.txt`, error logs `out/err_*.txt` (the only traceback is the fixed callback bug in `err_maxmix_s1.txt`).
