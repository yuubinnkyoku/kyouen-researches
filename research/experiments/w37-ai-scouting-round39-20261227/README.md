# Round39 AI scouting (scratch, task-189)

Untracked scratch only. No tracked edits, no commits, no mathematical search code was written or run here. The only computation was two model calls plus metadata extraction. Pre-existing tracked modifications (the n11 costchild CSVs visible at start) were not touched. Every new file is under `scratch/opencode-round39-ai/`.

## Transport and artifacts

`run_one.ps1` was copied verbatim from tracked `research/experiments/w37-ai-scouting-round17-20261226/run_one.ps1`: 4,118 bytes, SHA-256 `d7437fc0b7f0022bea8696b529fc7262d5b31ab8fba95337eede45a0b1f14d0c` (identical to the round38 copy). Running it from this scratch directory keeps its `work/`, raw, meta and answer outputs here. It runs `opencode run --standalone --auto -m <model> --format json`, sends the UTF-8 prompt on stdin, kills at the per-process timeout, and extracts only textual `text` events.

Both models were launched together once in separate managed background pwsh jobs with timeout **240 s**. Both exited 0 without timeout, so no retry was made. `work/` is empty.

Prompt `prompt.txt`: 2,458 chars, 245 whitespace-delimited tokens by PowerShell, SHA-256 `5458486b037ee7341ce46fd1ea90c030749c24c8b50d2729d371d39cffb7b4f4`. It carried K3569/K3571/K3572, the new round38 computational facts (C4 DFS 520M nodes/118 all known; C5 68.7M/14 all known; direct C4-free SAT 14 timeouts/0 decisions; E_i sizes 31, internal 65, adjacent-cross 139, level-1 CP-SAT feasible), the four active round39 lanes, and an explicit do-not-repeat list. It requested <=350 words and <=4 ranked genuinely NEW concrete ideas. Both answers obeyed: Muse 280 words / 4 ideas; DeepSeek 280 words / 4 ideas.

| tag | model | timeout | outcome | wall | answer | raw stdout | raw stderr |
|---|---|---:|---|---:|---|---|---|
| `muse` | `opencode/muse-ember-1.1-free#max` | 240 s | exit 0, no timeout | **59.34 s** | `muse.answer.md`, 1,982 bytes / **280 words**, one text event | `muse.raw.stdout.jsonl`, 3,008 bytes, 3 NDJSON lines, SHA-256 `a23eb1c10b1d04a6d22a4f1e1f2f2bd0267c043018bd465be8626f7ac0a5a0e4` | 0 bytes, SHA-256 `e3b0c442…b855` |
| `deepseek` | `opencode/deepseek-v4.1-flash-free` | 240 s | exit 0, no timeout | **239.16 s** | `deepseek.answer.md`, 2,184 bytes / **280 words**, one text event | `deepseek.raw.stdout.jsonl`, 4,026 bytes, 5 NDJSON lines, SHA-256 `e4d459edadd59e54804c597ae7e263bc79beeb4ecb067f44821e117892190ea6` | 0 bytes, SHA-256 `e3b0c442…b855` |

Metas `muse.meta.json` / `deepseek.meta.json` record exact hashes, start/end, timeout, bytes/lines/word counts and `errors=[]`. Muse started `2026-12-28T05:15:01.408+09:00`, ended `05:16:00.751`; DeepSeek started `05:15:01.448`, ended `05:19:00.608` (0.84 s under the kill deadline). Raw streams each contain a single textual answer; no reasoning/tool content was extracted. Artifact SHA-256: `muse.answer.md` `580120db…29e7a`; `deepseek.answer.md` `44ff30d4…d410a`; `prompt.txt` `5458486b…b4f4`; `muse.meta.json` `7d721144…b8588`; `deepseek.meta.json` `76d35e45…615bd`.

## What the models proposed (unverified model text; not results)

### Muse, 280 words (`muse.answer.md`)

1. **Signed-graph propagation on level 1.** On H=∪E_i (155 vertices) with 65 internal and 139 adjacent-cross edges, attach a "sheet-label relation" sign to each edge; compute signed-distance classes, add layer-2 vertices, seek an odd signed cycle as a short contradiction.
2. **Lazy forbidden-configuration row generation.** Degree-8 edge equations/LP only; repeatedly solve, harvest C4/C5s and add one forbidding clause per configuration, anchored at C5; infeasibility yields a Farkas combination.
3. **Frontier ZDD/DP.** Residual-degree profile (0–8) of the frontier in BFS order from the anchor with sheet choices; prune C4/C5 immediately; proceed only if pathwidth of E∪layer-2 is <=22; empty terminal ZDD is an exhaustive anchored UNSAT certificate.
4. **Radius-2 Moore-ball Bonferroni test.** Five radius-2 balls of size 1+8+56=65 around anchored C5 vertices; cap pairwise intersections from host E_i data; contradiction if 5·65 − Σcaps >100.

### DeepSeek, 280 words (`deepseek.answer.md`)

1. **Neighborhood-star pair packing.** Each lift vertex chooses an 8-subset N(x) projecting to its base neighborhood (<=2^8 choices); the 28 pairs inside every N(x) are nonedges, no pair occurs in two stars, x∈N(y) iff y∈N(x); solve exact-one-star-plus-pair-disjointness (<=25,600 literals); conflicts give DRAT cores.
2. **C5-shell bipartite reduction.** For independent S_i⊂E_i, |S_i|=6, let m_i<=6 be edges between S_i,S_{i+2}, M=Σm_i. In the 30-to-65 bipartite graph B between L1=∪S_i and L2, left degrees are 7−ℓ_a (ℓ_a∈{0,1,2}), right degrees w_z<=5, and Σ_z C(w_z,2) <= 360−M, e(L2)=155+M, L2 degrees 8−w_z. Enumerate feasible m-vectors, solve B plus residual girth>=5 realization; exact layer-2 propagation, no contradiction alone.
3. **Transfer-matrix layer-1 count.** Exact independent 6-subsets of each E_i compatible across the 65 internal and 139 adjacent-cross conflicts; contract five compatibility matrices around the C5, label states by matching-size vector m, get counts N_m; meet-in-the-middle split 2+3; complete layer-1 census/checksum and input to idea 2.
4. **Benders/ZDD completeness certificate.** Master variables layer-1 selections and m; residual L2 degree-sequence girth subproblems return no-good cuts; compile finite search into ZDD and compare exact anchored-C5 model count with known total; exact if equal, treewidth risk.

## Scout assessment (calibrated, lead-facing; not model claims)

No new cover, trade, orbit, SAT model, DRAT proof or theorem was produced or computed by this task. Percentages are guesses. I checked the DeepSeek #2 algebra symbolically against the stated E_i definitions; I did not run any code or finite search.

### 1. DeepSeek #2 C5-shell bipartite identities — strongest genuinely new content; exact and immediately usable

This is the only proposal giving new exact identities directly on the already-computed sieve data. Definitions: L1=∪S_i (30), L2=(100 vertices)\(C5∪L1) (65), all selected lines. Every x∈S_i can meet at most one selected vertex in any other group S_j: two, y,z∈S_j, would give induced C4 x-y-v_j-z-x (x not adjacent v_j for i≠j; yz internal conflict). Hence selected L1–L1 edges occur only between S_i and S_{i±2}, form a matching between each pair, so m_i<=6 and **M<=30**, and each x has ℓ_x∈{0,1,2} such neighbours. Summing x: Σℓ_x=2M, so e(L1,L2)=30·7−2M=210−2M. Also w_z<=5 since two L1 neighbours of z in one S_i would give C4 x-v_i-y-z-x with z∈L2 not adjacent to anchors. Then e(L2)=(65·8−Σw_z)/2=(520−210+2M)/2=155+M, and residual L2 degree is 8−w_z. For the pair bound: there are C(30,2)−5C(6,2)=360 cross-group L1 pairs; every one of the M selected S_i–S_{i+2} edges has endpoints that cannot share a common L2 neighbour (triangle), while other cross-group pairs can contribute at most one to Σ_z C(w_z,2); hence Σ_z C(w_z,2)<=360−M. These are all correct under the stated model. They do not by themselves contradict; first computation is small: enumerate feasible (M, m-vector, ℓ-vector, w-vector) satisfying the identities, w_z<=5, Σw_z=210−2M, residual degrees in [3,8], and graphicality/C4 constraints, then plug into anchored C5 SAT as cardinality/degree cuts. Strong propagation; chance of immediate contradiction unknown (probably low, since loose).

### 2. Muse #4 radius-2 Bonferroni probe — cheap, exact if caps are proved; low-to-moderate odds

The sound core: in any 8-regular triangle-free C4-free selected graph on 100 vertices, each closed radius-2 ball B2(v_i) has exactly 1+8+8·7=65 vertices, centered at the five anchor cycle vertices (not "lifts"). Bonferroni gives |∪B2(v_i)| >= 325−Σ_{i<j}|B2(v_i)∩B2(v_j)|; since the union lies in 100 vertices, **Σ pairwise intersection upper bounds <225** would be a one-paragraph impossibility proof for all C4-free covers (C5 orbit transitivity is not even needed for the anchored contradiction). First computation: rigorously upper-bound each intersection by the set of host lines at W-distance<=2 from both v_i,v_j that are compatible with the E_i layer constraints (adjacent-pair centers likely overlap in at least ~16 vertices; distance-2 pairs also overlap). Pitfall: naive host caps are probably far too loose and sum >225; only a valid upper cap counts, not a computed actual graph intersection. Minutes to test; genuinely new cheap probe.

### 3. DeepSeek #3 layer-1 transfer-matrix census — exact but likely state-heavy; secondary

Correct as a layer-1 counting scheme: each group has at most C(31,6)=736,281 independent 6-subsets before internal-conflict filtering; state compatibility uses only the 65 internal and 139 adjacent-cross conflicts. It yields exact N_m counts and a checksum useful as input to #2. But naive contraction of five compatibility relations with hundreds of thousands of states per boundary is far beyond meet-in-the-middle feasibility; would need symmetry under the anchor stabilizer and structured conflict sparsity. Worth implementing only if a compressed state representation or aggressive symmetry quotient is supplied. Not a completeness proof for covers by itself (ignores layer 2 beyond m).

### 4. Reject Muse #1 as written — voltage/"sheet" residue

E_i are individual candidate lines, not two-sheet lifts; there is no defined sign or sheet-label relation on the 204 conflict edges. An odd cycle in a conflict graph (if one existed) only proves not all its vertices are simultaneously selected, not unsatisfiability of choosing six per group. The "signed-distance classes" machinery is undefined and would need a concrete derivation; do not implement. The valid coarse content is merely independent-set selection in the 5-partite conflict graph, already feasible in CP-SAT.

### 5. Muse #2 lazy rows — coherent generic branch-and-cut; weak novelty, overclaimed certificate

For selected-line variables x∈{0,1}^400, point equations sum_{lines through p} x=2 give 2-covers; a C4/C5 on lines a,b,c,d,(e) yields the valid forbidden-set inequality/clause sum x<=k−1. Lazy violation harvesting is standard cutting planes / lazy SAT constraints, not a new structural breakthrough; clause/hyperedge count could explode. "Farkas combination" is valid only for LP relaxation infeasibility with generated inequalities; integer infeasibility has no Farkas certificate, so the claimed certificate statement is wrong as written. DRAT UNSAT would still be the real certificate. Lower priority than #1/#2.

### 6. DeepSeek #1 reject/rewrite — star packing is a restatement with wrong counts

It correctly restates C4-free triangle-free 8-regular graphs as stars where each N(x) is independent and pairs lie in at most one star. But in the line-side 2-cover, each selected line has 8 points and at each point its partner is one of 7 other lines through that point, so a star is not a binary <=2^8 choice; the <=25,600-literal and "50 lifts" counts are unsupported, and "base neighborhood/lift" again suggests a graph-cover model already rejected in round38. The exact-onestar representation over 100 vertices has astronomical domains and is not a practical new SAT encoding. Reject as written.

### 7. Muse #3 frontier DP — exact only after repair, likely width failure

Standard frontier DP can be exact, but a residual-degree profile alone is insufficient to detect C4/C5 among earlier vertices; one must retain the full adjacency on the active boundary (and pending neighbourhoods), making state/treewidth far larger. "Sheet choices" is again undefined. Pathwidth of E∪layer-2 is likely above 22; low expected payoff.

## Bottom line

Both single calls succeeded (Muse 59.34 s/280 words; DeepSeek 239.16 s/280 words, timeout 240 s, no retry); artifacts saved here. Best new actionable contribution is **DeepSeek #2's exact C5-shell bipartite identities** (Σ_z C(w_z,2)<=360−M, e(L2)=155+M, ℓ_x∈{0,1,2}, M<=30), directly feeding layer-2 branching/pruning. Best cheap independent probe is **Muse #4's radius-2 Bonferroni cap test**. DeepSeek #3 is an exact but heavy layer-1 census/checksum. Reject Muse #1 and DeepSeek #1 as voltage-residue restatements; Muse #2 is generic cutting planes with an invalid Farkas claim for integer infeasibility; Muse #3 is under-specified and likely width-bound. No mathematical evidence or certificate was produced by this scouting task.
