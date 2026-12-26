# Round 7 AI scouting (opencode): DeepSeek + Muse

Scope: all writes are confined to the new gitignored directory `scratch/opencode-round7-ai/`; no tracked edits, no commits. Task: `task-27`.

## Outcome in one line

Muse answered once (526 words, 108.656 s, exit 0). DeepSeek produced **no final answer** after bounded retries: two transport failures, one 240 s timeout with no text, and two 240 s timeouts in which its hidden reasoning hit the 32,001-token cap (`output: 0`); the last attempt's 110,772-character unfinished reasoning was recovered from its opencode session. Neither model produced a ready-to-run new high-upside route. Muse's top two proposals are invalid as stated; its only sound proposal is a very expensive exhaustive DLX long shot. DeepSeek's only substantial unfinished algebraic lead also contains a fatal well-definedness error. Details and paths below.

## Prompts

| file | chars / words | SHA-256 | used by |
|---|---:|---|---|
| `prompt.md` | 4888 / 744 | `82ff8fe8592b368940cae34d9cb23a9dd46fb5489e05e65883fbb71ff0838ad1` | Muse (success); DeepSeek attempts 1-2 |
| `prompt_deepseek.md` | 4253 / 613 | `4c5c3cdac702c408ee362e72d6a2943f0622ae9019bc13d0b30dd20872be4b42` | DeepSeek attempts 3-4 |
| `prompt_deepseek_short.md` | 3079 / 447 | `0d2ea7367d7e309ee99e7a02e66abb0732a4e3776f7b3f174dc7ca68ed0713aa` | DeepSeek attempt 5 |

All prompts requested direct answers only, no tools/files/web, <=900 words (DeepSeek retries <=700 / <=550), exactly 3-4 fresh concrete finite computations, and no repeat of the known negative tracks. In the answered Muse call there were no tool calls: one `step_start`, one 3839-char text step, one `step_finish` with reason `stop`.

## Calls (every call individually bounded at <=240 s)

| # | model | transport | wall | exit | result |
|---|---|---|---:|---:|---|
| 1 | DeepSeek plain; Muse `#max` | `--standalone` | 13.062 s / 10.219 s | 1 / 1 | both `ETIMEDOUT`; raw 178 B each |
| 2 | `opencode/deepseek-v4.1-flash-free` | background service | 243.172 s | 1 (killed) | timeout; stdout only one `step_start`; no text |
| 3 | `opencode/muse-ember-1.1-free#max` | background service | 108.656 s | 0 | **answer captured**, 3839 chars / 526 words |
| 4 | DeepSeek plain | background service | 48.469 s | 1 | `ETIMEDOUT`; raw 178 B |
| 5 | DeepSeek plain | background service | 241.734 s | 1 (killed) | timeout; `step_finish` reason `length`, tokens input 10122 / output **0** / reasoning **32001**, then a second step started; no text |
| 6 | DeepSeek plain | background service | 240.265 s | 1 (killed) | timeout; stdout only one `step_start`; no text. Exported session shows assistant finish `length`, input 9020 / output **0** / reasoning **32001**, and a synthetic token-limit nudge |

Only call row 1 (the initial DeepSeek+Muse pair) used `--standalone`. Because both models failed with the same transport error there, the harness was changed to use the already-running background service for every later call. Muse then succeeded on its only reaching-model call. DeepSeek's retries were all bounded; call rows 2, 5 and 6 (DeepSeek attempts 2, 4 and 5) hit the hard cap; attempts 1 and 3 never reached a model answer. No DeepSeek final text exists in any raw stream; `extract_answer.py` reports `NO TEXT PARTS`.

## Raw / meta / answer paths

- Muse answer: `muse.answer.md`; raw NDJSON `muse.stdout.jsonl` (4942 B, SHA-256 `ac662af4a33178a2a14dc297248f7f65d415885a36631fd6fe349889dad45772`); `muse.stderr.txt` (0 B); `muse.meta.json`. Tokens: input 7577, output 1165, reasoning 24541. Failed first transport: `muse.attempt1_transport_fail.*`.
- DeepSeek attempts: `deepseek.attempt1_transport_fail.*`, `deepseek.attempt2_timeout.*`, `deepseek.attempt3_transport_fail.*`, `deepseek.attempt4_timeout.*`, `deepseek.attempt5_timeout.*`. Current `deepseek.stdout.jsonl` / `deepseek.meta.json` / `deepseek.stderr.txt` (0 B) are the final attempt 5 copies. There is no `deepseek.answer.md`.
- Attempt 5 session export and partial reasoning: `deepseek.attempt5.session_export.json` (117560 B), `deepseek.attempt5.partial_reasoning.md` (110772 chars / 18279 words, SHA-256 of the reasoning string `14e4b67f3b94de8981cefaf1d7ae586c3555ea5404965922fc5cb800d0ef29ef`), `deepseek.attempt5.session_export.err.txt` (empty). The reasoning is an unfinished internal brainstorm, **not** a model answer and not a proposal set.
- Harness (copied from the tracked round-6 scout and adapted): `run_opencode.py`, `extract_answer.py`.

## Muse answer assessment (ranked)

Muse's four proposals are in `muse.answer.md`. The answer obeyed the word cap and format, but quality is poor: the first two are mathematically invalid as stated, so the list should not be forwarded as four candidate computations.

### 1. Cross-association-scheme ILP against Y0 -- INVALID as stated

Muse proposes `Sp(4,7)` orbitals on ordered line pairs, a dual eigenmatrix `Q`, and Delsarte inequalities `sum_i n_i Q_ij >= 0` for the **cross**-distribution `n_i = #{(y,z) in Y0 x Z : relation i}`. Delsarte/MacWilliams positivity applies to the **inner** distribution `x^T A_i x` of a single subset; for a cross-distribution `y^T A_i z` between two different subsets the dual transform has no nonnegativity sign in general and can be negative. Thus an ILP using those inequalities could report infeasible without proving that no disjoint Z exists.

For the coarse Sp scheme the cross counts are even forced: ordered pairs `Y0 x Z` give `n_id=0`, `n_meet=sum_p 2*2=1600`, `n_disjoint=8400` (and any valid 2-cover's inner distribution is fixed: `a_0=100`, `a_meet=800`, `a_disjoint=9100`). Refining by `Stab(Y0)` point orbits gives extra integer count variables, not valid PSD inequalities inherited from `Q`. Verdict: do not run; ranking depends on an invalid proof step. It is at best a bookkeeping enumeration, not a certificate.

### 2. Spread-pair Delta-switching -- DEAD by K3352, not just the regulus subcase

Muse proposes `S=A Delta B` for spreads `A,B`, then exact completion inside `U = union C`, `C=A cap B`, with a special regulus k=8 case. K3352 exhaustively enumerated all 1176 spreads and all 690900 pairs: intersections are only **k=1** (176400 pairs) or **k=8** (514500 pairs); in particular every two spreads meet in 1 or 8 lines. The following short proof closes the whole proposal without assuming Muse's regulus claim or any odd/even characteristic subtlety:

- `|S|=100-2k`. Outside `U`, `S` has load 2; on `U`, load 0. Any `S union T` 2-cover requires every `T`-line contained in `U` and every point of `U` on exactly 2 `T`-lines. Since `|U|=8k`, counting incidences gives `8|T|=2|U|=16k`, so `|T|=2k`.
- For `k=1`, `U` is one W-line; the only W-line contained in its 8 points is itself, so two distinct `T`-lines covering each point twice cannot exist. Impossible.
- For `k=8`, any `T`-line contained in `U` either is one of the 8 lines of `C`, or is distinct from all of them. A distinct line has 8 points, each on a unique line of `C`, and meets each `C_i` in at most one point; hence it meets **all 8** `C_i`, i.e. is a common transversal of `C`. Any two skew lines in `GQ(7,7)` have exactly q+1=8 common transversals, so there are at most 8 such transversal W-lines. Hence at most 8 C-lines + 8 transversals = 16 candidate T-lines; `|T|=16` forces T to contain all 8 C-lines and all 8 transversals `C'`.
- Those 8 transversals cover every point of `U` once, so they are pairwise disjoint, and `A'=(A\C) union C'` is a spread of 50 lines intersecting `A` in exactly `A\C`, namely 42 lines. This contradicts K3352's exhaustive intersection set {1,8}.

Therefore no spread pair admits a completion of the form `S union T`. Muse's "k=8 regulus" subcase would in particular produce such a 42-line intersection; it is impossible here. Verdict: dead; no compute. (This is independent of the question whether odd-characteristic W(3,7) contains a hyperbolic subquadric/regulus grid; the odd-characteristic suspicion is an additional reason not to trust the algebraic recipe.)

### 3. Exhaustive DLX for Z disjoint from Y0 with root-orbital branching -- sound, but not cheap

Universe: 300 lines outside Y0, demand 2 per point; each point has 6 available lines (since Y0 contributes its 2), hence <=15 pairs. Branching first on a point with fewest pairs and then on `Stab(Y0)_{p0}` orbits of pairs is a valid symmetry reduction: any solution is carried by `Stab(Y0)` to one whose pair at `p0` is a chosen orbit representative. It is an exhaustive exact search, unlike the witness Hamming balls, so a complete UNSAT tree would be a proof (modulo implementation correctness) and a leaf is a disjoint 2-cover.

However it is essentially a standard DLX/MaxSAT-style tree with only a small root symmetry reduction; after fixing a pair the stabilizer is likely tiny/trivial. The state space is enormous and Muse's own estimate is days with unknown tree size. The prompt asked for cheap high-upside routes; this is a high-payoff long shot, not a near-term computation. It is the only mathematically sound idea in Muse's list, so it ranks first among Muse's valid options, but a short node-capped pilot is the most I would spend unless large CPU is free. Do not expect a quick verdict.

### 4. Cyclic-orbit ILP seeds + bounded exact repair -- executable, low novelty / low expected value

Sampling `g in Sp(4,7)`, taking `H=<g>`, minimizing invariant line-load defect over H-orbits, then exact bounded repair is coherent. But an H-invariant exact cover is already invariant under every element of H, in particular a prime-order element `g^{ord(g)/p}`; defect-0 cases therefore fall inside the invariant-cover census/orbit families already being explored (and the answer's `<=200` orbit variables is not guaranteed for small-order g). For positive defect, the claimed route is warm-starting bounded exact repair from a symmetric near-cover, the same broad repair-basin tactic that has repeatedly returned only known profiles/transports; there is no evidence the minimum defects are small, and large defects would make exact repair as hard as the existing walls. Symmetry breaking by repair is possible in principle, but this is closer to rehashing orbit-count plus bounded local repair than to a fresh route. Verdict: low priority; not recommended over the already-running two-colour, anchored-trade and involution-census tracks.

## DeepSeek result

No final answer or ranked proposals were produced, so there is nothing to rate as a DeepSeek answer. The first request ran ~240 s and yielded only a `step_start`; a retry with a 613-word prompt ended at the 32,001 reasoning cap with zero output and started a new step; a final 447-word prompt again produced only reasoning before the hard cap. Two other attempts failed at transport. The full audit trail is above.

For completeness only, `deepseek.attempt5.partial_reasoning.md` records the unfinished stream of thought. It is not vetted, not concise, and includes abandoned or contradictory passages. Themes considered there:

- low-weight codeword / kernel-lattice search in the incidence matrix (the reasoning itself estimates nullity ~224, or at least ~174 after shortening on Y0, and rejects it as too heavy for generic ISD);
- random low-degree varieties / character-sum predicates (quadratic forms, sparse sextic forms) on Q(4,7); no concrete uniform construction survived its own counting;
- SOS/Lasserre or spectral proof around Y0 and eigenvalue -8; only a high-level, heavy suggestion, no model;
- fixing a spread and parameterizing a 2-cover as choosing 2 points on each of the 50 spread lines with every other line sum 2, possibly canonical augmentation/orderly classification; semi-concrete but essentially a reordered exact-cover search, never developed or costed;
- a final prolonged attempt to build hemisystems/2-ovoids from quadratic characters of an alternating form `B` evaluated on Plucker coordinates: `H_B = {L : B(omega_L) is a nonzero square}`. This is **not a valid recipe as stated**: Plucker coordinates of a 2-plane scale by `det(g)` under a general basis change, an arbitrary scalar, not only by squares; hence `chi(B(omega_L))` is not well-defined on projective points (an orientation/metaplectic choice would be needed). Its claimed per-line count of four squares is therefore basis-dependent and cannot define an m4 cover. Treat this lead as invalid unless a canonical orientation fixing the square class is supplied and checked.

## Bottom line for the lead

No new executable high-upside computation from either model is ready to displace the current round-7 tracks. Do not spend compute on Muse rank 1 or rank 2, or on DeepSeek's unfinished alternating-form square-character construction. Muse rank 3 is a valid but very expensive exhaustive long shot; Muse rank 4 is low-novelty orbit warm-start repair. DeepSeek must be recorded as **no answer within 240 s** on this frontier (reasoning-cap exhaustion). Model claims are unverified; the invalidity arguments above are ours.
