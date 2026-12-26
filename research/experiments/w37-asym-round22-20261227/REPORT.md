# Asym-round22 report — fresh 2-cover constructions (task-100)

Scratch-only, untracked; **no tracked edits, no commits**. Generated 2026-12-27 ~03:05 JST.

## Bottom line

* **Eight distinct valid 100-line 2-covers of W(3,7) found by a multi-arm CEGAR SAT run, every one non-trivial Aut and already in a known orbit.** Loads are exactly `{2: 400}` on all eight; raw rows = 8, distinct masks = 8.
* Exact complete `ir_aut_m2` census: **5 × `Y0_type` with line Aut = bip Aut = 16**, **3 × `H_A` with line Aut = bip Aut = 4**. **Zero Aut-order-1/asymmetric models, zero new orbit/profile, zero Y0-disjoint or Y0-containing 2-cover.**
* Every one of the eight worker transports landed in tracked `known1428`; independently re-verified each recovered explicit stabilizer `h`: `h^2 = -I mod 7`, line permutation from `h` agrees with stored permutation, `h(D)=D`, `h` fixes 8 lines and pairs the other 196. None is literally in `known1428` or `known10080`.
* **CEGAR genuinely iterated beyond one model: two arms completed two full model/constraint/re-solve iterations each (4 models total from those arms).** Round19 had only one completed iteration. This is still a bounded negative: found models only exclude finitely many conjugate stabilizers and the run was time-limited.
* **Novel quadrics probe: 242,450 symmetric forms over F7 scanned; zero forms gave 100 lines of any single zero-multiplicity type `t_l ∈ {0,1,2,8}`**, so there were not even count candidates, hence zero covers from this family.
* Disk use of `scratch/asym-round22`: ~2.5 MB, far below 150 MB.

## 1. CEGAR multi-iteration search

### Encoding and CEGAR step

Identical proven encoding to tracked `w37-cegar-asym-round19-20261226` (scripts copied read-only into `src/`; only new scratch outputs):

* 400 binary line variables, exact-2of8 per point: `sum_{lines through p} x_L = 2` as 25,600 CNF clauses (`common.base_clauses`).
* Blockers: tracked pseudo1428/1621/10080 pools plus the 11 explicit round18 SAT model no-goods (one 100-negative-literal clause each).
* For each SAT model `D`: run random transvection walk until reaching a mask in `known1428`; record path product `g` and `h=gBg^{-1}` with `B` the tracked pseudo-involution. Then add an exact no-good for `D` plus Tseitin CNF for `OR_{pairs {l,h(l)}} (x_l XOR x_{h(l)}) = 1` (forbidding invariance under `h`). This adds 1 exact no-good + 196 XOR gadgets ×4 clauses + 1 big OR = **786 clauses** and 196 auxiliary variables per recovered stabilizer.
* Incremental Glucose42 workers (`src/cegar_worker.py`) add clauses live and resume. A non-incremental rebuild-per-iteration Maple worker (`src/cegar_worker_maple.py`) was also launched; it found no models before being stopped.

### Models found (all independently validated)

`src/classify_fast.py` re-reads every raw row, independently checks 100 distinct lines, every one of 400 points load exactly 2, profile, overlap Y0, literal pool membership, and verifies the stored `h` matrix/permutation/stabilizer; `src/ir_aut_m2.exe` (compiled from tracked `src/ir_aut_m2.c`, not a tracked binary) enumerates complete line-graph and coloured-bipartite incidence-graph automorphism groups. It ran on all eight tasks in 4.15 s wall and reported `complete=true, failures=0` for every task.

| # | hex prefix (24) | src arm : idx | solve s | total s | profile | Aut line | Aut bip | ∩Y0 | walk hit step |
|---|---|---|---|---|---:|---:|---:|---:|---:|
| 0 | `6041141180620c0293041204` | g42_p10080_i0_s6104 : 0 | 866.757 | 878.417 | Y0_type | 16 | 16 | 25 | 18267 |
| 1 | `c02901406320421241224900` | g42_p10080_p0_i0_s6111 : 0 | 231.844 | 236.011 | H_A | 4 | 4 | 25 | 132418 |
| 2 | `600e00660202a80c40a41028` | g42_p1621_i0_s6103 : 0 | 687.783 | 695.629 | H_A | 4 | 4 | 21 | 481620 |
| 3 | `a0208210c0c6440220292504` | g42_p1621_p0_i0_s6109 : 0 | 56.368 | 67.341 | Y0_type | 16 | 16 | 29 | 12800 |
| 4 | `109094107212400aa21180c8` | g42_p1621_p0_i0_s6109 : 1 | 558.745 | 628.381 | Y0_type | 16 | 16 | 24 | 29570 |
| 5 | `9014218078082190088c4282` | g42_p1621_p0_i0_s6110 : 0 | 65.144 | 68.616 | H_A | 4 | 4 | 22 | 84687 |
| 6 | `4031212a0260841504a4150c` | g42_p1621_p0_i0_s6110 : 1 | 270.611 | 346.470 | Y0_type | 16 | 16 | 23 | 38354 |
| 7 | `080e82082a05108491042122` | g42_p1621_p0_r0_i0_s6112 : 0 | 360.383 | 363.827 | Y0_type | 16 | 16 | 20 | 65992 |

Full 100-hex and line lists are in `results/results.json` / `results/results.jsonl` and `out/fast_check.json`. Profiles are exact skew common-neighbour histograms on the 100-line selected graph: `Y0_type = {0:2422,1:1592,2:416,3:104,4:16}`, `H_A = {0:2356,1:1664,2:456,3:72,4:2}`.

Membership evidence:

* Each of the eight raw rows includes the successful transport path product and `h`; all eight tested `transport_success=true` and `h_clause_added=true`.
* Independent verification in `src/classify_fast.py` (not trusting the worker's success flag): for all 8, `h_matrix mod 7` squares to `-I`, `line_perm_from_matrix(h)` exactly equals the stored `h_perm`, applying `h_perm` leaves the model mask invariant, `h` fixes 8 lines and has 196 pairs. Because the same walk maps the model to a mask in `known1428`, the model is an explicit Sp-transport of a tracked known member — existing orbit, not new.
* Literal membership: 0/8 in old1428, 0/8 in full B-fixed census10080.
* Exact Aut order is non-trivial for every model (4 or 16 on both graphs), so by tracked K3435/K3446 non-trivial stabilizers lie in the known pseudo-involution orbit family; the positive transports agree.

### Arm accounting (17 launched worker processes/configurations)

All arms are Glucose42 unless noted. No arm logged UNSAT; zero-model arms are censored/time-limited, not negative proofs.

| tag | config summary | models | CEGAR adds | outcome |
|---|---|---:|---:|---|
| g42_p1621_p0_i0_s6109 | seed6109 perm0 rnd1 shuffle1 pool1621 init_h0 | **2** | 2 | own 1200 s deadline DONE interrupted; idx0 at 56.37 s, CEGAR_ADD +786 clauses (400→596 vars), idx1 at 558.75 s, second CEGAR_ADD +786 clauses (596→792 vars), idx2 censored by 1200 s deadline |
| g42_p1621_p0_i0_s6110 | seed6110 perm0 rnd1 shuffle1 pool1621 init_h0 | **2** | 2 | externally stopped after both models; idx0 65.14 s, idx1 270.61 s, both recovered h |
| g42_p10080_p0_i0_s6111 | seed6111 perm0 rnd1 shuffle1 pool10080 init_h0 | **1** | 1 | externally stopped after model at 231.84 s |
| g42_p1621_p0_r0_i0_s6112 | seed6112 perm0 rnd0 shuffle1 pool1621 init_h0 | **1** | 1 | externally stopped after model at 360.38 s |
| g42_p1621_i0_s6103 | seed6103 perm1 rnd1 shuffle1 pool1621 init_h0 | **1** | 1 | own 1200 s deadline DONE interrupted; model at 687.78 s |
| g42_p10080_i0_s6104 | seed6104 perm1 rnd1 shuffle1 pool10080 init_h0 | **1** | 1 | own 1200 s deadline DONE interrupted; model at 866.76 s |
| g42_p10080_i1_s6101 | seed6101 perm1 rnd1 pool10080 init_h1 | 0 | 0 | externally stopped (CPU cap) |
| g42_p1621_p0_s6102 | seed6102 perm0 rnd1 pool1621 init_h1 | 0 | 0 | externally stopped (replacement wave) |
| g42_p1428_i1_s6105 | seed6105 perm1 rnd1 pool1428 init_h1 | 0 | 0 | externally stopped (replacement wave) |
| g42_pnone_i0_s6106 | seed6106 perm1 rnd1 poolnone init_h0 | 0 | 0 | externally stopped (CPU cap) |
| g42_p1621_r0_s6107 | seed6107 perm1 rnd0 pool1621 init_h1 | 0 | 0 | externally stopped (CPU cap) |
| g42_p10080_r0_i0_s6108 | seed6108 perm0 rnd0 pool10080 init_h0 | 0 | 0 | externally stopped (CPU cap) |
| c153_p1621_i1_s6201 | CaDiCaL153 seed6201 perm1 rnd1 pool1621 init_h1 | 0 | 0 | externally stopped (CPU cap) |
| c153_p10080_i1_s6202 | CaDiCaL153 seed6202 perm1 rnd1 pool10080 init_h1 | 0 | 0 | externally stopped (CPU cap) |
| maple_p1621_i1_s6301 | MapleSAT seed6301 perm1 rnd0 pool1621 init_h1 | 0 | 0 | externally stopped before first model |
| maple_p1621_i0_s6302 | MapleSAT seed6302 perm1 rnd1 pool1621 init_h0 | 0 | 0 | externally stopped (replacement wave) |
| maple_p10080_i0_s6303 | MapleSAT seed6303 perm1 rnd0 pool10080 init_h0 | 0 | 0 | externally stopped before first model |

(Config summary omits shuffle where default=1; exact values in `out/launched_arms*.json` and `results/arms.json`.) The heavy over-subscription was relieved by stopping 8 arms early, then replacing 3 slow arms; at most 6 were active during the main monitoring window.

### Honest limits

* Bounded search only: 8 models and 12 CEGAR constraints total (2+2+1+1+1+1) are a tiny fraction of all non-trivial covers. Adding a NAE clause for each recovered conjugate `h=gBg^{-1}` excludes only covers invariant under that particular conjugate, not all covers in the known orbit. No UNSAT result was obtained; external stops censored arms.
* All models are in known orbits with Aut order 4 or 16. This supplies **no positive evidence of an asymmetric 2-cover and no new orbit**. It does confirm the CEGAR pipeline can iterate and keeps returning known models when given more time/budget.
* Observed, not causal: all six model-producing arms had `init_h=0` (only round18 no-goods, no preloaded stabilizer constraints); all seven `init_h=1` arms gave zero models. Several `init_h=1` arms were stopped early, so this does not establish that preloading hurts.
* Fresh independent `quick_check.py` walks completed for 6 models with hits 2193, 712421, 74084, 10201, 57826, 444826 at another seed (then the job was moved to background while 2 more models appended); the full 8-row transport evidence is from worker logs plus independent verification of `h`, not an independent re-walk of every model. A fast fresh-walk miss in an earlier attempt was due to the 3M-step Python walk budget, not a failed model check; it was not counted as a negative.

## 2. Novel symmetric-quadric probe

For symmetric `S ∈ Sym_4(F7)`, `Q(v)=v^T S v`; on each isotropic line `L` (8 projective points) let `t_l = #{p∈L : Q(p)=0} ∈ {0,1,2,8}`. The zero/root count is well-defined projectively for odd q. A 2-cover whose lines are all of one type would have exactly 100 lines (double counting incidences: `8·|selected| = 2·400 = 800`). `src/quadrics_scan.py` scans whole families in numpy batches, computes `t_l` for all 400 lines per form, and for any count=100 form would check point degrees exactly 2.

| family | forms | count=100 forms (t=0/1/2/8) | observed ranges of count |
|---|---:|---|---|
| uniform random symmetric (rng seed 2026122701, iid entries 0..6) | 120,000 | 0 / 0 / 0 / 0 | t0 [0,343], t1 [0,96], t2 [0,343], t8 [0,16] |
| all diagonal matrices over F7 (excluding zero) | 2,400 | 0 / 0 / 0 / 0 | t0 [0,343], t1 [0,392], t2 [0,343], t8 [0,16] |
| all symmetric 4×4 circulants (includes zero) | 2,401 | 0 / 0 / 0 / 0 | t0 [0,343], t1 [0,392], t2 [0,343], t8 [0,400] |
| all symmetric 2×2 block-diagonal matrices (includes zero) | 117,649 | 0 / 0 / 0 / 0 | t0 [0,343], t1 [0,392], t2 [0,343], t8 [0,400] |
| **total** | **242,450** | **0** | |

Typical random counts: `t1` modes at 64,50,48; `t2` modes at 224,175,168; `t0` modes at126,175,168; `t8` almost always 0 or small (49412–62203 zero occurrences etc.; full histograms in `results/quadrics_scan.json` and digest in `results/quadrics_digest.json`). Not a single form in any scanned family had even 100 lines of any type, so the degree check never triggered. Honest limits: random sampling is not exhaustive over all `7^10` symmetric forms or congruence classes; no claim beyond the scanned families. This natural quadric tangency-type recipe produced no cover signal in 242,450 forms.

## 3. Files / reproduce

* `src/quadrics_scan.py` → `results/quadrics_scan.json`, `results/quadrics_digest.json`, `logs/quadrics_scan.out` (148.67 s alone; DONE with zero valid).
* `src/cegar_worker.py` (incremental, copy of round19 logic), `src/cegar_worker_maple.py` (non-incremental Maple adaptation), `src/common.py`, `src/transport.py` (read-only copies/adaptations into scratch). `out/transvections.bin` / `transvection_mats.npy` / `round18_transports.json` copied read-only from tracked round19 outputs.
* `src/classify_fast.py` → `out/fast_check.json`, `out/geometry.txt`, `out/tasks.bin`; `ir_aut_m2.exe out/geometry.txt out/tasks.bin out/aut_results.jsonl 4 4096` → `out/aut_results.jsonl`.
* `src/aggregate.py` → `results/results.json`, `results/results.jsonl`, `results/arms.json`.
* `models/*.models.jsonl`, `logs/*.log`, `out/launched_arms*.json`, `out/stopped_arms.json`, `out/launched_arms.json`.

```powershell
# from scratch/asym-round22/src
python -u quadrics_scan.py 120000
python -u classify_fast.py
..\ir_aut_m2.exe ..\out\geometry.txt ..\out\tasks.bin ..\out\aut_results.jsonl 4 4096
python -u aggregate.py
```
