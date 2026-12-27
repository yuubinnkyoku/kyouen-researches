# Round32 AI scouting — spread-exchange a42 trades, completion cores, DRAT a18

Status: both calls completed first try. Scout artifacts only; **no proposals implemented or mathematically verified** in this task. Scratch is gitignored; no tracked edits, no commits.

## Method and provenance

- Task: shared task-154, claimed by `ai-round32`. Asked for <=350 words, exactly 4 ranked NEW concrete testable directions per model, with object / first finite computation / certificate / pitfall / odds; no tools, no essays.
- Prompt: `prompt.txt`, 285 words, 2054 chars, SHA-256 `7d806c4af70f5f635dd7617a299b62393d4b5612b1b3eafcd0bda8189ea745a7`.
- Runner: byte-identical copy of tracked `research/experiments/w37-ai-scouting-round17-20261226/run_one.ps1`, SHA-256 `d7437fc0b7f0022bea8696b529fc7262d5b31ab8fba95337eede45a0b1f14d0c`, placed in this scratch directory so its `$base` outputs and `work/` stay inside `scratch/opencode-round32-ai/`. Tracked runner/directory untouched.
- Invocation: one concurrent invocation per model, `opencode run --standalone --auto -m "<model>" --format json`, prompt via stdin, timeout240. Both exit0, `timed_out=false`, `errors=[]`, zero retry.

| Tag | Model | Exit | Wall s | Answer words / chars | Raw stdout / stderr | Events |
|---|---|---:|---:|---:|---:|---|
| muse | `opencode/muse-ember-1.1-free#max` | 0 | 33.22 | 315 / 2375 | 3432 B / 0 B | `step_start,text,step_finish` (1 text event) |
| deepseek | `opencode/deepseek-v4.1-flash-free` | 0 | 69.30 | 235 / 1755 | 2809 B / 0 B | `step_start,text,step_finish` (1 text event) |

- Muse ran 2026-12-27T23:03:19.8765489+09:00 to 23:03:53.0943010+09:00; DeepSeek 23:03:19.9088653+09:00 to 23:04:29.2061959+09:00. Full run wall from first call ~1.0 min; task including preparation/artifacts well under 9 min.
- Only final textual answer parts were extracted/used (runner behavior). For each tag the answer file equals the sole `text` event trimmed, verified by re-parsing raw NDJSON; no tool calls occurred and model reasoning was not used. The reported odds, counts and names inside answers are model claims, not verified facts.
- Git audit: `git status --short --untracked-files=all -- scratch/opencode-round32-ai research/experiments/w37-ai-scouting-round17-20261226` is empty (scratch is ignored; tracked runner/dir unmodified). The worktree had 18 pre-existing modified n11 `costchild-verdict-*.csv` files before this task. During the calls another process created untracked `research/experiments/w37-ai-scouting-round32-20261227/`; that directory was not created or touched by this scout.

## Artifact hashes (SHA-256, lowercase)

| File | Bytes | SHA-256 |
|---|---:|---|
| `prompt.txt` | 2054 | `7d806c4af70f5f635dd7617a299b62393d4b5612b1b3eafcd0bda8189ea745a7` |
| `run_one.ps1` | 4118 | `d7437fc0b7f0022bea8696b529fc7262d5b31ab8fba95337eede45a0b1f14d0c` |
| `muse.raw.stdout.jsonl` | 3432 | `347d835b19129096241189f26bc92c3a5abb04bc07abb97d32d3d2dab18aa999` |
| `muse.raw.stderr.txt` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `muse.answer.md` | 2405 | `f7fa80dc805b74b7fd8ef0e81cc3b2d3a1e1f3b9c86ae27245c360c0d8e0886c` |
| `muse.meta.json` | 912 | `d66ab66593f5342b0abbfccae3782af632eb62df7e5e9a40d9c0cb41010b9fdb` |
| `deepseek.raw.stdout.jsonl` | 2809 | `4e38652320dda0bc6a154d0457b58bf8fe03bc324fc28a6fbd80d082388845b0` |
| `deepseek.raw.stderr.txt` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `deepseek.answer.md` | 1784 | `02f34b03acdb81a2d1e30882a40fba355f1a619ea659b469d61dd09f5195ec3c` |
| `deepseek.meta.json` | 929 | `751e31261a1d5ff994cd41c74cd6d88a37629144863e70fc803d546b0229d578` |

`muse.meta.json` and `deepseek.meta.json` are the runner-generated metadata (model, prompt hash, timings, exit, event counts, answer metrics). The answer-file byte sizes exceed `answer_chars` because of multibyte Unicode characters.

## Model answers (scout summary; full text in the answer files)

### Muse — 315 words

1. **Orbit-exit a42 switches.** Deduplicate directed spread-exchange a42 trades from the 514,500 pairs; bitset-hash supports; for all known 10,080 covers find contained directed trades, swap, canonical-hash under Aut(W) against the known orbit. Certificate: explicit new-orbit 2-cover or exhaustive zero-exit census by component size. Pitfalls: indecomposable components, swaps may stay in the known orbit. Claims 5% new cover / 80% census.
2. **Third completions from maximal-overlap known pairs.** Core I, difference Delta; split Delta into incidence components, mix components inside the union, then fixed-I exact completion modulo Stab(I) for top cores. Certificate: third cover or per-core UNSAT/DRAT. Claims 10% third completion / 3% outside orbit.
3. **Fixed-Y0 m4 via trade-branching.** Exact load-2 model for Z on the 300 lines outside Y0; branch on deduplicated a42 trades with both sides in the complement; add lex-leader constraints for generators of Stab(Y0), argued sound because a Y0-disjoint Z must have trivial stabilizer. Certificate: Z or DRAT absence. Claims 2% finds Z / 8% proves absence / 50% large pruned frontier.
4. **DRAT a18 by canonical reuse.** Normalized S0-contained 18-line partial spreads modulo Stab(S0); extend the a19–a23 canonical tree by parent/downward memoized canonical hashes of 17-subsets, split branches by Stab(S0) line orbits, cross-check the F49 coset graphs. Certificate: complete per-parent a18 census/replay logs or >=10x node reduction. Claims 35% complete / 60% >=10x speedup.

### DeepSeek — 235 words

1. **Trade-switch breaking.** For a known 2-cover C and spread-exchange a42 trade (R,A) with R subset C and A disjoint C, form C'=(C\R) union A; invert line-to-trades to avoid scanning 514,500 x 10,080. Certificate: explicit 100-line load-2 cover with orbit/stabilizer, or exhaustive containment table. Claims 10% new cover, decisive either way.
2. **a42 trade orbit/containment atlas.** Aut(W)-orbits, stabilizers, multiplicities and containment masks of all 514,500 trades against the 10,080 covers plus Y0; invariant filters then exact canonicalization. Certificate: canonical representatives, stabilizer orders, containment counts. Claims atlas 85% / new-cover lead 15%.
3. **Third completions of 8-line spread cores.** For each Aut-orbit of D=U intersect V (8 lines), exact-cover enumerate all spreads W containing D beyond U,V; record overlaps |W intersect U| and |W intersect V|; extract shared-core triples and induced multiway trades. Certificate: completion counts and explicit W. Claims third completion 30% / new trade 10%.
4. **Orbit-cubed a18 DRAT.** Enumerate canonical 18-line partial-spread orbits, solve one cube per orbit, lift/replay UNSAT proofs. Certificate: independently checked DRAT/LRAT plus a certified complete orbit cover. Pitfall: unsound symmetry breaking or duplicate cubes. Claims 25–35%.

## Scout assessment and ranking for lead

All eight items are proposals only. Novelty was judged against the prompt frontier, not against a fresh literature search.

1. **Highest direct upside: DeepSeek #1 trade-switch breaking (with Muse #1/#2 and DeepSeek #2 as supporting census).** This is the cleanest immediate use of the new spread-exchange trades. The swap is incidence-exact whenever R subset C and A disjoint C, so any hit is instantly checkable as a 100-line load-2 cover; then test novelty profile/stabilizer and overlap with Y0. Start with inverted line-to-trade bitsets and cheap invariants before canonicalizing; report containment/extraction counts and switched-cover profile/overlap distribution even if zero new orbits. DeepSeek #2's full orbit atlas is concrete but canonicalization of up to 514,500 instances may dominate; do not promise it is cheap. Muse #1 is largely the same direction, not an independent new idea. Neither model supplied an estimated number of distinct trades or containment hits; these are open first computations.
2. **Best genuinely structural twist: DeepSeek #3, third completions of the 8-line spread cores.** Distinct from Muse #2's known-cover cores, which overlaps round31's overlap-recombination proposal and is already being pursued as active completion-core work. Since all 1176 spreads are known (K3536), the first check can be a cheap hypergraph census on the tracked spread sets: group intersection-8 pairs by their common D and count distinct D with more than two spread completions. If such D exist, each third spread gives additional a42 trades sharing sides (a multiway trade family); if none, this is a quick exact negative. It does not by itself produce a 2-cover, so rank below the direct switches for solving Y0/new2cover, but it is cheap and genuinely new in formulation. Note K3542 reports all 69 selected high-overlap pair-difference witnesses connected/indecomposable, so Muse #2's component-mix step is likely trivial for top pairs; fixed-core completion modulo Stab(I) remains valid but not new.
3. **Fixed-Y0 E0: only Muse #3 addresses it, and it needs a soundness repair before implementation.** The lex-leader idea is plausible if every Y0-disjoint Z indeed has trivial stabilizer (K3293), but the trade-branching is only complete if "neither side selected" branches are retained or the branch set is proved to hit every load-2 solution on the complement. Nothing in the answer proves that hitting property; the low 2% find-Z odds and unresolved original model suggest low priority. Neither model gave a strong new absence/E0 strategy; DeepSeek did not address fixed-Y0 directly.
4. **Lowest novelty / highest proof-engineering risk: DRAT a18 symmetry reductions (Muse #4, DeepSeek #4).** Both are useful only if the orbit cover over normalized tuples is itself certified and the symmetry maps the actual CNF/variable encoding exactly, not just the geometric lines; UNSAT results on one representative cannot simply be copied to other cubes without a checkable proof-transport/orbit argument. Muse's downward parent/17-subset hashing and 10x-speedup target are underspecified, and DeepSeek's 18-line orbit count/odds are unsubstantiated. Treat as engineering proposals to gate on a small control target first, not as new mathematical attacks on a18.

Bottom line for the lead: the concrete fresh output is the direct **spread-exchange a42 switch sweep on the known 2-covers** (DeepSeek #1, supported by #2/Muse #1), plus the cheap **third-spread-completion census of D8 cores** (DeepSeek #3). Fixed-Y0 E0 received only a caveated low-odds branch idea, and a18 DRAT ideas need certified symmetry handling. No model output was promoted as a result or claim.
