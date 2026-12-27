# REPORT — round28 tuple-level DRAT certificates for normalized partial-spread trades a=21

Scratch-only research record for task-128, 2026-12-27 (JST). No commits, no tracked edits.
All paths below are relative to `scratch/drat-a21-round28/` unless stated otherwise.

## 0. Result in one paragraph

For **all 16,807** round25 normalized crosser tuples `idx=0..16806`, the fixed-tuple direct CNF for target **a=21** (x-cardinality bound `a−1=20`, y-cardinality bound `a−8=13`) was solved **UNSAT** by PySAT's CaDiCaL 1.9.5 with proof logging. Each CaDiCaL trace was reduced to its addition-only (deletion-free) DRAT trace, xz-compressed and retained. A locally compiled, independently sourced **drat-trim** checked every retained proof against the exact regenerated DIMACS CNF: **16,807/16,807 `s VERIFIED`, exit 0, 0 failures, 0 missing, 0 SAT, 0 RAT lemmas in any core**. `full/results_sorted.tsv` is the per-tuple ledger; `full/proofs/` holds `388.39` MiB (`407,253,428` bytes) of compressed proofs. A full rehash/decompression audit of all 16,807 artifacts found 0 mismatches; a fresh drat-trim recheck of a deterministic `204`-tuple sample re-verified `204`/`204`; and `postaudit_round28.py` confirmed all 16,807 rows carry the expected target21 metadata and that 184 pre-run CNF snapshot hashes equal the worker CNFs. The remaining logical bridge is the encoding equivalence proved in §2 plus the prior tracked round22 normalization; it is not Lean-formalized (see §8).

## 1. Geometry, normalization input and tuple mapping

`encode.py` obtains W(3,7) from tracked `research/experiments/w37-quotient-exact-20261206/quotient.py` (`Q.geometry(7)`), sorts each line's 8 point ids and asserts 400 points/400 lines. `audit_tuples.py` checked that this ordered geometry is identical to tracked round25 `geom.txt` (SHA256 `2678e285910db2c48095f564863e23ef72d566c9ebb955ef51234c5c3fb63d88`; audit JSON SHA256 `fed366f35396400b3d30c469f328eaf0aca0c903eef7df2f7ffba246bfebf441`) and that `crossers_for_idx(idx)` agrees with the crossers column of tracked `progress_final.tsv` for **all 16,807 rows (0 mismatches)**. `preflight_round28.py` repeated the tuple-map check independently (0 mismatches).

The fixed normalized crosser tuple for idx is

```
K(idx) = (1, 13, 19, 22+(idx//343)%7, 29+(idx//49)%7, 36+(idx//7)%7, 43+(idx//1)%7, 50+idx%7)
```

equivalently the nested loops `a=22..28, b=29..35, c=36..42, d=43..49, e=50..56` with `e` fastest. idx0 = `(1,13,19,22,29,36,43,50)`; idx7890 = `(1,13,19,25,31,36,43,51)`; idx9219 = `(1,13,19,25,34,42,44,50)`.

The round22 WLOG normalization (P contains line0; N contains the eight N-lines crossing line0 at points 0..7, with lines 1,13,19 fixed at points0,1,2 and one of seven choices through each of points3..7) is the tracked prior input, **not reproved here**. It is independent of target `a`; tracked round25 `pback_general.cpp` dispatch gives `mode a21 -> TARGET=21, NN=13`, and tracked round25 regressions record that a21 matches tracked round24's exhaustive run. Round28 uses the same 16,807 tuples as round27 a23. The exhaustive geometry audit verifies for every one of the 16,807 tuples:

- crossers are distinct, none is line0; each meets `L0={0..7}` in exactly one point; the eight crossing points are exactly 0..7 with (1,13,19) at (0,1,2); crossers are pairwise skew;
- `Z0=(⋃_{k∈K} points(k))\L0` has size **56** for every tuple;
- `Skew0={l≠0 : points(l)∩L0=∅}` has size **343** for every tuple;
- positive candidates `Pos={l∈Skew0 : points(l)∩Z0≠∅}` and `C12=Skew0∩⋂_{k∈K}Skew(k)` satisfy `C12 = Skew0 \ Pos` exactly, avoid `L0∪Z0`, and every Z0 point lies on exactly **7** positive candidates;
- `Ω = points \ (L0∪Z0)` has size **336**; every p∈Ω lies on exactly **7** lines of Skew0.

C12 size varies by tuple: `m=|C12|` distribution `{96:504, 98:2016, 99:3864, 100:5292, 101:3402, 102:672, 103:504, 104:504, 111:48, 126:1}`; idx0 has m=103. Positive candidate counts vary in `{217,232,239,240,241,242,243,244,245,247}`. The r=|points(l)∩Z0| distribution over positive line-tuple incidences is `{1:2239488, 2:1306368, 3:435456, 4:90720, 5:12096, 6:1008, 7:48, 8:1}`. All in `audit_tuples.json/log` (`40.67` s).

An important non-uniformity: **11,220 tuples** have at least one p∈Ω with `Y_p=∅` (no C12 line through p), totalling 34,560 zero-y point-tuple incidences. The encoding handles this explicitly via unit clauses, not by asserting nonemptiness; `34,560` incidences in `11,220` tuples.

## 2. Exact direct CNF for fixed tuple K at target a=21 and proof of equivalence

### 2.1 Variables and clauses

Let target a=21, so P and N each have 21 lines. Variables and clauses as in README §1. In compact notation:

- `x_l` for every `l∈Skew0`, 343 variables. `y_m` for every `m∈C12`, m variables.
- **A (Z0)**: for every p∈Z0, `ExactlyOne{x_l : l∈Skew0, p∈l}`; all seven candidates lie in Pos.
- **B (P count)**: `Σ_{l∈Skew0} x_l = 20` via cached mtotalizer (with Tseitin auxiliaries).
- **C (Ω incidence equality)**: for every p∈Ω, `AtMostOne{x_l : l∈X_p}`, `AtMostOne{y_m : m∈Y_p}`, `x_l → (∨_{m∈Y_p} y_m)` for all l∈X_p, `y_m → (∨_{l∈X_p} x_l)` for all m∈Y_p. If Y_p=∅ the x-implications are unit `¬x_l` (7 for that p); the y-implication family is empty.
- **D (disjoint P,N)**: `¬x_m ∨ ¬y_m` for every m∈C12.
- **E (nextra count)**: `Σ_{m∈C12} y_m = 13` via second mtotalizer (cached by m); redundantly implied by A–D, retained as propagation aid and justified below.

`m` and hence the y variables/cardinality block depend on K; the x block and x auxiliaries have fixed numbering across all tuples. Layout: x vars **1..343**; x-cardinality auxiliaries **344..4,035** (`xtop=4035`, 3,692 x auxiliaries, 20,705 clauses, bound20); y vars **4,036..4,035+m** in increasing line-id order; y-cardinality auxiliaries after (`base_nv=4,035+m`; bound13). For idx0 m=103: y vars4,036..4,138, base_nv=4,138, y auxiliaries4,139..5,078 (940 auxiliaries), y block **3,691 clauses**, total **36,681 clauses**, 5,078 vars. Round27 target23 idx0 had identical var count/layout/base but y bound15 block3,682 clauses and total36,672. The x-cardinality template and all A/C/D clauses are target-independent. `postaudit_round28.py` verifies the y-block auxiliary/clause count as a function of m for every ledger row.

E is logically redundant given A–D, but is part of every ledger formula and cannot remove any valid trade because every valid normalized trade has exactly a−8=13 N-extra lines.

### 2.2 Soundness: every model projects to a valid normalized trade

Let a satisfying assignment of all clauses (including auxiliaries) be given. Ignore auxiliaries and define

```
P = {L0} ∪ { l∈Skew0 : x_l = true }
N = K ∪ { m∈C12 : y_m = true }.
```

1. **Sizes and distinctness.** B gives exactly 20 selected x-lines, so |P|=21. E gives exactly 13 selected y-lines, so |N|=8+13=21. P's lines are distinct by construction; N's likewise. K⊂N and K∩Skew0=∅ (crossers meet L0), L0∉Skew0. The only lines that could appear on both sides are C12 lines selected by both x and y; D forbids exactly that. Hence P∩N=∅ and each side has 21 distinct lines.
2. **P is a partial spread.** All x-lines lie in Skew0, so none meets L0. Suppose two distinct selected x-lines l,l' meet at point p. If p∈Z0, A's at-most-one clauses forbid both. If p∈Ω, AMO(X_p) forbids both. p∉L0 because x-lines avoid L0. Thus P's 21 lines are pairwise skew and skew to L0: P is a partial spread.
3. **N is a partial spread.** K is an audited set of 8 pairwise-skew crossers. Every y-line lies in C12 and is skew to every crosser, so no y-line meets any point of K (L0∪Z0). If two distinct selected y-lines meet, their intersection p cannot be in L0∪Z0 (C12 lines avoid both), so p∈Ω, where AMO(Y_p) forbids both. Hence N is a partial spread of 21 lines.
4. **Equal point incidence.** Let inc_P(p), inc_N(p) count selected lines of P,N through p.
   - p∈L0: inc_P(p)=1 from L0, no x-line hits L0, no y-line hits L0. inc_N(p)=1 from the unique crosser through p, no y-line. Equal (=1).
   - p∈Z0: inc_N(p)=1 from the unique crosser through p; y-lines in C12 avoid Z0. inc_P(p)=1 by A. Equal (=1).
   - p∈Ω: no line of K meets p and L0 does not meet p. Hence inc_P(p)=Σ_{l∈X_p} x_l ∈{0,1} by AMO(X_p), and inc_N(p)=Σ_{m∈Y_p} y_m ∈{0,1} by AMO(Y_p). If inc_P(p)=1, some x_l is true; its C-implication gives some y_m true, so inc_N(p)=1. Conversely if inc_N(p)=1, some y_m is true; its implication gives some x_l true, so inc_P(p)=1. Hence inc_P(p)=inc_N(p) for every p∈Ω.
   Thus incidence vectors on all 400 points are equal.
5. **The trade.** P,N are disjoint sets of 21 distinct lines each, both partial spreads, with equal point incidence. This is precisely a normalized (P,N) partial-spread trade of size 21 for tuple K. ∎

(For reference, a partial spread of 21 lines covers 21·8=168 points once, so the incidence histogram is 168 ones and 232 zeros; the a24 control shows the analogous 192 ones/208 zeros.)

**Redundancy of E.** Under A–D, selected x-lines are pairwise skew and skew to L0, so they cover 8·20=160 distinct points; A says exactly the 56 Z0 points are covered by positive x-lines once each, so the remaining 160−56=104 distinct covered points lie in Ω. By step 4, at each p∈Ω presence of P equals presence of N; N's coverage on Ω comes only from selected y-lines. Two selected y-lines cannot meet at Ω by AMO(Y_p), and C12 avoids L0∪Z0, so selected y-lines cover 8·(Σ y) distinct points, all in Ω. Therefore 8·Σy=104, i.e. Σy=13. So E is implied; adding it preserves the model set.

### 2.3 Completeness: every normalized trade for K projects to a model

Let (P,N) be any normalized partial-spread trade of size a=21 with crosser tuple K. Set `x_l=[l∈P\{L0}]` for l∈Skew0 and `y_m=[m∈N\K]` for m∈C12.

- Standard normalization gives L0∈P and K⊆N. Since P,N are partial spreads, all lines within each side are pairwise skew. P\{L0} has 20 lines, each skew to L0, hence lies in Skew0; B holds. N\K has 13 lines; each is in N and cannot meet L0 or any crosser (N partial spread), so it is skew to L0 and every K member, i.e. in C12; E holds. P∩N=∅ gives D.
- **A**: each p∈Z0 lies on exactly one K-line, so inc_N(p)=1. Equal incidence gives inc_P(p)=1. The P-line through p is not L0 and hence is a selected x-line in Skew0 containing p; exactly one is selected. Thus the exact-one clauses at p hold.
- **C**: for p∈Ω, the number of P's selected x-lines through p is inc_P(p) and of N's selected y-lines is inc_N(p), equal and each ∈{0,1} because both sides are partial spreads. Hence AMO(X_p), AMO(Y_p) hold. If x_l is selected through p, inc_P(p)=1 so inc_N(p)=1 and some y_m∈Y_p is selected: the x-implication holds. Symmetrically for each true y_m. Thus all C clauses hold.
- **Auxiliaries**: the true counts are exactly 20 and 13, so the mtotalizer encodings admit a Tseitin extension to their auxiliary variables. Hence the full CNF, including auxiliaries, is satisfiable. ∎

### 2.4 Consequence and limits of the equivalence

For each fixed K, the target21 CNF is satisfiable **iff** there exists a normalized partial-spread trade of size 21 with crosser tuple K. Hence a sound UNSAT proof of this CNF proves that tuple K has no a21 completion. Completeness is logically needed to rule out the converse encoding bug (a valid completion missing from the model set); the a24 controls in §7 empirically exercise both encoder and decoder on real trades, and the target21 bound blocks are additionally semantically SAT-tested at counts 20/13 and neighbors. The equivalence argument is not checked by a proof assistant; it is a mathematical proof over the audited finite geometry (`audit_tuples.py`) plus trusted correctness of PySAT's mtotalizer encoding.

## 3. CNF size statistics (all 16,807 target21 formulas)

| metric | min | median | mean | max | total |
|---|---:|---:|---:|---:|---:|
| total vars nv | 4,985 | 5,051 | 5,039.49 | 5,317 | 84,698,737 |
| base vars (x + y + x-card aux; no y-card aux) | 4,131 | 4,135 | 4,134.94 | 4,161 | 69,495,861 |
| total clauses | 35,991 | 36,496 | 36,393.57 | 38,339 | 611,666,783 |
| base clauses (A,C,D) | 12,104 | 12,208 | 12,208.78 | 12,782 | 205,193,024 |
| C12 size m | 96 | 100 | 99.94 | 126 | 1,679,616 |

nv distribution `{4985:504, 5003:2016, 5014:3864, 5051:5292, 5060:3402, 5069:672, 5078:504, 5087:504, 5152:48, 5317:1}` tracks m. For idx0: 5,078 vars, 36,681 clauses (x vars1..343; x-card aux344..4,035; y vars4,036..4,138; y-card aux4,139..5,078; base_nv4,138; base clauses12,285; y-card bound13 clauses3,691). For comparison, target23 idx0 is 5,078 vars/36,672 clauses; the difference is the y-bound block. Target21 and target24 at idx7890 happen to share nv5,060 and clause count36,534 but are different formulas (bounds20/13 vs23/16; `preflight_round28.py` asserts `cl21 != cl24` and the forced a24 projection is UNSAT on target21).

## 4. Proof logging, deletion-free storage and independent checking

### 4.1 Solver trace

Each worker used `pysat.solvers.Cadical195(bootstrap_with=clauses, with_proof=True)`, `solve()`, `get_proof()`, then `delete()`. PySAT 1.9.dev27's `get_proof()` converts CaDiCaL's binary proof trace to text lines. A trace consists of addition lines and `d …` deletion lines. We form

```
additions = [line for line in trace if not line.startswith("d ")]
raw_bytes = ("\n".join(additions) + "\n").encode("ascii")
```

and check that one of the last three addition lines is the empty clause `0`. `full/results_sorted.tsv` records original total/add/del line counts; totals: `147,199,744` original trace lines = `69,719,565` additions + `77,480,179` deletions. The stored proof is only the addition prefix-filtered trace, so it is **deletion-free DRAT**; no lemma or clause is modified. All 16,807 rows are `deletion_free`; no `full_with_deletions` fallback was needed.

### 4.2 Checker invocation and requirement

For each tuple the worker writes the exact `clauses` list (same Python object passed to CaDiCaL) as DIMACS, records its SHA256, writes a fresh addition-only trace to a worker-private temp file, and executes

```
drat-trim.exe <tmp-cnf> <tmp-addition-only-proof>
```

with 240 s timeout. A row becomes `UNSAT_VERIFIED` only if process exit code is 0 **and** stdout matches `^s VERIFIED$`. Checker-reported verification time, core clause/lemma counts, resolution steps, RAT count and redundant literal count are parsed into the row. Stored proof path: `full/proofs/a21_idxNNNNN.additions.drat.xz` = `lzma.compress(raw_bytes, preset=6)` (XZ container), written atomically via `.tmpPID`+replace. No `REJECTED` proof exists; no SAT/unknown/exception alert exists in the final state.

### 4.3 drat-trim provenance and pilot smoke

- Source from tracked `research/experiments/w37-lrat-a23-round27-20261227/drat-trim.c` (SHA256 `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`), which equals tracked vendor `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c` (upstream drat-trim commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`).
- Local compile with GCC 15.2.0 (`gcc (Rev8, Built by MSYS2 project) 15.2.0`), `gcc -std=c99 -O2 -Dgetc_unlocked=getc -o drat-trim.exe drat-trim.c`; our scratch-built binary SHA256 `7f0c9b242deee46926836e3e58993f13795e6229e105488866f2fb1ce6943ec9`. It differs from round27's recorded exe hash `a44dbc…`; both are local builds from the same source/flags in different scratch directories. The difference is noted, not hidden; the binary used here was smoke-tested.
- Smoke: the local `drat-trim.exe` checked the tracked round27 pilot pair (`a23_idx0_mtotalizer.cnf` + `a23_idx0_additions_only.drat`, copied temporarily for the test) and printed `s VERIFIED`, exit 0 (`drat_trim_round27_pilot.log`). The pilot artifacts were then removed from scratch; they remain tracked in round27.
- `lrat-check.exe`/pilot LRAT was not rerun for round28; all 16,807 round28 proofs are checked by drat-trim.

## 5. Full-run ledger and aggregate results

Authoritative sorted ledger `full/results_sorted.tsv`: 16,807 data rows, 34 columns, SHA256 `9f2672a009dfa3cb084f49af826bc1f0c09f28487ebe9c4f80ea84080520139d`. Raw completion-order `full/results.tsv` SHA256 `dadb9115a246bb87b425b3fd51e84fee504ced4db5f1658276c8cb3681bbc937`; `postaudit_round28.py` confirms both contain identical verified rows per index. `full/results_summary_all.json` (SHA256 `9d258d428a2b49feb57345e2c1d06922f5e121352db965b72bdad9e9dbebe923`) records aggregates and integrity audit. `summarize.py` asserts exactly indices0..16806 each once, all status `UNSAT_VERIFIED`, all drat status `VERIFIED`, all exits0; it reported **16807 all UNSAT_VERIFIED, artifacts checked16807 bad0**.

| quantity | sum | mean | median | min | max |
|---|---:|---:|---:|---:|---:|
| CaDiCaL conflicts | **23,231,358** | 1,382 | 1,266 | 292 | 216,241 |
| CaDiCaL decisions | **27,019,291** | 1,608 | 1,486 | 337 | 252,840 |
| CaDiCaL propagations | **6,240,194,824** | 371,285 | 322,884 | 65,120 | 31,287,495 |
| restarts | **199,454** | 12 | 8 | 0 | 4,069 |
| `solve()` seconds | **3,517.4025** | 0.2093 | 0.1669 | 0.0360 | 33.3474 |
| original trace lines | **147,199,744** | 8,758 | 6,194 | 1,660 | 557,346 |
| retained DRAT addition lines | **69,719,565** | 4,148 | 3,193 | 947 | 271,419 |
| dropped deletion lines (not stored) | **77,480,179** | 4,610 | 2,945 | 574 | 285,927 |
| decompressed additions bytes | **1,720,181,349** | 102,349 | 81,684 | 27,313 | 19,066,180 |
| stored xz bytes | **407,253,428** | 24,231 | 20,176 | 7,304 | 3,948,192 |
| drat-trim verification seconds | **8,403.3830** | 0.5000 | 0.4510 | 0.1570 | 41.5320 |
| drat-trim core lemmas | **16,019,944** | 953 | 810 | 206 | 177,743 |
| drat-trim total lemmas | **69,736,372** | 4,149 | 3,194 | 948 | 271,420 |
| drat-trim resolution steps | **634,849,627** | 37,773 | 31,674 | 7,974 | 7,858,090 |
| drat-trim core clauses | **51,083,159** | 3,039 | 2,974 | 1,605 | 13,766 |
| drat-trim redundant literals | **10,476,249** | 623 | 497 | 70 | 137,594 |
| drat-trim RAT lemmas in core | **0** | 0 | 0 | 0 | 0 |
| worker wall (build+solve+check+store) seconds | **28,757.2204** | 1.7110 | 1.5278 | 0.5962 | 111.7255 |

Notes: `solve_s`/`drat_time_s` are wall durations inside concurrent workers sharing a loaded host (they include contention, e.g. preflight a24 control showed the same 4,566 conflicts but wall7.63 s vs round27's idle0.32 s); sums are CPU-like totals of wall durations, not end-to-end elapsed. Worker wall includes first-tuple per-process geometry/cardinality-cache setup (the x-cardinality template costs a few seconds once per fresh process), spawn overhead, proof compression and storage. Raw additions bytes exact `1,720,181,349` = `1.6020` GiB; xz total exact `407,253,428` = `388.39` MiB; compression ratio `0.23675`. drat-trim resolved `634,849,627` resolution steps with `16,019,944` core lemmas out of `69,736,372` lemmas and 0 RAT lemmas in every core. Heavy-tail lists are also in `full/results_summary_all.json` (`top_xz`, `top_solve_s`, `top_conflicts`, `top_drat_time_s`).

The heavy tail is dominated by the single hard tuple **idx 9219** (m=126, the unique m=126 tuple; crossers `1,13,19,25,34,42,44,50`); excluding it, the next-largest compressed proof is 259,768 B (idx4530), next-largest solve 2.5765 s (idx5078), next-highest conflicts 8,666 (idx12847), next-largest drat-trim time 2.9070 s (idx5024).

| rank | by xz size idx (xz B, conflicts, solve s) | by raw size idx (raw B, xz B) | by solve s idx (solve s, conflicts) | by drat time idx (drat s, xz B) |
|---:|---|---|---|---|
| 1 | idx9219 (3,948,192, 216,241, 33.3474) | idx9219 (19,066,180, 3,948,192) | idx9219 (33.3474, 216,241) | idx9219 (41.5320, 3,948,192) |
| 2 | idx4530 (259,768, 8,464, 1.8898) | idx4530 (1,312,422, 259,768) | idx5078 (2.5765, 8,533) | idx5024 (2.9070, 234,024) |
| 3 | idx10726 (258,140, 8,471, 1.4886) | idx10726 (1,280,437, 258,140) | idx3931 (2.5270, 8,048) | idx6497 (2.5920, 216,624) |
| 4 | idx12847 (245,496, 8,666, 2.0668) | idx12847 (1,260,653, 245,496) | idx7382 (2.4151, 7,422) | idx12250 (2.2890, 177,684) |
| 5 | idx9330 (243,400, 6,864, 1.6123) | idx2313 (1,229,192, 243,104) | idx700 (2.2915, 7,286) | idx5333 (1.8100, 212,212) |
| 6 | idx2313 (243,104, 7,901, 1.4923) | idx9330 (1,227,237, 243,400) | idx9311 (2.2530, 6,452) | idx4133 (1.7440, 214,892) |
| 7 | idx320 (240,288, 8,217, 1.6733) | idx320 (1,210,387, 240,288) | idx3485 (2.2233, 6,437) | idx13742 (1.6040, 217,956) |
| 8 | idx5078 (239,688, 8,533, 2.5765) | idx5024 (1,205,814, 234,024) | idx7394 (2.1955, 7,874) | idx3855 (1.5750, 21,888) |

The single largest compressed proof is idx **9219** (crossers `1,13,19,25,34,42,44,50`, m=126): raw 19,066,180 B, xz 3,948,192 B, 271,419 addition lines, 216,241 conflicts, solve 33.3474 s, drat-trim 41.5320 s, core lemmas 177,743 of 271,420, 7,858,090 resolution steps. It accounts for 0.97% of all stored xz bytes; every proof is below 3.77 MiB compressed and below 18.18 MiB raw.

### 5.1 Stored-artifact integrity

`summarize.py` read every proof file for all16,807 rows, checked compressed length and SHA256 against the ledger, decompressed the XZ stream, checked raw length and SHA256, decoded ASCII, required last line exactly `0`, no line starting `d `, exact addition-line count, and checked the proof directory contains exactly the expected **16,807 files with no unexpected/temporary entries**. Result: `"checked":16807,"bad_count":0,"all_xz_and_raw_sha_match":true,"total_xz_bytes":407,253,428,"total_raw_bytes":1,720,181,349,"proof_files_count":16807,"unexpected_files":[]`. This validates retained evidence integrity and that stored xz files exactly match the raw proofs that drat-trim verified during production (raw proof SHA256 was computed from the exact bytes written to the temp proof before compression).

`postaudit_round28.py` (elapsed `0.35` s) then checked all 16,807 ledger rows: crossers equal the tuple map; for every m the y-mtotalizer aux/clause count is constant and `nv=base_nv+y_aux(m)`, `base_nv=4035+m`, `nclauses=base_clauses+20,705+y_clauses(m)`; all proof paths are `a21_idxNNNNN.additions.drat.xz`; statuses/drat/mode/RAT-core0 consistent; both ledgers agree. It also compared all 184 rows of the pre-run target21 CNF SHA256 snapshot (`preflight_round28.json`) with the worker ledger: **184/184 cnf_sha256, nv, base_nv, nclauses, base_clauses, c12_count equal**.

### 5.2 Post-run independent re-verification sample

`reverify_sample.py` selected **204** tuples: all169 indices `0,100,...,16800`, plus boundary/pilot/heavy-adjacent indices `{0,1,7855,7873,7874,7886,7890,9219,16806}`, plus top10 by xz size, solve time, conflicts and drat-trim time from this run. For each, in a fresh Python process, it regenerated clauses from final `encode.py` with target21, rebuilt DIMACS bytes and required SHA256 equality with the worker-recorded `cnf_sha256`; read the stored `.drat.xz`, checked xz/raw SHA256; decompressed it to a fresh temp file and invoked drat-trim anew. Result **204/204 reverified OK, bad0, elapsed92.59 s** (`full/reverify_sample.json`, SHA256 `b77157737dcb99538c0f13c784168d384e5bd1eddd63616fc2799e2c431a6b81`; `full/reverify_sample.log`). This includes the largest-proof indices and confirms the retained compressed artifacts, not merely in-run temporary files, check successfully against the exact recorded target21 CNFs.

## 6. Run history, timing and cleanup

Round28 executed a **single uninterrupted final run** (`full/run_round28.log`, SHA256 `4c8faf8ecbab6f0b364b018c962fc8d0835f54d2474483f9527431af52031dc8`; summary `full/run_summary_20261227_181212.json`). It started `2026-12-27 17:27:24`, finished `2026-12-27 18:12:12 (approx from summary-file mtime; JST local)`, elapsed `2687.50` s, 12 workers, `--chunk-size 300 --retry-rounds 2 --progress-every 25`. `run_all.py` is the round27 final chunked runner generalized to TARGET=21: a fresh `ProcessPoolExecutor(max_workers=12)` is created for each 300-tuple chunk (57 chunks for 16,807 tuples; at most ~25 tasks per worker lifetime in balanced operation), clean `full/tmp` between chunks, atomic proof writes, and `--resume` would recompute only missing indices. The run verified `16,807`/`16,807` rows at `6.25` rows/s over `57` pool generations, stored this run xz `388.39` MiB/raw `1640.49` MiB, with `0` alerts, `0` incomplete-chunk/retry lines, 0 bad attempts. No restart/resume was needed.

Performance note: round27's a23 run averaged9.90 rows/s solo. This round28 a21 run averaged `6.25` rows/s because it overlapped a sibling 12-worker a22 round28 run on the same 8-core/16-thread machine at load100% for most of the window (the sibling was resumed mid-window). The target21 formulas are broadly similar to target23's, and the same single hard tuple idx9219 (unique m=126) dominates the tail; its target21 wall timings under load are larger than round27's isolated numbers (see §5). Wall timings in the ledger are therefore contention-inflated and are not used as computational complexity evidence.

No crash, worker recycling exception, SAT row, proof failure or pool-stall occurred. `full/proofs/` contains exactly the 16,807 expected `.additions.drat.xz` files, no temp leftovers (`summarize.py`: unexpected_files[]). Root curates tracking and cleanup; all compressed proofs remain in scratch for root's ledger/cleanup decision.

## 7. Controls and faithfulness audits in detail

1. **All-tuple finite geometry/tuple audit** (`audit_tuples.py/.log/.json`): `40.67` s; checks listed in §1. This detects any mismatch between the encoder's assumed geometry/decomposition and tracked round25 inputs or any non-uniform tuple violating candidate-count assertions. `preflight_round28.py` independently checked `crossers_for_idx` vs tracked `progress_final.tsv` for all 16,807 (0 mismatches).
2. **Target23 byte-regression** (`preflight_round28.py`, 22 indices): generalized encoder with target23 reproduces tracked round27 `full/results_sorted.tsv` `cnf_sha256` exactly for every tested idx (all every1000th 0..16000 plus1,100,7890,9219,16806), and matching nv/nclauses/base_clauses/c12_count. Because target23's x block, A/C/D base clauses and target-independent code were unchanged, and target21 uses the same code path with bounds20/13, this pins the generalization to the two cardinality parameters. Target21 idx0 differs from target23 idx0 only in y-block clause count (3,691 vs3,682; total36,681 vs36,672).
3. **Target21 bound semantics** (preflight §3): for one representative of each m in `{96,98,99,100,101,102,103,104,111,126}` (indices `{16,8,3,1,4,56,0,60,632,9219}` respectively), the CNF's x-block was asserted list-equal to `CardEnc.equals(range(1,344), bound=20, top_id=343, mtotalizer)` and the y-block list-equal to `CardEnc.equals(ylits, bound=13, top_id=base_nv, mtotalizer)`; both differ from the target23 bounds22/15. Direct CaDiCaL tests on each block with forced literal counts accept only the bound: x `{19:UNSAT,20:SAT,21:UNSAT}`, y `{12:UNSAT,13:SAT,14:UNSAT}` for all ten m values. This is a semantic check of the exact bound values in both blocks, not just a variable-name check. Base clause counts were independently derived from geometry/meta: A_atleast1 56, A_atmost1 1176, C_AMO_x 7056, C_x_imp_ORy 2352, C_AMO_y=sum_p C(ycnt_p,2), C_y_imp_ORx=sum_p ycnt_p=8m, D m; sum equals base_clauses; literals bounded and duplicate-free; max var equals nv.
4. **a24 positive control with final encoder** (`preflight_round28.py`, `control_verify.log`): `build_instance(24,7890,...)` bounds23/16, m101, nv5060, clauses36534. CaDiCaL **SAT**, `4,566` conflicts, `5,518` decisions, `1,040,720` propagations, `66` restarts, wall `7.627` s under concurrent a22 load. `decode_model` gives P=`[0,64,91,95,144,148,159,168,170,176,192,225,241,268,281,291,308,313,337,352,365,374,383,391]`, N=`[1,13,19,25,31,36,43,51,70,88,151,161,163,173,178,227,270,282,306,315,355,370,373,381]`. Copied tracked round25 `verify_found.py` output `VERIFIED {"ok":true,"a":24,"sizes":[24,24],"incidence_hist":{"0":208,"1":192},"partial_spread":true,"disjoint":true,"equal_incidence":true,"pairwise_skew_both":true,...}`. Decoded trade is the same structure as round27's control witness.
5. **Tracked round25 a24 FOUND witness accepted under forced projection** (`preflight_round28.py`): forcing every xvar/yvar literal to membership in tracked `control24_progress.tsv.FOUND.json` P/N on target24 idx7890 returned SAT and decoded sets equal tracked P/N exactly. The identical forced projection on target21 idx7890 was **UNSAT**. Thus both a freshly decoded model and the prior independently found a24 trade satisfy target24, while target21 correctly rejects an a24-size trade.
6. **Checker smoke** (§4.3): local binary verifies tracked round27 pilot additions-only DRAT exit0.
7. **Artifact integrity + post-run resample + postaudit** (§5.1–5.2): all retained compressed/raw proofs hash-match; `204` fresh independent drat-trim runs all VERIFIED; all rows metadata and 184/184 pre-run CNF snapshot hashes match.

No counterexample or failure was observed in any control. Residual unformalized bridge remains the mathematical equivalence in §2 and trusted solver/checker/mtotalizer code.

## 8. Scope, trust base and non-claims

- **Established here:** For every idx0..16806, exact fixed-tuple target21 CNF `F_idx` is UNSAT, witnessed by a retained deletion-free DRAT trace independently checked by drat-trim. Ledger complete (16,807 distinct indices), statuses all verified, stored artifacts intact, all rows match expected target21 metadata and pre-run CNF snapshot sample.
- **Mathematical bridge:** §2 proves `F_K` models ↔ normalized partial-spread a21 trades with crosser tuple K. Finite geometry/tuple identities audited exhaustively. Round22 normalization that every normalized trade appears among these16,807 tuples, and round24's a21 target parameters, are prior tracked input, cited not reproved. Therefore, conditional on that normalization and §2 plus trusted drat-trim, **no normalized partial-spread trade a=21 exists**.
- **Relation to tracked results:** tracked round24/round25 report a21 already excluded by exhaustive homogeneous exact backtracking (round25 regression: mode a21 matches tracked round24 rows). Round28 is not the first computational evidence against a21; its contribution is replacing that aggregate exhaustive-run evidence with per-tuple UNSAT DRAT certificates checked by a separate proof checker.
- **Not claimed:** no end-to-end Lean/Coq formalization; no formally verified encoder extraction or normalization proof; no classification of a≥24 or a≠21 (except a24 positive control); nothing about nonpartial/asymmetric trades or other problem families; a22/a23 are separate round28 work by other teammates and are not claimed here; no new theorem beyond machine-checking the a21 normalized partial-spread negative. Proofs are per-tuple CNF UNSAT certificates, not one proof object for the whole theorem.
- **Trusted components:** Python3.12.13/PySAT1.9.dev27 binary extension, CaDiCaL1.9.5 proof generation, PySAT binary-to-text proof conversion, Python lzma/xz, drat-trim checker compiled from pinned tracked source, OS/filesystem hashing. Hashes/versions in `provenance.json` and ledger. `drat-trim.exe` is scratch-built, not tracked.
- **No tracked edits/commits:** work confined to `scratch/drat-a21-round28/` (git-ignored). Confirm `git status --short` from repo root; scratch artifacts do not appear. Pre-existing unrelated tracked modifications in the workspace from other work were not touched.

## 9. Root tracking suggestion and scratch retention

Root plans to track compact evidence: `full/results_sorted.tsv`, `full/results_summary_all.json`, `full/reverify_sample.json`, `results_summary.json`, `provenance.json`, `encode.py`, `run_all.py`, `summarize.py`, `reverify_sample.py`, `preflight_round28.py/json`, `postaudit_round28.py/json`, `audit_tuples.py/json/log`, `control_a24_idx7890_verify_input.json`, `control_verify.log`, `drat_trim_round27_pilot.log`, `full/run_round28.log`, `full/run_summary_*.json`, README/REPORT, and the retained proof directory as evidence if desired. The 16,807 xz proofs (`388.39` MiB) stay in scratch until root decides; this teammate has not deleted them.

## 10. File hashes (selected; full list in `provenance.json`)

- `full/results_sorted.tsv` `9f2672a009dfa3cb084f49af826bc1f0c09f28487ebe9c4f80ea84080520139d`
- `full/results.tsv` `dadb9115a246bb87b425b3fd51e84fee504ced4db5f1658276c8cb3681bbc937`
- `full/results_summary_all.json` `9d258d428a2b49feb57345e2c1d06922f5e121352db965b72bdad9e9dbebe923`
- `full/reverify_sample.json` `b77157737dcb99538c0f13c784168d384e5bd1eddd63616fc2799e2c431a6b81`
- `full/run_round28.log` `4c8faf8ecbab6f0b364b018c962fc8d0835f54d2474483f9527431af52031dc8`
- `postaudit_round28.json` `0d5313ef86766dd71ee401d9204db4fe461ecab057e6e3e5ac9a8ab1f5aace84`; `preflight_round28.json` `f265b6c7b67a4ad1d7f8944e3c505df5451a1fdd4944965ad03df943f1ed2c07`; `audit_tuples.json` `fed366f35396400b3d30c469f328eaf0aca0c903eef7df2f7ffba246bfebf441`
- `results_summary.json` `716673491f7b6761490bdb255d4a9821973d71dbb6a194ed274e4112c7480b67`; `provenance.json` `057efceb82f362b31a0c2d8f71c1c2fa85a49dbecc1839c5da3f3c8591b16607`
- `encode.py` `d695ac24ab54398f0bb3ababa1ca8c76d6f94085664e79a2a7984d5cb3ef98f0`; `encode_worker_snapshot_round28.py` `d695ac24ab54398f0bb3ababa1ca8c76d6f94085664e79a2a7984d5cb3ef98f0`; `run_all.py` `c0763c2dd4948baa39c5aa63e6f1e99e77e378f2474bfbe825dc37fc60685e3a`; `summarize.py` `eee60c94840720c7ed3455be54407c168cfe198d0773f361dfc420414d70de43`; `reverify_sample.py` `ce596cf00066e3b7450ff3a4018e6a9c7e89e9c3a05d87026310891f6af922f0`; `preflight_round28.py` `b640f5154c5a65f2c1f9ba19bf7dd57ae0ae23228b6ed55d833ee32f852e47ba`; `postaudit_round28.py` `5dbfb98a55c35cd4e1cb69d9205bb5825a906d6a8ccc6b242b936b3dad11e7ea`; `finalize_round28.py` `8a1f784901f2c26d0309d24eadde6acc29b5dde2d2ebd8ccc6a78c279e36f867`
- `drat-trim.c` `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`; `drat-trim.exe` `7f0c9b242deee46926836e3e58993f13795e6229e105488866f2fb1ce6943ec9`; `verify_found.py` `dc1f6386d220b044e1b0dca134534cae05e87851994fda4dc3ef2e650b30a019`; `common.py` `12b0eff70eb61a6184d3fd31905e4c7d909ba52f5c9b2d61d128ee82379cf048`; `audit_tuples.py` `b67f9dc809777ca7ffce1cde9c035f262cb2a279514525886e225e40397aa0dc`
- tracked input `geom.txt` `2678e285910db2c48095f564863e23ef72d566c9ebb955ef51234c5c3fb63d88`; tracked `progress_final.tsv` `ac34c4fba7916097e4b35bb00217603c871b3d9d739847115713590c0a1528e9`; tracked round27 ledger SHA `f299553966bab9fe98344806d00054736290777b1be483e8ff68b4c9a3e668b9`.
