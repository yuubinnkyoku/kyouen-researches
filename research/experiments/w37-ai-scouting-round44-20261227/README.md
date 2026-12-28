# Round44 AI scouting (scratch, task-214)

Untracked scratch only. No tracked edits and no commits. Only this new directory `scratch/opencode-round44-ai/` (ignored by `.gitignore` line 31) was written. Preexisting tracked modifications (19 `n11` `costchild-verdict-*.csv` files) were present at the start and were not touched. No mathematics/search code was written or run here; the only computation was copying the tracked runner and arithmetic sanity checks on the response. All model content below is an **unverified model claim**, not a computed result.

## Outcome

**Mixed: one real model answer, one model with no answer.** Muse returned one textual answer on its initial call (exit 0, 4 ideas, 256 words). DeepSeek returned HTTP 429 on its initial call, then its single allowed retry failed with a network transport `ETIMEDOUT`; DeepSeek produced zero textual answers. Raw stdout/meta/answer files for every call are preserved below.

| tag | model | attempt | started (+09:00) | ended | wall s | exit | timeout | raw stdout lines / bytes | text events | answer | outcome |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---|
| `muse.attempt1` | `opencode/muse-ember-1.1-free#max` | initial | 2026-12-28T09:51:18.2483165+09:00 | 09:51:48.6139413 | 30.37 | 0 | false | 3 / 3088 | 1 | 2057 B, 2031 chars, 256 words | **answer** |
| `deepseek.attempt1` | `opencode/deepseek-v4.1-flash-free` | initial | 2026-12-28T09:51:50.2391173+09:00 | 09:51:57.3062274 | 7.07 | 1 | false | 2 / 894 | 0 | 0 B | HTTP 429 `provider.free-limit` |
| `deepseek.retry1` | `opencode/deepseek-v4.1-flash-free` | retry | 2026-12-28T10:00:50.9349732+09:00 | 10:01:05.8736592 | 14.94 | 1 | false | 1 / 178 | 0 | 0 B | transport `ETIMEDOUT` |

The two initial calls were separate bounded jobs with the tracked runner's `-TimeoutSec 180`; they overlapped by only ~2 s (muse ended 09:51:48, DeepSeek started 09:51:50). Muse succeeded, so it was not retried. DeepSeek's initial raw error was `provider.free-limit` / `FreeUsageLimitError`, status 429, `retryAfterMs=3848000` (64 min 08 s from the error timestamp near 09:51:56.7, nominally ~10:56:05, later than round43's ~10:00-10:09 projection). Exactly one retry was made near 10:01 as authorized; it ended with `{"type":"error","timestamp":1798419663289,"sessionID":"","error":{"type":"unknown","message":"Transport: ETIMEDOUT: Unable to connect. Is the computer able to access the url?"}}` in 178 raw bytes, 0 stderr bytes, 0 text events, 0-byte answer. It was not an HTTP 429 response and carried no retry advice, so whether the free limit had reset is unknown. The retry policy was then exhausted; no third call was made and no DeepSeek output was fabricated.

## Prompt

`prompt.txt`: 2,436 characters including trailing newline (2,429 non-newline characters), 329 whitespace-delimited words, SHA-256 `eb5c74b31cf2c40d3ded6b2bea9ac16cacc24b62e8089758120e0e9d2b332c01`. It asked for <=4 ranked genuinely NEW concrete ideas in <=320 words, each with exact object, first computation, certificate/proof value, and pitfall/odds, separating exact claims from unverified model claims. It carried the lead-supplied round44 frontier: anchored C4; T>=37,296 / 286 H-orbits; K3585 matching-pair decomposition and 8 known pair-subset orbits with per-subset counts; K3589's 67 externally DRAT-verified excluded orbits (all excluded k>=6) plus 32 solver-only CP-SAT closures = 99/104 reported closed, remaining 5 [idx3 k2 mask5 orbit12, idx5 k3 mask7 orbit24, idx14 k3 mask67 orbit36, idx15 k3 mask69 orbit72, idx32 k4 mask197 orbit36], weight 180/3948; active round44 lanes (multi-seed long CP-SAT, longer DRAT on CP-SAT-only k5/k4, known-solution-block independent exact counts idx57/16/18, structural proof); and repeated/failed directions. These are prompt facts from the task/K items, not model output.

## Muse response: 4 unverified ideas

Extracted answer: `muse.attempt1.answer.md` (2057 bytes). Raw stdout is three NDJSON lines: `step_start`, one `text` part of 2030 characters, and `step_finish` with `reason:"stop"`; stderr is zero bytes. The runner extracts only `text` parts, never reasoning/tool data. Nothing in the four ideas was tested here. The model itself labeled all tractability/odds as hypotheses and claimed no new computed results.

1. **Ball-projection UNSAT** (self-estimated odds ~15% cheaply decisive). For each remaining mask, take interior = points within incidence-distance d of chosen pair-lines, subsystem = all residual lines meeting interior with residual demands; run exact DP/backtracking for d=1,2,3 per orbit. Claimed certificate: a small exhaustive subsystem proof refutes the parent because every completion restricts to it. Stated pitfall: subsystem may grow fast.
2. **Pseudo-Boolean VeriPB proof** (self-estimated odds ~10-20% for at least k4). Encode OPB x_l in {0,1}, sum x=96, pair-unit fixings, point coverage inequalities sum_{l containing p} x_l >= demand_p; export idx3 then idx32, run RoundingSat to produce a VeriPB cutting-planes proof checkable against the tracked encoding (explicitly distinguished from the invalid CP-SAT-internal DRAT). Stated pitfalls: proof explosion, weak coverage rows. Note for reviewers: whether the suggested >=-demand OBP is equivalent to the tracked exact-cover CNF, and whether the proposed solver/proof toolchain is available, were not checked here.
3. **Cube-and-conquer DRAT** (self-estimated odds ~20% idx32, <10% idx3). Partition tracked CNF+S by lookahead cubes on neutral lines frequent in CP-SAT conflicts; build 256-4096 cubes, solve the eight hardest with Kissat/DRAT and extrapolate. Claimed certificate: disjoint union of per-cube DRAT proofs covers the parent. Stated pitfalls: cube/proof blow-up; framed as distinct from longer single DRAT runs, though still in the DRAT-proof family.
4. **Frontier plug-DP, all subsets at once** (self-estimated odds <=10%, but cheap decisive profile test). Order 372 lines clustered by demand-1 points; DP state = (capped frontier cover-counts, chosen-count, chosen pair-mask); abort unless max frontier <=24. Claimed certificate: a hashed DP table certifies exact per-subset counts and T. Stated pitfall: 3^frontier explosion (cf. SharpSAT-TD failure). Note for reviewers: a hashed table needs a reproducible/trusted checker and exact (not capped) counts to serve as proof; this is a DP/counting approach despite differing from prior generic attempts.

### Incorrect line labeled "Derived exactly"

Before the four hypotheses, the answer says: `Derived exactly: |Stab_H(S)|=12,6,4,4,2 respectively` for idx3,5,14,15,32. This is **wrong**. Orbit-stabilizer with |H|=144 and the prompt's orbit sizes 12,24,36,72,36 gives |Stab_H(S)| = 144/orbit_size = **12,6,4,2,4**: the last two values are swapped (idx15 should be 2, idx32 should be 4). The answer file is preserved verbatim and this erroneous "exact" claim must not be cited. The arithmetic correction is immediate from the supplied orbit sizes; no search was run.

## DeepSeek response

No content. `deepseek.attempt1.answer.md` and `deepseek.retry1.answer.md` are intentionally zero-byte faithful outputs. Initial raw stdout is two NDJSON lines: `step_start` then the 429 free-limit error object. Retry raw stdout is one error line with empty `sessionID` and the transport message above. No model claims, fallback ideas, or research directions from DeepSeek exist to assess.

## Transport and artifacts

`run_one.ps1` was copied verbatim from tracked `research/experiments/w37-ai-scouting-round17-20261226/run_one.ps1`: 4,118 bytes, SHA-256 `d7437fc0b7f0022bea8696b529fc7262d5b31ab8fba95337eede45a0b1f14d0c` (matches source). It runs `opencode run --standalone --auto -m "<model>" --format json`, sends the UTF-8 prompt on stdin, kills at timeout, and extracts only textual `text` events. `work/` is empty (no created files). `file_hashes.txt` lists size and SHA-256 of every file in this directory except itself.

Raw stdout SHA-256:

| file | bytes | SHA-256 |
|---|---:|---|
| `muse.attempt1.raw.stdout.jsonl` | 3088 | `1e32025c6c7feae44cc237e66eb5211f3a31a09c7d73f0b8879e0f0d0b561cee` |
| `deepseek.attempt1.raw.stdout.jsonl` | 894 | `ef2a81299abd63b685ccdc258b5abb4f85320368c7d14eb06d10f14ce2b9b8c9` |
| `deepseek.retry1.raw.stdout.jsonl` | 178 | `330bbc32a797c1ca2cc77ff8f2eb0c0a3276f097bc7127029964543ec56fe385` |

The three stderr files `muse.attempt1.raw.stderr.txt`, `deepseek.attempt1.raw.stderr.txt`, `deepseek.retry1.raw.stderr.txt` and the two failed-call answers `deepseek.attempt1.answer.md`, `deepseek.retry1.answer.md` are zero bytes (SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`). `muse.attempt1.answer.md` SHA-256 is `89abfef82905a5ddaa89ec4a8022d2c090a2598e680118760dbb7df78e1ecabf`. Metadata files and `prompt.txt` hashes are in `file_hashes.txt`. Full hashes of all evidence files are there; README is included there too.

## Bottom line

Muse's four hypotheses (ball-projection UNSAT, PB VeriPB proof, cube-and-conquer DRAT, frontier plug-DP) are unverified scout suggestions, with self-estimated odds at most ~20%; one prefatory "exact" stabilizer claim is arithmetically false as noted. DeepSeek gave nothing on either attempt. No mathematical claim here is established by this task.
