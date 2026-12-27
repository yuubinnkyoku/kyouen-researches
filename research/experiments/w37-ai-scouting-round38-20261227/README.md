# Round38 AI scouting (scratch, task-184)

Untracked scratch only. No tracked edits, no commits, no mathematical search code was written or run here. The only computation was two model calls plus metadata extraction. Pre-existing tracked modifications (the n11 costchild CSVs visible at start) were not touched. Every new file is under `scratch/opencode-round38-ai/`.

## Transport and artifacts

`run_one.ps1` was copied verbatim from tracked `research/experiments/w37-ai-scouting-round17-20261226/run_one.ps1`: 4,118 bytes, SHA-256 `d7437fc0b7f0022bea8696b529fc7262d5b31ab8fba95337eede45a0b1f14d0c`. It runs `opencode run --standalone --auto -m <model> --format json`, sends the UTF-8 prompt on stdin, kills at the per-process timeout, and extracts only textual `text` events. Both models were launched together once in separate managed background pwsh jobs with timeout **240 s**; both exited 0 without timeout, so no retry was needed.

Prompt `prompt.txt`: 2,049 chars, 288 whitespace words, SHA-256 `d21ea351dce4ae60498e626b4191d8586c1f5912221f9c7f6370d9a467a39b22`. It carried the round38 frontier (K3569-K3572), the active anchor/C4-free SAT/DRAT-a12 work, and requested <=350 words, <=4 ranked genuinely NEW concrete finite ideas. Both answers obeyed the limits: Muse 285 words / 4 ideas; DeepSeek 277 words / 4 ideas.

| tag | model | timeout | outcome | wall | answer | raw stdout | raw stderr |
|---|---|---:|---|---:|---|---|---|
| `muse` | `opencode/muse-ember-1.1-free#max` | 240 s | exit 0, no timeout | **71.16 s** | `muse.answer.md`, 2,518 chars / **285 words**, one text event | `muse.raw.stdout.jsonl`, 3,685 bytes, 3 NDJSON lines, SHA-256 `2f29de59…0cc1a` | 0 bytes, SHA-256 `e3b0c442…b855` |
| `deepseek` | `opencode/deepseek-v4.1-flash-free` | 240 s | exit 0, no timeout | **140.27 s** | `deepseek.answer.md`, 2,041 chars / **277 words**, one text event | `deepseek.raw.stdout.jsonl`, 3,146 bytes, 3 NDJSON lines, SHA-256 `5c0d522b…a83516` | 0 bytes, SHA-256 `e3b0c442…b855` |

Metas `muse.meta.json` / `deepseek.meta.json` record exact hashes, start/end, timeout, bytes/lines/word counts and `errors=[]`. Both started at `2026-12-28T04:09:42.47+09:00`; Muse ended `04:10:53.63`, DeepSeek `04:12:02.75`. Raw streams each contain a single textual answer; no reasoning/tool content was extracted. Work directory is empty. Artifact hashes: `muse.answer.md` `01d8334d…11128`; `deepseek.answer.md` `9a791c98…9bc68`; `prompt.txt` `d21ea351…39b22`.

## What the models proposed (unverified model text; not results)

### Muse, 285 words (`muse.answer.md`)

1. **Mass-formula certificate.** For fixed C5_0/C4_0, predicted labelled completions per known orbit `t_i^5=5*s_i/|G_i|`, `t_i^4=144*c_i/|G_i|`; verify with GAP; exact C5 count matching T5 excludes a new C4-free orbit.
2. **Moore-layer Hall sieve.** For C5_0 vertices `v`, external neighbours `A_v=N_W(v)\C5_0`: C4/triangle-free forces six external neighbours per `v` to be pairwise disjoint (30 outside vertices). First compute sizes/intersections/unions modulo C5 rotation; zero kills all C4-free covers by transitivity; nonzero gives branching data.
3. **Common-neighbour AMO encoding.** For fixed C5_0 and all pairs `x,z`, at most one selected common neighbour `y` of both (products for ANDs); add to active SAT portfolio if auxiliaries are not huge.
4. **Outer-involution quotient.** Identify the K3569 pairing element `tau`; compute fixed C5s/cycle structure; if involutive and it fixes C5_0, quotient an anchored SAT lane and check fixed-count parity against T5.

### DeepSeek, 277 words (`deepseek.answer.md`)

1. **F2 voltage code.** Parameterize 2-covers by switching classes `v in Z2^E/delta Z2^V`; lift cycle parity gives affine constraints for triangle/C4-freeness and C5 counts.
2. **Stabilizer-anchor incidence table.** For each known cover `H_i`, compute `S_i=Aut(H_i) cap PSp`, its orbits/stabilizers on C4s and C5s, and a C4-C5 incidence/double-coset table; verify totals 412/1488 etc.
3. **C5-C5 double-coset compatibility.** C5s are one PSp orbit with stabilizer H5 order 5; classify pairs by `H5\PSp/H5`, label shared-path overlap, forbid overlaps forcing C3/C4 or `v(C4)=0`; test clique/regularity feasibility for an outside cover's C5 set.
4. **C5-rooted girth-5 neighbourhood ILP.** Fixed C5 has 30 external neighbours in five groups of six; remaining vertices meet <=1 per group and share <=1 external neighbour; propose a 30-point/65-block b-matching ILP with residual 8-regularity.

## Scout assessment (calibrated, lead-facing; not model claims)

No new cover, trade, orbit, SAT model, DRAT proof or theorem was produced. Percentages below are my guesses, not measured.

### 1. C5 exclusive-neighbour count sieve (Muse #2, clean form) — best immediate new test, minutes

Fix the explicit induced C5 anchor, e.g. K3571's `[0,1,8,64,112]`. A selected external neighbour of a C5 vertex `v` must be W-adjacent to `v` and to **no other** C5 vertex: an external `y` adjacent to two adjacent cycle vertices makes a triangle; adjacent to two distance-2 cycle vertices plus the length-2 C5 path makes a C4. Hence candidate lists are disjoint,
`E_v = N_W(v) \ (C5 union_{w in C5, w!=v} N_W(w))`,
and C4-free forces `|E_v| >= 6` for every `v` (the induced graph has degree 8, two edges already go to its cycle neighbours). If any list has fewer than six, **no C4-free 2-cover exists at all**, since every such cover contains a C5 (Moore) and the C5 orbit is transitive. This is an exact cheap contradiction test, not a heuristic; I did not compute it here. I would not accept Muse's ~15% immediate-kill guess as calibrated; consider it low-to-moderate. If it survives, the sizes and union/overlap counts are exact layer-0 branching data for anchored C4-free SAT. Try this first; a one-off script is minutes of work.

### 2. Corrected common-neighbour AMO redundancy (Muse #3) — concrete encoding, plausible portfolio gain

For candidate selected-line variables `X`, for every pair `x!=z`, let `N_W(x) cap N_W(z)` be common W-neighbours. Add `sum_y (X_x AND X_y AND X_z) <= 1` for nonadjacent `x,z` in W, and `= 0` for adjacent `x,z`. **Correction to the model text:** the universal `<=1` alone permits a triangle on an adjacent pair; the adjacent-pair bound must be 0 (unless already exactly enforced). For nonadjacent `x,z`, two selected common neighbours are precisely an induced C4, so the cardinality constraint is valid and exact as redundancy, stronger propagation than width-4 clauses after partial assignments. Count triples/product auxiliaries on the residual candidate pool first; abort if >2e6 or if presolve already propagates enough. Certificates remain DRAT UNSAT plus C5-orbit transitivity; a DRAT proof with redundant constraints is still valid if the encoding is sound. Guessed ~20-30% chance of measurable SAT speedup, low chance alone closing the census. Not seen in prior round17 proposals; genuinely new encoding suggestion.

### 3. Stabilizer-anchor incidence/orbit table (DeepSeek #2) — exact but chiefly bookkeeping

Concrete computation: from explicit PSp generators and each known cover `H_i`, compute `S_i=Stab_PSp(H_i)` (orders 16/16/16/16/4/4 consistent with K3571), orbits and stabilizers on its induced C4 set (412/292/342) and C5 set (1488/1712/1704), then C4-C5 incidence (how many C5s contain each C4's vertices, shared-vertex counts) and stabilizer orbits on incidences. Useful to attribute fixed-anchor completions to known orbits/suborbits, symmetry-break anchored blocks, and validate totals. It is **not** a completeness proof or an independent acceleration: totals 412/1488 etc are already K3571, and some stabilizer data may already be tracked in the census. Worth doing only alongside an anchored enumerator that needs orbit labels.

### 4. C5-C5 double-coset compatibility after discarding the voltage language (DeepSeek #3) — genuinely structural, speculative

The first finite calculation is well-defined: H5 of order 5 acts on the 27,659,520 C5 tuples; enumerate double cosets `H5\PSp/H5` (or H5-orbits on the C5 orbit), and for each relative position classify shared C5 vertices/edges, W-adjacencies in the union, and which positions are jointly compatible with an induced triangle/C4-free selected graph. A hypothetical outside cover's C5 set must be pairwise compatible. **Reject `v(C4)=0` as written**; it comes from the flawed voltage model below and must be re-derived in selected-line terms. Pairwise local compatibility is only necessary and may be weak because Moore gives only `s>=1` C5 in a C4-free cover; a large-clique infeasibility cannot by itself exclude small-s covers. Would need a lower bound on s or additional load/skew constraints. Guessed ~10-20% chance of a useful theorem/pruning within bounded tens of hours; higher implementation cost and risk than 1-2.

### 5. Reject DeepSeek #1 (voltage code) — representation error

A line-side 2-cover is a 100-line **subset** of the 400 isotropic lines with each point on two selected lines; its selected collinearity graph is an induced 8-regular subgraph on 100 vertices. It is not a 2-fold graph covering/lift of W(3,7) or of a fixed base graph, and no covering projection is specified. `Z2^E/delta Z2^V` signings classify double-cover lifts whose cycle parity controls lifting of base cycles; they do not describe induced subgraphs of the base or their girth/cycle counts. The affine-system and C5-count claims are therefore unsupported here. Do not implement unless a concrete base, covering map and correspondence are supplied; I see none.

### 6. Overlap/redundancy notes

- **Muse #1** is not new in substance: the per-orbit numbers `t_i^5` (465,465,535,535,2130,2130; total 6,260) and `t_i^4` (3708,3708,2628,2628,12312,12312; total 37,296) are exactly K3571's conditional target table in stabilizer form. Its useful remnant is the stopping-certificate logic: any new C4-free orbit would contain s>=1 C5 and contribute a positive integer `5s/|G_new|` to fixed-C5 completions, so an exhaustive fixed-C5 count equal to 6,260 with all completions verified in the six known orbits would exclude a seventh C4-free orbit. That logic is already implicit in K3571; it accelerates nothing and still requires the exhaustive count.
- **DeepSeek #4** independently converges with Muse #2 on C5-rooted neighbourhood constraints, which raises confidence in idea 1. Its `30-point/65-block b-matching` is not a precise model: in a girth>=5 graph containing C5, the 30 first-layer vertices need not be independent (an external neighbour of position i may be adjacent to one of position i+2: that forms an allowed 5-cycle, not a C3/C4), so forcing simple degrees into the remaining 65 may omit valid edges. "Point degree 5" is unexplained. Do not run it as written; repair from the clean necessary conditions in idea 1 first.
- **Muse #4** is a low-upside side lane (~5-10% as model says): first verify `tau` is an involution and whether it can fix C5_0; otherwise no anchored quotient exists. A fixed cover would have non-PSp symmetry and could still be new, but this is standard symmetry-restricted search, not a completeness route.

## Bottom line

Both calls succeeded on their single managed attempts: Muse 71.16 s / 285 words, DeepSeek 140.27 s / 277 words, both timeout 240 s, raw/answer/meta saved here. Best new actionable idea is Muse #2's exact C5 exclusive-neighbour sieve (minutes, possible immediate impossibility of all C4-free covers); second is Muse #3's corrected common-neighbour AMO encoding for the C4-free SAT portfolio; DeepSeek #2 is sound bookkeeping; DeepSeek #3 is a riskier structural lead after cleaning its voltage residue. DeepSeek #1 should be rejected, Muse #1 largely restates K3571's conditional targets, and DeepSeek #4 overlaps idea 1 but is underspecified. No new mathematical evidence or certificate was produced by this scouting task.
