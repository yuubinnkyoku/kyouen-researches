# REPORT — round27 tuple-level DRAT certificates for normalized partial-spread trades a=23

Scratch-only research record for task-126, 2026-12-27 (JST). No commits, no tracked edits.
All paths below are relative to `scratch/lrat-pilot-round27/` unless stated otherwise.

## 0. Result in one paragraph

For **all 16,807** round25 normalized a=23 crosser tuples `idx=0..16806`, the fixed-tuple direct CNF of `encode.py` was solved **UNSAT** by PySAT's CaDiCaL 1.9.5 with proof logging. Each CaDiCaL trace was reduced to its addition-only (deletion-free) DRAT trace, xz-compressed and retained. A locally compiled, independently sourced **drat-trim** then checked every retained proof against the exact regenerated DIMACS CNF: **16,807/16,807 `s VERIFIED`, exit 0, 0 failures, 0 missing, 0 SAT, 0 RAT lemmas in any core**. `full/results_sorted.tsv` is the per-tuple ledger; `full/proofs/` holds 357.84 MiB of compressed proofs. A full rehash/decompression audit of all 16,807 artifacts found 0 mismatches, and a fresh drat-trim recheck of a deterministic 209-tuple sample (including the pilot, crash-boundary and heavy-tail tuples) re-verified 209/209. The remaining logical bridge is the encoding equivalence proved in §2 plus the prior tracked round22 normalization; it is not Lean-formalized (see §8).

## 1. Geometry, normalization input and tuple mapping

`encode.py` obtains W(3,7) from the tracked `research/experiments/w37-quotient-exact-20261206/quotient.py` (`Q.geometry(7)`), sorts each line's 8 point ids and asserts 400 points/400 lines. `audit_tuples.py` checked that this ordered geometry is **identical to tracked round25 `geom.txt`** and that `crossers_for_idx(idx)` agrees with the crossers column of tracked `progress_final.tsv` for **all 16,807 rows (0 mismatches)**.

The fixed normalized crosser tuple for idx is

```
K(idx) = (1, 13, 19, 22+(idx//343)%7, 29+(idx//49)%7, 36+(idx//7)%7, 43+(idx//1)%7, 50+idx%7)
```

equivalently the nested loops `a=22..28, b=29..35, c=36..42, d=43..49, e=50..56` of `pback_general.cpp`, with `e` fastest. idx0 = `(1,13,19,22,29,36,43,50)`; idx7890 = `(1,13,19,25,31,36,43,51)`; idx9219 (heaviest) = `(1,13,19,25,34,42,44,50)`.

The round22 WLOG normalization (P contains line0; N contains the eight N-lines crossing line0 at points 0..7, with lines 1,13,19 fixed at points0,1,2 and one of seven choices through each of points3..7) is the tracked prior input; it is **not reproved here**. The audit verifies the resulting finite geometry identities for every one of the 16,807 tuples:

- crossers are distinct, none is line0; each meets `L0={0..7}` in exactly one point; the eight crossing points are exactly 0..7 with (1,13,19) at (0,1,2); crossers are pairwise skew;
- `Z0=(⋃_{k∈K} points(k))\L0` has size **56** for every tuple;
- `Skew0={l≠0 : points(l)∩L0=∅}` has size **343** for every tuple;
- positive candidates `Pos={l∈Skew0 : points(l)∩Z0≠∅}` and `C12=Skew0∩⋂_{k∈K}Skew(k)` satisfy `C12 = Skew0 \ Pos` exactly, avoid `L0∪Z0`, and every Z0 point lies on exactly **7** positive candidates;
- `Ω = points \ (L0∪Z0)` has size **336**; every p∈Ω lies on exactly **7** lines of Skew0.

C12 size varies by tuple: `m=|C12|` distribution `{96:504, 98:2016, 99:3864, 100:5292, 101:3402, 102:672, 103:504, 104:504, 111:48, 126:1}`; idx0 has m=103. Positive candidate counts vary in `{217,232,239,240,241,242,243,244,245,247}`. The r=|points(l)∩Z0| distribution over positive line-tuple incidences is `{1:2239488, 2:1306368, 3:435456, 4:90720, 5:12096, 6:1008, 7:48, 8:1}` (one line can meet eight Z0 points). All this is in `audit_tuples.json/log`.

An important non-uniformity: **11,220 tuples** have at least one p∈Ω with `Y_p=∅` (no C12 line through p), totalling 34,560 zero-y point-tuple incidences. The encoding handles this explicitly via unit clauses, not by asserting nonemptiness.

## 2. Exact direct CNF for a fixed tuple K and proof of equivalence

### 2.1 Variables and clauses

Let target a=23, so P and N each have 23 lines. Variables and clauses as in README §1. In compact notation:

- `x_l` for every `l∈Skew0`, 343 variables. `y_m` for every `m∈C12`, m variables.
- **A (Z0)**: for every p∈Z0, `ExactlyOne{x_l : l∈Skew0, p∈l}`; all seven candidates lie in Pos.
- **B (P count)**: `Σ_{l∈Skew0} x_l = 22` via a cached mtotalizer (with Tseitin auxiliaries).
- **C (Ω incidence equality)**: for every p∈Ω,
  `AtMostOne{x_l : l∈X_p}`, `AtMostOne{y_m : m∈Y_p}`,
  `x_l → (∨_{m∈Y_p} y_m)` for all l∈X_p,
  `y_m → (∨_{l∈X_p} x_l)` for all m∈Y_p.
  If Y_p=∅ the x-implications are unit `¬x_l` (7 for that p); the y-implication family is empty.
- **D (disjoint P,N)**: `¬x_m ∨ ¬y_m` for every m∈C12.
- **E (nextra count)**: `Σ_{m∈C12} y_m = 15` via a second mtotalizer (cached by m).

`m` and hence the y variables/cardinality block depend on K; the x block and x auxiliaries have fixed numbering across all tuples. Final layout: x vars **1..343**; x-cardinality auxiliaries **344..4,035** (`xtop=4035`, i.e. 3,692 x auxiliaries, 20,705 clauses); y vars **4,036..4,035+m** in increasing line-id order; y-cardinality auxiliaries after (for idx0 m=103: y vars4,036..4,138, base_nv=4,035+103=4,138, y aux4,139..5,078 =940 auxiliaries/3,682 clauses, total5,078 vars/36,672 clauses). `full/results_sorted.tsv` records nv, base_nv=xtop+m, nclauses and base_clauses per tuple. Cardinality bounds validated: target−1=22, target−8=15.

E is logically redundant given A–D (next paragraph), but is part of every ledger formula and cannot remove any valid trade because every valid normalized trade has exactly a−8=15 N-extra lines. It was retained as a propagation aid; its redundancy is a proof obligation, discharged here.

### 2.2 Soundness: every model projects to a valid normalized trade

Let a satisfying assignment of all clauses (including auxiliaries) be given. Ignore auxiliaries and define

```
P = {L0} ∪ { l∈Skew0 : x_l = true }
N = K ∪ { m∈C12 : y_m = true }.
```

1. **Sizes and distinctness.** B gives exactly 22 selected x-lines, so |P|=23. E gives exactly 15 selected y-lines, so |N|=8+15=23. P's lines are distinct by construction; N's likewise. K⊂N and K∩Skew0=∅ (crossers meet L0), L0∉Skew0. The only lines that could appear on both sides are C12 lines selected by both x and y; D forbids exactly that. Hence P∩N=∅ and each side has 23 distinct lines.

2. **P is a partial spread.** All x-lines lie in Skew0, so none meets L0. Suppose two distinct selected x-lines l,l' meet at a point p. If p∈Z0, A's at-most-one clauses forbid both. If p∈Ω, the AMO(X_p) clause forbids both. p∉L0 because x-lines avoid L0. Thus P's 23 lines are pairwise skew and all skew to L0: P is a partial spread.

3. **N is a partial spread.** K is an audited set of 8 pairwise-skew crossers. Every y-line lies in C12 and is skew to every crosser, so no y-line meets any point of K (L0∪Z0). If two distinct selected y-lines meet, their intersection p cannot be in L0∪Z0 (C12 lines avoid both), so p∈Ω, where AMO(Y_p) forbids both. Hence N is a partial spread of 23 lines.

4. **Equal point incidence.** Let inc_P(p), inc_N(p) be the number of selected lines of P,N through p.
   - p∈L0: inc_P(p)=1 from L0, no x-line hits L0, no y-line hits L0. inc_N(p)=1 from the unique crosser through p, no y-line. Equal (=1).
   - p∈Z0: inc_N(p)=1 from the unique crosser through p; y-lines in C12 avoid Z0. inc_P(p)=1 by A (exactly one selected x-line through p; L0 absent). Equal (=1).
   - p∈Ω: no line of K meets p (crossers' points are L0∪Z0) and L0 does not meet p. Hence inc_P(p)=Σ_{l∈X_p} x_l ∈{0,1} by AMO(X_p), and inc_N(p)=Σ_{m∈Y_p} y_m ∈{0,1} by AMO(Y_p). If inc_P(p)=1, some x_l is true; its C-implication gives some y_m true, so inc_N(p)=1. Conversely if inc_N(p)=1, some y_m is true; its implication gives some x_l true, so inc_P(p)=1. Hence inc_P(p)=inc_N(p) for every p∈Ω.
   Thus incidence vectors on all 400 points are equal.

5. **The trade.** P,N are disjoint sets of 23 distinct lines each, both partial spreads, with equal point incidence. This is precisely a normalized (P,N) partial-spread trade of size 23 for tuple K. ∎

(For reference, a partial spread of 23 lines covers 23·8=184 points once, so incidence histogram is 184 ones and 216 zeros; the a24 control witness shows the analogous 192 ones/208 zeros.)

**Redundancy of E.** Under A–D, count incidences of selected P-lines with points. Selected x-lines are pairwise skew and skew to L0, so they cover 8·22=176 distinct points; A says exactly the 56 Z0 points are covered by positive x-lines once each, so the remaining 176−56=120 distinct covered points lie in Ω. By step 4, at each p∈Ω presence of P equals presence of N; N's coverage on Ω comes only from selected y-lines. Two selected y-lines cannot meet at Ω by AMO(Y_p), and C12 avoids L0∪Z0, so selected y-lines cover 8·(Σ y) distinct points, all in Ω. Therefore 8·Σy=120, i.e. Σy=15. So E is implied; adding it preserves the model set.

### 2.3 Completeness: every normalized trade for K projects to a model

Let (P,N) be any normalized partial-spread trade of size a=23 with crosser tuple K. Set `x_l = [l∈P\{L0}]` for l∈Skew0 and `y_m=[m∈N\K]` for m∈C12.

- Standard normalization gives L0∈P and K⊆N (N's eight lines crossing L0 are exactly K). Since P,N are partial spreads, all lines within each side are pairwise skew. P\{L0} has 22 lines, each must be skew to L0 (P partial spread), hence lies in Skew0; B holds. N\K has 15 lines; each is in N and cannot meet L0 or any crosser (N partial spread), so it is skew to L0 and every K member, i.e. in C12; E holds. Also P∩N=∅, so D holds.
- **A**: each p∈Z0 lies on exactly one K-line, so inc_N(p)=1. Equal incidence gives inc_P(p)=1. The P-line through p is not L0 and hence is a selected x-line in Skew0 containing p; exactly one is selected. Thus the exact-one clauses at p hold.
- **C**: for p∈Ω, P's selected x-lines through p number inc_P(p) and N's selected y-lines through p number inc_N(p) (K has no points in Ω), both equal and each ∈{0,1} because both sides are partial spreads. Hence AMO(X_p), AMO(Y_p) hold. If x_l is selected through p, inc_P(p)=1 so inc_N(p)=1 and some y_m∈Y_p is selected: the x-implication holds. Symmetrically for each true y_m: inc_N(p)=1 ⇒ inc_P(p)=1 ⇒ some x_l through p true. Thus all C clauses hold.
- **Auxiliaries**: the true counts are exactly 22 and 15, so the mtotalizer encodings admit a Tseitin extension to their auxiliary variables. Hence the full CNF, including auxiliaries, is satisfiable. ∎

### 2.4 Consequence and limits of the equivalence

For each fixed K, the CNF is satisfiable **iff** there exists a normalized partial-spread trade of size 23 with crosser tuple K. Hence a sound UNSAT proof of this CNF proves that tuple K has no completion. Completeness is logically needed to rule out the converse encoding bug (a valid completion missing from the model set); the a24 controls in §7 empirically exercise both the encoder and decoder on real trades. The equivalence argument is not checked by a proof assistant; it is a mathematical proof over the audited finite geometry (`audit_tuples.py`) plus the trusted correctness of PySAT's mtotalizer encoding.

## 3. CNF size statistics (all 16,807 final formulas)

| metric | min | median | mean | max | total |
|---|---:|---:|---:|---:|---:|
| total vars nv | 4,985 | 5,051 | 5,039.49 | 5,317 | 84,698,737 |
| base vars (x+y+card-x-aux; no y-card aux) | 4,131 | 4,135 | 4,134.94 | 4,161 | 69,495,861 |
| total clauses | 35,991 | 36,496 | 36,393.03 | 38,339 | 611,657,711 |
| base clauses (A,C,D) | 12,104 | 12,208 | 12,208.78 | 12,782 | 205,193,024 |
| C12 size m | 96 | 100 | 99.9355 | 126 | 1,679,616 |

nv distribution `{4985:504, 5003:2016, 5014:3864, 5051:5292, 5060:3402, 5069:672, 5078:504, 5087:504, 5152:48, 5317:1}` tracks m. For idx0 final layout: 5,078 vars, 36,672 clauses (x vars1..343; x-card aux344..4,035; y vars4,036..4,138; y-card aux4,139..5,078; base_nv=4,138; base clauses12,285). `full/results_sorted.tsv` row0 records these exact values. The earlier pilot layout numbered all base x+y variables first then x-card aux then y-card aux, hence pilot CNF 5,078 vars/36,672 clauses has the same counts but a different numbering; both were independently proved/verified.

## 4. Proof logging, deletion-free storage and independent checking

### 4.1 Solver trace

Each worker used `pysat.solvers.Cadical195(bootstrap_with=clauses, with_proof=True)`, `solve()`, `get_proof()`, then `delete()`. PySAT 1.9.dev27's `get_proof()` converts CaDiCaL's binary proof trace to text lines. A trace consists of addition lines and `d …` deletion lines. We form

```
additions = [line for line in trace if not line.startswith("d ")]
raw_bytes = ("\n".join(additions) + "\n").encode("ascii")
```

and check that one of the last three addition lines is the empty clause `0`. `full/results_sorted.tsv` records original total/add/del line counts; totals: 69,140,860 additions, 77,720,530 deletions, 146,861,390 original trace lines. The stored proof is only the addition prefix-filtered trace, so it is **deletion-free DRAT**; no lemma or clause is modified. (For idx0: full trace 7,137 lines/165,078 B; additions 3,405 lines/79,070 B; both verified independently.)

We also captured the raw binary proof for idx0 (`a23_idx0_cadical195_binary.drat`, 76,741 B); the locally built drat-trim under MSYS2 text-mode `fopen` could not check that raw binary file directly (`read 4485 bytes; no conflict`), so binary raw was not used for any claim. All verification uses text DRAT, which is what PySAT emits to `get_proof()` and what drat-trim reads reliably here.

### 4.2 Checker invocation and requirement

For each tuple the worker writes the exact `clauses` list (same Python object passed to CaDiCaL) as DIMACS, records its SHA256, writes decompressed/fresh addition-only trace to a worker-private temp file, and executes

```
drat-trim.exe <tmp-cnf> <tmp-addition-only-proof>
```

with 240 s timeout. A row becomes `UNSAT_VERIFIED` only if process exit code is 0 **and** stdout matches `^s VERIFIED$`. The checker-reported verification time, core clause/lemma counts, resolution steps, RAT count and redundant literal count are parsed into the row. Stored proof path: `full/proofs/a23_idxNNNNN.additions.drat.xz` = `lzma.compress(raw_bytes, preset=6)` (XZ container), written atomically via `.tmpPID`+replace. No fallback (`full_with_deletions`) was needed: all 16,807 rows are `deletion_free`. No `REJECTED` proof exists; no SAT/unknown/exception alert exists in the final state.

### 4.3 drat-trim provenance and pilot checks

- Source from tracked `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c` (SHA256 `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`, upstream drat-trim commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`, April 21 2024 source) and `lrat-check.c` (SHA256 `6283834a55a39b2b879ee18e7542ad3e969eba564eee5e4ec28cdf39d68a95d0`). Vendor provenance JSON records upstream git blob hashes and Windows build flags.
- Local compile: GCC 15.2.0 (`gcc (Rev8, Built by MSYS2 project) 15.2.0`), `gcc -std=c99 -O2 -Dgetc_unlocked=getc -o drat-trim.exe drat-trim.c`; exe SHA256 `a44dbc6168491a14bffa677b3c6f81b037ae77391d81db850c510f6c9325b571`. `lrat-check.exe` SHA256 `2391e297f4e4c98752bbf3e84e73b4470a7e7e66e26b11cfc83ae8320044a6fd`.
- Pilot idx0 original layout: `a23_idx0_mtotalizer.cnf` SHA256 `15d5f7dabf8c709838fec3d0949e19771c78608d57d42192804efa6eb8c43764`; full text trace `a23_idx0_cadical195.drat` SHA256 `4616fdb6a0b92875779b90214551a1856b828b8ca5bdbdac6021778799339d0a`. drat-trim: `s VERIFIED`, core 791 of 3,406 lemmas, 27,505 resolution steps, 0 RAT core, 430 redundant literals, 0.168 s first run (exit 0; log `drat_trim_a23_idx0.log`). With `-L a23_idx0_core.lrat` (396,058 B) drat-trim again VERIFIED and `lrat-check.exe a23_idx0_mtotalizer.cnf a23_idx0_core.lrat` printed `c VERIFIED`, exit 0, 37,463 added /37,407 deleted clauses. This gives a second independent checker (LRAT) on the pilot.
- idx0 addition-only proof (`a23_idx0_additions_only.drat`, 79,070 B) separately drat-trim VERIFIED: 748 of 3,406 lemmas in core, 27,616 resolution steps, 0 RAT core (deletion-free proof has slightly different backward core but same UNSAT conclusion).
- Final run idx0 (optimized layout): raw additions79,070 B, xz19,944 B, 976 conflicts, solve0.1444 s, drat-trim VERIFIED 0.592 s under load, 748/3,406 core lemmas, 27,616 steps. Row0 ledger holds exact hashes.

## 5. Full-run ledger and aggregate results

Authoritative sorted ledger `full/results_sorted.tsv`: 16,807 data rows, 34 columns, 7,235,166 B, SHA256 `f299553966bab9fe98344806d00054736290777b1be483e8ff68b4c9a3e668b9`. Raw completion-order `full/results.tsv` contains the same verified rows (SHA256 `e8bbd36faeaf66578d6416fbe8f5406252d25bc0b3126c3d02bef674376ad53b`). `full/results_summary_all.json` (SHA256 `1a412698285195bb529f0db35bb6626c818ca0d9c27a835891354e9e2224d9b1`) records aggregates and integrity audit. `summarize.py` asserts exactly indices0..16806 each once, all status `UNSAT_VERIFIED`, all drat status `VERIFIED`, all exits0; it reported **16807 all UNSAT_VERIFIED, artifacts checked16807 bad0**.

| quantity | sum | mean | median | min | max |
|---|---:|---:|---:|---:|---:|
| CaDiCaL conflicts | **21,999,482** | 1,308.95 | 1,182 | 304 | **206,135** (idx9219) |
| CaDiCaL decisions | 26,018,700 | 1,548.09 | 1,417 | 367 | 240,881 |
| CaDiCaL propagations | 5,997,186,865 | 356,826.73 | 309,269 | 70,904 | 29,120,374 |
| restarts | 292,229 | 17.39 | 13 | 0 | 3,665 |
| `solve()` seconds | **2,873.5125** | 0.1710 | 0.1495 | 0.0436 | **14.2158** (idx9219) |
| original trace lines | 146,861,390 | 8,738.11 | 6,230 | 1,616 | 622,643 |
| retained DRAT addition lines | 69,140,860 | 4,113.81 | 3,140 | 936 | 305,165 |
| dropped deletion lines (not stored) | 77,720,530 | 4,624.30 | 3,037 | 562 | 317,478 |
| decompressed additions bytes | **1,627,356,324** | 96,826.10 | 75,558 | 25,284 | **17,923,276** |
| stored xz bytes | **375,222,968** | 22,325.40 | 18,712 | 6,520 | **3,585,236** |
| drat-trim verification seconds | **6,560.811** | 0.3904 | 0.368 | 0.163 | **16.044** |
| drat-trim core lemmas | 16,150,729 | 960.95 | 826 | 200 | 167,479 |
| drat-trim total lemmas | 69,157,667 | 4,114.81 | 3,141 | 937 | 305,166 |
| drat-trim resolution steps | **635,122,438** | 37,789.16 | 32,002 | 7,469 | **7,472,751** |
| drat-trim core clauses | 51,522,841 | 3,065.56 | 3,007 | 1,604 | 13,767 |
| drat-trim redundant literals | 10,046,192 | 597.74 | 478 | 68 | 114,268 |
| drat-trim RAT lemmas in core | **0** | 0 | 0 | 0 | 0 |
| worker wall (build+solve+check+store) seconds | 19,367.02 | 1.1523 | 1.0215 | 0.5193 | 46.7143 |

Notes: solve_s/drat_time_s are measured wall durations inside concurrent workers (so they include contention; e.g. idx0 drat time 0.592 s under load vs0.168 s standalone); sums are CPU-like totals not end-to-end elapsed. Worker wall includes first-tuple per-process geometry/cardinality-cache setup (~2.8 s for the first x-cardinality template), spawn overhead, and storage. Raw additions bytes exact 1,627,356,324 = 1.5156 GiB; xz total exact375,222,968 = 357.84 MiB. Compression ratio 0.23055. Index9219 is an extreme outlier (m126): next-largest xz proof242,484 B, next-largest solve1.9394 s, second-highest conflicts8,927; excluding it totals are near the medians. Heavy-tail lists are in `full/results_summary_all.json` (`top_xz`, `top_solve_s`, `top_conflicts`, `top_drat_time_s`).

### 5.1 Stored-artifact integrity

`summarize.py` read every proof file for all16,807 rows, checked compressed length and SHA256 against the ledger, decompressed the XZ stream, checked raw length and SHA256, decoded ASCII, required last line exactly `0`, no line starting `d `, exact addition-line count, and checked the proof directory contains exactly the expected **16,807 files with no unexpected/temporary entries**. Result: `"checked":16807,"bad_count":0,"all_xz_and_raw_sha_match":true,"total_xz_bytes":375222968,"total_raw_bytes":1627356324,"proof_files_count":16807,"unexpected_files":[]`. This validates retained evidence integrity and that stored xz files exactly match the raw proofs that drat-trim verified during production (raw proof SHA256 was computed from the exact bytes written to the temp proof before compression).

### 5.2 Post-run independent re-verification sample

`reverify_sample.py` selected **209** tuples: all169 indices `0,100,...,16800`, plus boundary/pilot/crash-related indices {0,1,7855,7873,7874,7886,7890,16806}, plus top10 by xz size, solve time, conflicts and drat-trim time. For each, in a fresh Python process, it regenerated clauses from the final `encode.py`, rebuilt DIMACS bytes and required SHA256 equality with the worker-recorded `cnf_sha256`; read the stored `.drat.xz`, checked xz/raw SHA256; decompressed it to a fresh temp file and invoked drat-trim anew. Result **209/209 reverified OK, bad0, elapsed90.84 s** (`full/reverify_sample.json`, `reverify_sample.log`). This includes idx9219 (the heavy case) and idx7886/7890. It confirms the retained compressed artifacts, not merely the in-run temporary files, check successfully against the exact recorded CNFs, and that the final encoder (target24 generalization) reproduces the same CNFs as the first-attempt target23 encoder on sampled tuples. `encode_snapshot_vs_final.diff` shows only bound parameterization/cache generalization; target23 CNFs from both versions were byte-identical on tested indices0,1,100,7890,16806.

## 6. Run history, incidents and cleanup

**Attempt1** (`full/run_attempt1.log`, summary `full/run_summary_attempt1.json`): started16:32:57 JST with16 workers, plain `ProcessPoolExecutor`, each CaDiCaL proof in a temp file via PySAT. It verified **7,873 rows in612.31 s** (last progress at610.3 s, rate peaked12.9/s, stored xz173,861,332 B/raw754,719,648 B for rows completed). Its last rows verified before failure were idx7855 etc.; good indices include0..7855 region with a few in-flight gaps. At16:43:09 a worker's outer handler wrote `ALERT_EXCEPTION_idx07886.json`: `error('Cannot create proof file pointer!')` from the PySAT/CaDiCaL proof tracer after roughly490 proof-logged solver constructions in that process (~7873/16). The partially constructed solver's destructor then terminated that worker, and the parent saw `BrokenProcessPool` for the remaining8,934 futures (logged once per pending idx; no row was marked failed). Root cause is consistent with per-process Windows handle/temp accumulation; not fully instrumented. Crucially **no SAT row and no proof failure occurred**; all7,873 verified rows and proof files were intact and retained.

**Attempt2** (`full/run_resume.log`): `--resume` kept7,873 done rows, launched16:46:30 with12 workers and Python's `max_tasks_per_child=40`. It verified **480 more rows** (total8,353) by16:47:13, rate11.28/s, no alerts. Then all workers hit the recycle threshold and the executor stalled without replenishing (Windows spawn + `max_tasks_per_child` interaction); parent was alive idle with no worker children. Parent only was stopped; rows/proofs were retained unchanged. No proof was deleted or lost.

**Attempt3 final** (`full/run_resume2.log`, summary `full/run_summary_20261227_170328.json`): `run_all.py` rewritten to recycle at the **parent level**: fresh `ProcessPoolExecutor(max_workers=12)` per chunk of300 tuples (max25 proof-logged solves per worker lifetime), clean only `full/tmp` scratch, compact ledger to verified rows, atomic proof writes, `--resume` recomputes missing indices. Started16:49:15, finished**17:03:57**, **8,454 new rows verified in853.78 s** at9.90 rows/s across29 pool generations; bad attempts0, chunk retries0, alerts0, stored this run xz191,356,844 B/raw830,213,607 B. Combined final: **16,807 verified rows,16,807 proof files**, one per idx. Existing proofs were overwritten only for their own idx if they had been an unrecorded in-flight completion; no verified proof evidence was removed. Proof files that were completed but whose row had not yet been committed during a crash were simply re-proved in the resumed run (their final retained proofs were freshly verified). Final proof directory contains exactly16,807 files, no temp leftovers (`summarize.py`: unexpected_files[]).

Attempt logs are frozen evidence; `full/run_attempt1.log` contains the large original summary with per-index BrokenProcessPool messages, while `full/run_summary_attempt1.json` is its structured summary. These infrastructure failures are documented so success is not overstated: the 16,807 certificates come from all three attempts combined, with the final chunked run accounting for8,454 of them and the first attempt7,873.

## 7. Controls and faithfulness audits in detail

1. **All-tuple finite geometry audit** (`audit_tuples.py/.log/.json`): result `AUDIT OK all16807 tuples; elapsed14.4 s`, checks listed in §1. This detects any mismatch between the encoder's assumed geometry/decomposition and the tracked round25 inputs or any non-uniform tuple violating candidate-count assertions. In particular all tuples have |Skew0|343,|Z0|56,|Ω|336,7 positive candidates per Z0 point,7 x-candidates per Ω point; `C12` is exactly r0/skew-to-all-crossers for every tuple.
2. **a24 positive control with the final encoder** (`control_audit.py`, `control_audit.log`, `control_verify.log`): same `build_instance(24,7890,...)`, bounds target−1=23 and target−8=16, m=101, nv=5060, clauses36534. CaDiCaL **SAT**, wall0.32 s, stats restarts66 conflicts4566 decisions5518 propagations1,040,720. Decode model via `decode_model` (project only x/y true variables, P={0}+x lines, N=crossers+y lines) gives P/N listed in README §3. `verify_found.py` (copy of tracked round25 verifier) output `VERIFIED {"ok":true,"a":24,"sizes":[24,24],"incidence_hist":{"0":208,"1":192},"partial_spread":true,"disjoint":true,"equal_incidence":true,"pairwise_skew_both":true,"crossers":[1,13,19,25,31,36,43,51],"crossing":[[1,0],[13,1],[19,2],[25,3],[31,4],[36,5],[43,6],[51,7]],...}` (`control_verify.log`). The decoded trade is **different** from the tracked round25 FOUND witness for the same tuple, yet passes all independent normalization/partial-spread/incidence checks. That confirms the encoding admits at least this real completion and the decoder correctly reconstructs a valid trade from a model.
3. **Tracked round25 a24 witness accepted under forced projection** (same `control_audit.py`): taking `P=[92,202,...]`, `N=[1,13,19,25,31,36,43,51,73,...]` from tracked `control24_progress.tsv.FOUND.json`, forcing every xvar/yvar literal to the membership values and calling CaDiCaL with those assumptions returned **SAT**; decoded projected sets equal tracked P/N exactly. So the original independently found witness also satisfies the encoding, not only our fresh decoder output.
4. **Pilot formal proofs** (§4.3): full DRAT and LRAT verified by two independent checkers drat-trim and lrat-check. Additions-only and full-with-deletions both verify.
5. **Artifact integrity + post-run resample** (§5.1–5.2): all retained compressed/raw proofs hash-match;209 fresh independent drat-trim runs all VERIFIED and regenerated CNFs hash-equal worker CNFs, spanning both production attempts and heavy tail.

No counterexample or failure was observed in any control. Residual unformalized bridge remains the mathematical equivalence in §2 and trusted solver/checker/mtotalizer code.

## 8. Scope, trust base and non-claims

- **Established here:** For every idx0..16806, exact fixed-tuple CNF `F_idx` is UNSAT, witnessed by a retained deletion-free DRAT trace independently checked by drat-trim. The ledger is complete (16,807 distinct indices), statuses all verified, stored artifacts intact.
- **Mathematical bridge:** §2 proves `F_K` models ↔ normalized partial-spread a23 trades with crosser tuple K. Finite geometry/tuple identities audited exhaustively. Round22 normalization that every normalized trade appears among these16,807 tuples is prior tracked input, cited not reproved. Therefore, conditional on that normalization and §2 plus trusted drat-trim, **no normalized partial-spread trade a=23 exists**.
- **Not claimed:** no end-to-end Lean/Coq formalization; no formally verified encoder extraction or normalization proof; no classification of a≥24 or a≠23 (except a24 positive control); nothing about nonpartial/asymmetric trades or other problem families; no new result beyond turning the a23 normalized partial-spread negative into per-tuple machine-checked DRAT certificates; no claim that round25's conditional prior chain is reproved. The proofs are per-tuple CNF UNSAT certificates, not a single proof object for the whole theorem.
- **Trusted components:** Python3.12.13/PySAT1.9.dev27 binary extension, CaDiCaL1.9.5 proof generation, PySAT binary-to-text proof conversion, xz/LZMA implementation, drat-trim checker compiled from pinned tracked source, OS/filesystem hashing. All hashes/versions recorded in `provenance.json` and ledger. The `drat-trim.exe` binary is scratch-built, not tracked.
- **No tracked edits/commits:** work confined to `scratch/lrat-pilot-round27` (git-ignored). Confirm with `git status --short` from repo root; scratch artifacts do not appear. Pre-existing unrelated tracked modifications in the workspace from other work were not touched.

## 9. Root tracking suggestion and scratch retention

Root plans to track the compact evidence: `full/results_sorted.tsv` (or `full/results.tsv`), `full/results_summary_all.json`, `full/reverify_sample.json`, `encode.py`, `run_all.py`, `summarize.py`, `reverify_sample.py`, `audit_tuples.py/json`, `control_audit.py/log`, `control_verify.log`, `control_a24_idx7890_verify_input.json`, `provenance.json`, logs `full/run_resume2.log`, incident files if desired, and README/REPORT. The 357.84 MiB `full/proofs/` directory is retained in scratch as the actual machine-checked certificates; root indicated it need not be tracked and scratch proofs may be cleaned after integrity audit, but this teammate has not deleted them.

## 10. File hashes (selected; full list in `provenance.json` and ledger)

- `full/results_sorted.tsv` `f299553966bab9fe98344806d00054736290777b1be483e8ff68b4c9a3e668b9`
- `full/results.tsv` `e8bbd36faeaf66578d6416fbe8f5406252d25bc0b3126c3d02bef674376ad53b`
- `full/results_summary_all.json` `1a412698285195bb529f0db35bb6626c818ca0d9c27a835891354e9e2224d9b1`
- `full/reverify_sample.json` `fdec3ccca3da16606fc94ca9dc1d5992e112ad0c6d6ca92e830f9c455b273e6c`
- `full/run_resume2.log` `ba6d411c8d25ff19d065a87088aeaa2afa5d3dfc8b33ad6e20d0adf205c18125`
- `drat-trim.exe` `a44dbc6168491a14bffa677b3c6f81b037ae77391d81db850c510f6c9325b571`; `drat-trim.c` `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`
- `lrat-check.exe` `2391e297f4e4c98752bbf3e84e73b4470a7e7e66e26b11cfc83ae8320044a6fd`; `lrat-check.c` `6283834a55a39b2b879ee18e7542ad3e969eba564eee5e4ec28cdf39d68a95d0`
- tracked input `geom.txt` `2678e285910db2c48095f564863e23ef72d566c9ebb955ef51234c5c3fb63d88`; tracked `progress_final.tsv` `ac34c4fba7916097e4b35bb00217603c871b3d9d739847115713590c0a1528e9`
