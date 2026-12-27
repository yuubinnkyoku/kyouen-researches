# c5-sieve-round39 — anchored C4-free 2-cover exclusion (task-186)

**Outcome: decisive anchored negative.** No C4-free 2-cover of W(3,7)
contains the fixed induced C5 anchor `(0,7,301,58,8)`. The exact anchored CNF
is **UNSAT**, confirmed by 13 solver runs and by a CaDiCaL DRAT proof whose
independent `drat-trim` check returned exit 0, `s VERIFIED`. No candidate
outside the known six, no seventh orbit and no new cover was found.
All material here is new under `scratch/c5-sieve-round39` only (~33.6 MB);
no commits and no tracked edits.

Trust scope: the UNSAT proof and the exhaustive level-1 enumeration below
prove the statement for the **anchored C5**. The passage to "every 2-cover
contains a C4 / no C4-free cover anywhere" additionally uses (i) any
C4-free 2-cover has an 8-regular triangle-free line graph on 100 vertices,
hence girth >= 5; if it had no C5 its girth would be >= 6, contradicting the
Moore bound `2(1+7+7^2)=114>100`; so it contains an induced C5, and (ii) the
external group-symmetry premise that PSp(4,7) is transitive on induced C5s
of the W(3,7) line graph. Premise (ii) was supplied by the lead/root, not
independently audited here. The anchored theorem itself is unconditional.

## 1. Geometry and anchor

Clean-room `geom.py` (same source/hash as tracked round38) builds 400 points
and 400 totally isotropic lines in PG(3,7), 8 points per line, 8 lines per
point; geometry SHA-256
`41b2bac835417f764bb2efa44f8193d15df1f05603f6c19d73deb86c4d36a442`,
adjacency SHA-256
`e911e6008c43ee903f41273db32b9ffbda81dda71aed30884039a34656b5e00a`.
Degree 56, 11200 edges, 22400 triangles (all concurrent), full induced-C4
census re-enumerated here as **960400**, every tuple checked to have induced
degree multiset `[2,2,2,2]`.

Anchor lines `[0,7,301,58,8]` form an induced 5-cycle in cyclic order
`(0,7,301,58,8)`. Consecutive intersections (saturated points, anchor load
2) are `[0,103,260,8,1]`, five distinct points. Anchor contributes load 1
at 30 other points (six on each anchor line) and 0 elsewhere.

## 2. Exclusive-neighbour sieve and corrected statistics (A)

After removing anchor lines and all lines through a saturated point, 365
residual lines remain. Every such line is in exactly one of:

| class | count | definition / status in a C4-free anchored cover |
|---|---:|---|
| `E_i`, i=0..4 | 31 each, union 155 | adjacent to anchor line `v_i` and to no other anchor line |
| `F0` | 185 | adjacent to no anchor line |
| `MULTI` | 25 | adjacent to >=2 (in fact exactly 2 nonadjacent) anchor lines; each forms an induced C4 with three anchor lines (`encoding_audit.json` has witnesses) -> forced 0 |
| other through saturated point | 30 | not in the 365; selecting gives load 3 at a saturated point -> forced 0 |

Together with the 5 anchor lines: 5+155+185+25+30=400. Thus an anchored
C4-free cover can only use `ANCHOR(5) + E(155) + F0(185) = 345` lines.

### Independence structure inside each E_i

`E_i` is the disjoint union of six cliques, one for each of the six
anchor-load-1 points on `v_i` (all E_i lines through one such point meet
there, giving load 3 if two are selected). Clique sizes are
`[5,5,5,5,5,6]` for every i. Hence internal induced edges = `5*C(5,2)+C(6,2)
= 65`; degrees are 4 or 5. There are no internal edges between distinct
cliques. Selected six-subsets in a valid level-1 set must be independent and
therefore choose **exactly one line from each of the six cliques**.

Independence polynomial (same for every E_i):
`(1+5x)^5 (1+6x) = 1 + 31x + 400x^2 + 2750x^3 + 10625x^4 + 21875x^5 + 18750x^6`.
Consequences: independence number `alpha(E_i)=6`; total independent sets
`54432 = 6^5*7`; maximum independent 6-sets `18750 = 5^5*6`. Exact counts
per size are in `stats.json`.

### Cross compatibility raw edge stats

All numbers below are line-intersection (adjacency) edges, not merely
compatibility of choices:

* Between E groups whose anchor lines are adjacent on the C5: **139** edges,
  degree sequence on each side `{3:6, 4:7, 5:15, 6:3}`. Any such edge with
  both endpoints selected would complete a C4 with the anchor edge.
* Between E groups whose anchor lines are nonadjacent: **140** edges, degree
  sequence each side `{3:6, 4:6, 5:16, 6:3}`. Single cross edges are allowed
  geometrically, but triples/concurrent points and external C4s still constrain.
* `F0` induced graph has **2355** edges. Distribution of E-neighbours of an
  F0 line: `{17:25,20:40,22:70,23:5,25:35,30:10}`; each E line has
  `{25:12,26:8,27:6,28:4,29:1}` F0-neighbours.
* Each Q point outside the 35 anchor points is on this many free lines:
  E-count/F0-count distribution includes `(0,6):5`, `(1,5):25`,
  `(2,5):25`, `(3,4):105`, etc.

### Important correction (discarded root list)

The root-transmitted `root_valid_S35.txt` is **not valid**. Direct cleanroom
and tracked-geometry checks both give, for its 35 lines,
loads `{0:170,1:187,2:36,3:7}`, not `{0:185,1:150,2:65}`. The seven load-3
points are p3 `[0,26,28]`, p5 `[0,41,42]`, p15 `[8,106,108]`, p29
`[8,207,208]`, p42 `[301,297,300]`, p99 `[7,91,98]`, p113
`[58,278,360]`. They come from choosing two lines from one anchor-point
clique (e.g. 26 and 28 both meet anchor 0 at p3). Root confirmed its inspection
bug (`through[line_id]` used instead of line->points) and requested
discarding its earlier S35 count/load messages. Correct valid S35 examples
are in `valid_S35_examples.json` (first: loads `{0:164,1:192,2:44}`, max2,
induced C4 count 0, exactly one per cliques, 65 statically available lines).

## 3. Exact anchored full CNF and independent audit

`build_full_cnf.py` -> `cnf_full_anchor.cnf`:
340 variables (E 155 + F0 185), **539035 clauses**, 11,023,801 bytes,
SHA-256 `c9e368deef95f9488952ec98c3073bf1c9dec0cbce4d44e996b7b4c57a8ba4d3`.

Encoding:
1. Anchor lines fixed true (not variables); 25 MULTI and 30 saturated-point
   other lines fixed false with the proofs above.
2. For each of the 30 anchor-point cliques: exactly one selected (`325`
   at-most-one binary clauses + `30` at-least-one clauses).
3. For each of the 365 Q points: exactly two selected residual lines through
   it (`13405` at-most-two ternary clauses + `2565` at-least-two clauses).
   These together with anchor and clique equations give load 2 at all 400 points.
4. For every induced C4 among the 345 candidate lines (5 anchor + 340 free),
   include the all-negative 4-clause; anchor-true literals are removed.
   There are **522710** such reduced C4 clauses (695 length-2, 12570 length-3,
   509445 length-4). Total clauses: `325+30+13405+2565+522710 = 539035`.

Independent audit `encoding_audit.json`: parsed CNF, checked header, literal
range, no tautologies/duplicate literals; **regenerated the entire ordered
clause list independently from geometry and obtained exact equality**;
verified full C4 census 960400 all induced and candidate list 522710; verified
all 25 MULTI lines have an explicit induced-C4 witness with three anchor
lines; verified 5 saturated points each already have anchor load 2.
`full_cnf_meta.json` records Q-degree distribution `{6:70,7:215,8:80}`.
`c4_candidates.npy` SHA-256
`37e9d4201c3d188c27f05cc04def828c109f55f54a1eb619edd7e7449510308d`.

Note: an attempted positive control removing all C4 clauses did not solve in
120 s and was stopped; it is not used as evidence. The DRAT-verified proof
itself, plus the independent exhaustive level-1 enumeration, are the controls.

## 4. Solver portfolio: all UNSAT

`run_portfolio.py` launched separate PySAT processes on the exact CNF. All
13 returned `sat_bool=False` / status `UNSAT`; no SAT worker wrote a model.
Times are solver-self-reported elapsed (parallel wall times slightly larger).

| solver run | status | elapsed s | conflicts |
|---|---|---:|---:|
| MiniSat22 | UNSAT | 32.577 | 42185 |
| Glucose42 | UNSAT | 50.021 | 54146 |
| MapleSat | UNSAT | 58.865 | 66022 |
| Glucose4 | UNSAT | 59.953 | 73636 |
| CaDiCaL103 | UNSAT | 70.007 | 52270 |
| CaDiCaL300 | UNSAT | 73.725 | 51062 |
| CaDiCaL153 | UNSAT | 75.356 | 50911 |
| CaDiCaL195 seed17 | UNSAT | 77.692 | 53095 |
| MapleChrono | UNSAT | 77.807 | 92230 |
| CaDiCaL195 seed default | UNSAT | 85.571 | 61631 |
| MergeSat3 | UNSAT | 114.789 | 116121 |
| Lingeling | UNSAT | 148.089 | 144741 |
| MapleCM | UNSAT | 181.218 | 75255 |

Raw per-run JSON/logs are in `sat_results/`.

## 5. Machine-checkable DRAT proof

`proof_worker.py cadical103` solved the CNF with PySAT CaDiCaL103
`with_proof=True` in 62.08 s (solver elapsed inside proof run 65.99 s) and
exported `proof_cadical103.drat`: **5,034,149 bytes, 117,334 lines**,
SHA-256 `ead45ebbbf62d860755225558755c7a438f7ede0c169c292c21adfadba4bc6a6`.

`drat-trim` was compiled from tracked round38 source
`research/experiments/w37-drat-a12-round38-20261227/drat-trim.c` with
`gcc -O2 -Dgetc_unlocked=getc` (MinGW header lacks `getc_unlocked`).
Command:
`drat-trim.exe scratch/c5-sieve-round39/cnf_full_anchor.cnf scratch/c5-sieve-round39/proof_cadical103.drat -v`.

Result: **exit 0**, log `drat_verify.log` includes

```
c 35073 of 539035 clauses in core
c 42949 of 52798 lemmas in core using 1519034 resolution steps
c 0 RAT lemmas in core; 27399 redundant literals in core lemmas
s VERIFIED
c verification time: 27.586 seconds
```

Thus the UNSAT conclusion is independently checkable from the CNF and proof.

## 6. Independent exhaustive level-1 corroboration

Separately, `level1_enum_long.py 0 600` enumerated all valid S35 sets
(anchor + one line per each of 30 anchor-point cliques, loads <=2 at all
points, zero induced C4) with OR-Tools CP-SAT `enumerate_all_solutions=True`.
It finished **OPTIMAL** in 461.33 s with exact count **166796** valid S35s
(`level1_enum_long_seed0.json`; full availability histogram is recorded
there). This is independent of the SAT CNF and gives a direct combinatorial
proof as well:

* For each S35, compute statically available residual lines: not selected,
  avoiding every point already loaded 2, and not completing a C4 with any
  three S35 lines. Any extension needs **65 distinct** additional lines from
  this set, so availability >=65 is necessary.
* Availability ranges 32..65. There are **20** S35s at 65, **20** at 64,
  and all others <=63; histogram in result JSON. No S35 has availability >65.
* All availability-65 cases were individually rechecked
  (`exhaustive_S35_audit.json`, saved in `level1_interesting_seed0.jsonl`).
  Selecting all 65 forced available lines fails badly: either loads
  `{0:7,1:104,2:192,3:77,4:19,5:1}` with 3294 induced C4s, or loads
  `{0:7,1:101,2:196,3:77,4:19}` with 2990 induced C4s; every case also has
  60 or 66 demand points with zero available residual lines. Availability
  <=64 cannot supply the required 65 lines. Therefore no S35 extends.
* All 40 saved high-availability S35s were re-verified valid (35 distinct,
  anchor included, one per clique, max load2, C4 count0). The remaining
  166756 are represented by counts/histogram only, not stored individually.

This agrees completely with the UNSAT proof. No full C4-free cover exists
for this anchor, so in particular no new seventh orbit appears.

## 7. Files

`geom.py`, `geom_result.json`, `lines400.npy`, `adj_400x7.u64`, `common.py`,
`stats.json` (A), `level1_cpsat.py` (initial 37k bounded run + 4 avail65s
already inspected), `level1_enum_long.py` + `level1_enum_long_seed0.json` +
`level1_interesting_seed0.jsonl` + `exhaustive_S35_audit.json` +
`valid_S35_examples.json`, `build_full_cnf.py`, `full_cnf_meta.json`,
`cnf_full_anchor.cnf`, `c4_candidates.npy`, `encoding_audit.json`,
`sat_worker.py`, `run_portfolio.py`, `sat_results/`, `proof_worker.py`,
`proof_cadical103.drat`, `proof_cadical103.json`, `drat-trim.exe`,
`drat_verify.log`, `root_valid_S35.txt` (invalid, retained for audit), this
report. Disk use ~33.6 MB, under 500 MB.
