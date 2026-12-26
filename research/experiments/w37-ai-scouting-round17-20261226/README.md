# Round17 AI scouting (scratch, task-79)

Untracked scratch only. No tracked edits, no commits, no mathematical search code was written or run here. The only computation was two model calls plus metadata extraction. The pre-existing tracked modification `research/experiments/n11-14791-battery-0300z-20261226/output/costchild-verdict-14791.csv` was present at start and was not touched. Every new file is under `scratch/opencode-round17-ai/`.

## Transport and raw artifacts

`run_one.ps1` was copied verbatim from tracked `research/experiments/w37-ai-scouting-round16-20261226/run_one.ps1`; both files are 4,118 bytes with SHA-256 `d7437fc0b7f0022bea8696b529fc7262d5b31ab8fba95337eede45a0b1f14d0c`. It runs `opencode run --standalone --auto -m <model> --format json`, sends the UTF-8 prompt on stdin, kills on the per-process timeout, and extracts only textual `text` events (never reasoning/tool data). Both known-good models were launched together in separate background processes at local `2026-12-26T19:47:22.07+09:00`, each tried once.

Prompt: `prompt.txt`, 2,289 characters, 332 whitespace words, SHA-256 `07ae5d190c1af6b36fbd6828a67b264d68e542506ba87f553d8d08493cfbad4e`. It carried all round17 frontier facts supplied by lead and requested <=350 words, <=4 ranked concrete finite directions with exact object/first computation/certificate/proof value/pitfalls/odds. Both answers obeyed the limits.

| tag | model | timeout | outcome | wall | answer | raw stdout | stderr |
|---|---|---:|---|---:|---|---|---|
| `muse` | `opencode/muse-ember-1.1-free#max` | 220 s | exit 0, no timeout | **36.18 s** | `muse.answer.md`, 2,387 chars / **289 words**, one text event | `muse.raw.stdout.jsonl`, 9,838 bytes, 6 NDJSON lines | 0 bytes |
| `deepseek` | `opencode/deepseek-v4.1-flash-free` | 240 s | exit 0, no timeout | **110.05 s** | `deepseek.answer.md`, 2,245 chars / **294 words**, one text event | `deepseek.raw.stdout.jsonl`, 3,308 bytes, 3 NDJSON lines | 0 bytes |

Metas (`muse.meta.json`, `deepseek.meta.json`) record exact start/end, hashes, timeouts, byte/line/word counts and `errors=[]`. Muse's raw stream contains a non-research harness `interview_submit_state` tool event before its single answer text; only the answer text was extracted. DeepSeek's answer is a genuine first printed answer from a 240 s retry; round16's plain 220 s timeout was not a negative result and is not counted as a proposal. Raw hashes: Muse stdout `6f47b8be…52bc4`, DeepSeek stdout `6e68dc98…ced3b`, both stderr empty `e3b0c442…b855`. No retry was needed or made. Work/caches are confined to `work/`.

## What the models proposed (unverified model text)

### Muse, 289 words (`muse.answer.md`)

1. **Complete B-census modulo centralizer.** `C_GSp(B)`-orbits on B-invariant 2-covers, stratified by B-orbit weight/profile. Fold incidence by B; enumerate only centralizer lex-leader representatives; split the unresolved cube by profile coordinates; validate orbit-size sum against an independent quotient count. Expected 10–80 compute-hours; model odds 55% completion, 5–10% new cover. Pitfall: small centralizer or exploding cube.
2. **Fixed Y0 via saturated lattice.** Write `z=Y_i+sum c_j d_j` in the known-difference basis of `K_Z`, impose 100 zero coordinates, reduce coefficient lattice, then box-enumerate `0<=z<=1` by meet-in-the-middle/ILP. Expected 20–200 h; model odds ~20% resolves, ~10% finds Z.
3. **Normalized a=17 trades.** Minimal disjoint `T+,T-`, size 17, GSp-lex-minimal; first fix an ordered pair from `T+` per line-pair/GQ-distance orbit, then case-SAT with support/minimality constraints. Expected 5–40 h; ~35% resolves a=17. Pitfall: definitions and pair-case proliferation.
4. **Asymmetric canonical augmentation.** GSp-canonical exact covers `Ax=2` with no imposed stabilizer; orderly generation choosing 2 of 8 lines through successive points, generator-based canonical pruning/orbit-hash checkpoints; C4/V4 quotient slices only as filters. Expected 50–500+ h per exhaustive profile; ~30% completes one profile, ~5% finds new.

Muse calls generic fixed-Y0 SAT, odd-prime stabilizers, tabu/SA/MaxSAT dead.

### DeepSeek, 294 words (`deepseek.answer.md`)

1. **B-fixed census plus orbit-stabilizer count.** Quotient lines/points by B, finish unresolved cube with blocking SAT/DRAT, and compute predicted `N_B(O)=|C_G(B)|*|H∩B^G|/|H|` from the known orbit's stabilizer H. Cost 20–200 CPU-hours; certificate complete list + DRAT/blocking counts. Equality proves no new B-fixed cover outside O; excess gives a new cover. Pitfalls: multiple B-classes, incomplete blocking. Model odds ~65% within 100 CPU-hours.
2. **Normalized a=17 trades extended to covers.** Disjoint `(P,N)`, sizes 17, `A(1_P−1_N)=0`, modulo GSp fixing a support line; first enumerate point-degree 1/2 templates then extension SAT. Cost 50–300 CPU-hours; ~25% within 200 CPU-hours. Positive: two covers at distance 17/new orbit or template elimination raises bound to a>=18.
3. **Fixed-Y0 quotient by H=Stab(Y0).** Residual 300-line, degree-6-per-point hypergraph; seek 100 lines degree 2. Compute H-orbits on 300 lines/400 points, enumerate representatives by canonical augmentation/DLX with propagation. Cost 50–500 CPU-hours if `|H|>1`; model odds ~20% if `|H|>=8`, else <5%; claims H=1 is dead direct SAT rerun.
4. **Asymmetric canonical augmentation.** GSp-orbits of partial 2-covers with canonical parent and trivial-stabilizer terminals; first canonical orbits through t=20–25 lines, abort on explosion. Cost 500–5000 CPU-hours; model odds 5–10% within 1000 CPU-hours. It writes `|GSp|=276,595,200`.

DeepSeek calls binary ISD, rational projection, GSp transport, coherent LP, exhaustive sub-24 trade search, generic repair/SA/tabu dead.

## Scout assessment (lead-facing, not model claims)

No new cover, trade, certificate or theorem was produced by this scouting task. All model percentages are uncalibrated guesses; below are my calibrated guesses.

### 1. B-fixed census with exact orbit-stabilizer prediction — best and immediately actionable

DeepSeek's counting formula is the one genuinely useful fresh contribution. Work in the effective projective group `G=PGSp(4,7)` of order 276,595,200 (scalar kernel acts trivially on lines), not unquotiented GSp. Let `O=G.Y` be the known 2-cover orbit, `H=Stab_G(Y)`, and B the chosen pseudo-involution. If the B-fixed covers in O are counted with the same labeled-cover convention as the solver census, then

`|O^B| = |{g in G : g^{-1} B g in H}| / |H| = |C_G(B)| * |H ∩ B^G| / |H|`.

For each `h in H ∩ B^G`, the fiber `{g: g^{-1}Bg=h}` is a coset of `C_G(B)`, and each cover is represented `|H|` times. This is not an approximation. First computation (minutes): enumerate H, `C_G(B)`, exact B-conjugacy test for each h, and the intersection; compare with total distinct B-fixed covers from the census. If total equals this predicted count and enumeration/proof is complete, every B-fixed 2-cover is already in O; combined with the solver-reported elimination of all non-pseudo prime-order stabilizers, no symmetric 2-cover outside O exists. Any excess is a B-fixed cover outside O. Three profiles alone are not an orbit-equivalence certificate: counts must be total and labeled consistently. Test every non-conjugate pseudo-involution class if more than one exists. Centralizer-orbit classification is useful as a compressed enumeration and orbit-size checksum, but do not make lex-leader enumeration the first step; the closed-form count is cheaper and exactly falsifiable. The remaining `cube000` subtree and proof-quality reporting (CP-SAT statuses versus independently checked DRAT) are the real bottlenecks. The active `scratch/bfixed-round17` worker is already pursuing this; coordinate rather than duplicate. Scout odds: ~55–65% completion within tens of CPU-hours given >=8,894 explicit solutions already; chance the complete count reveals a new B-fixed orbit perhaps ~5–10% (higher impact is proving all symmetric covers are known).

### 2. Normalized a=17 trade elimination — real but already in flight, and both models blur the right reduction

This is not fresh: `scratch/lead-r17` was already running a17 normalized cases during this call. At 19:48 the visible `a17_n2_1_normalized.json` had five n2=1 representatives all INFEASIBLE in 0.09–0.11 s, and the then-visible `a17_normalized_all.json` had five n2=2 representatives all INFEASIBLE in 0.14–0.22 s; the file was still growing later. Those are provisional worker-scratch statuses I observed, not independently audited results. They suggest many a17 templates may also die in presolve, so working them out is worthwhile, but assignment belongs to that worker. Muse's ordered-pair per GQ-distance sketch and DeepSeek's support-line fixing are insufficiently precise: a16 needed classification of point-multiplicity patterns and local incidence orbits to obtain exhaustive representatives. A trade is a kernel difference; it need not be extendable to two 2-covers. Imposing extension SAT finds only cover-switching trades and cannot support the general `a>=18` bound. Conversely a found trade need not give a new orbit: switching known covers may remain in O. Even full a17 elimination is a computational strength reduction, not directly a new 2-cover. Scout odds: conditional on the fast presolve seen, ~20–35% that all a17 normalized cases close in bounded tens of CPU-hours; value modest; do not double-run.

### 3. Fixed-Y0 quotient by Stab(Y0) — dead as proposed; saturated-lattice route is a revival trap

Tracked `research/experiments/w37-y0-sat-round16-20261226/README.md` already records `|Stab_GSp(Y0)|=16`, semiregular on 25 point orbits, and that any Y0-disjoint 2-cover has trivial stabilizer (K3293), so H acts freely on solutions. Therefore no nontrivial H-invariant disjoint Z exists; an H-orbit-union quotient cannot produce one. Round16 already implemented exact H symmetry breaking and still had no witness. H only gives a factor-16 reduction for unrestricted search, not a new method; DeepSeek's `|H|>=8` case is already the tested case. Muse's basis expansion in the saturated `K_Z` restates the closed SNF/LLL/coset approach: saturation removes the lattice-index obstruction, rank remains 175, and the 100 zero coordinates only couple dense coefficients. No short box or tractable rank reduction is supplied. Low priority; neither model gave a genuinely new fixed-Y0 attack.

### 4. Asymmetric canonical augmentation — valid direct target, but expensive and not a near-term bet

Both models converge on orderly/canonical generation. It is the only proposal here that addresses unrestricted/asymmetric covers rather than symmetric ones. Correct the group: PGSp has order 276,595,200; GSp has an extra scalar kernel of order 6 acting trivially, so DeepSeek's equation mislabels PGSp. A concrete first step is DeepSeek's t=20–25 orbit-growth probe; abort or redesign if partial orbit counts explode. Muse's "choose 2 of 8 lines per point" is not yet an orderly algorithm: it must enforce every line's eight incidences exactly once, capacity<=2, complete canonical-parent testing, and sound orbit hashing. C4/V4-invariant slices can only find already-excluded symmetric covers, so they are not useful asymmetric filters. Expected tree far too large for naive exhaustive generation; I agree more with the models' low end: ~5–10% chance even of new asymmetric cover within 1,000 CPU-hours, <5% of exhaustive completion in that budget. Run only as a bounded side probe.

## Bottom line

Both calls succeeded on their single attempts: Muse 36.18 s / 289 words, DeepSeek 110.05 s / 294 words with 240 s timeout (a successful retry after round16's 220 s timeout). Raw prompt, NDJSON, stderr, metas and extracted answers are saved here. The highest-value next action is to compute the exact B-fixed count predicted by `|C_G(B)|*|H∩B^G|/|H|` and use it to close/check the incomplete census; a17 is already being normalized by lead; fixed-Y0 H quotient and saturated-lattice enumeration should be rejected; canonical augmentation deserves at most a bounded orbit-growth pilot. No new mathematical evidence or certificate beyond these model suggestions was produced.
