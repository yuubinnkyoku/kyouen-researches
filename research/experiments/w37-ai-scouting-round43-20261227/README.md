# Round43 AI scouting (scratch, task-209)

Untracked scratch only. No tracked edits and no commits. Only this new directory `scratch/opencode-round43-ai/` was written. Preexisting tracked modifications (the n11 `costchild-verdict-*.csv` files) were present at start and were not touched. No mathematics/search code was written or run here.

## Outcome

**No model produced any answer. Both free providers refused both calls (one initial call plus one allowed retry per model) with HTTP 429 `provider.free-limit` / `FreeUsageLimitError`: "Free usage limit reached."** Every call exited with code 1 in 9.17-12.43 s, `timed_out=false`, zero text events, zero answer characters/words, two raw stdout lines (894 bytes), and zero-byte stderr. `muse.attempt1.answer.md`, `deepseek.attempt1.answer.md`, `muse.retry1.answer.md`, and `deepseek.retry1.answer.md` are intentionally zero-byte faithful outputs. Nothing here is a model-generated idea, recommendation, or mathematical result; the raw errors are the only model/provider output.

| tag | model | attempt | started (+09:00) | ended | wall s | exit | timeout | raw stdout lines / bytes | text events | answer | provider error |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---|
| `muse.attempt1` | `opencode/muse-ember-1.1-free#max` | initial | 2026-12-28T08:52:12.6692364+09:00 | 08:52:25.0952557 | 12.43 | 1 | false | 2 / 894 | 0 | 0 bytes | 429 free-limit, `retryAfterMs=4216000` (~70.27 min) |
| `deepseek.attempt1` | `opencode/deepseek-v4.1-flash-free` | initial | 2026-12-28T08:52:12.6768341+09:00 | 08:52:25.0703749 | 12.39 | 1 | false | 2 / 894 | 0 | 0 bytes | 429 free-limit, `retryAfterMs=4074000` (~67.90 min) |
| `muse.retry1` | `opencode/muse-ember-1.1-free#max` | retry | 2026-12-28T08:58:10.4226465+09:00 | 08:58:19.5956594 | 9.17 | 1 | false | 2 / 894 | 0 | 0 bytes | 429 free-limit, `retryAfterMs=4230000` (~70.50 min) |
| `deepseek.retry1` | `opencode/deepseek-v4.1-flash-free` | retry | 2026-12-28T08:58:10.4342726+09:00 | 08:58:19.6098460 | 9.18 | 1 | false | 2 / 894 | 0 | 0 bytes | 429 free-limit, `retryAfterMs=3740000` (~62.33 min) |

The two initial calls were launched together as separate managed background jobs with the tracked runner's `-TimeoutSec 180`. Both returned HTTP 429 free-limit errors with explicit retry delays. The single allowed retry per model was made in the plausible earlier-reset window around 08:58 (round42's reported delays pointed to roughly 08:57-09:06), again as two separate bounded jobs with timeout 180. Both retries failed identically. The retry policy was then exhausted; no third call was made. The retry1 error objects reported remaining delays of about 62-70 minutes, putting their indicated reset times at roughly 10:00-10:09 local, far beyond the round43 timebox. This is a provider rate-limit refusal, not a timeout or transport error.

## Transport and artifacts

`run_one.ps1` was copied verbatim from tracked `research/experiments/w37-ai-scouting-round17-20261226/run_one.ps1`: 4,118 bytes, SHA-256 `d7437fc0b7f0022bea8696b529fc7262d5b31ab8fba95337eede45a0b1f14d0c` (matches source). It runs `opencode run --standalone --auto -m "<model>" --format json`, sends the UTF-8 prompt on stdin, kills at timeout, and extracts only textual `text` events (never reasoning/tool data).

Prompt `prompt.txt`: 2,335 non-newline characters (2,336 including trailing newline), 338 whitespace words, SHA-256 `78a6297b8e222158988b80d6ca5c648b508835a4e5e40853084c5124fbe6fedb`. It asks for <=4 ranked genuinely new concrete ideas in <=320 words, carrying the lead-supplied round43 frontier: fixed-C4 anchor residual instance and known 37,296 completions / 286 H-orbits with independent lower bound T>=37,296; K3585 matching-pair decomposition (12 pair-lines perfect matching/partial spread, 4096 subsets in 112 H-orbits, known only 8 / 148 subsets, k=0..4 counts summing 37,296, zero-mismatch per-subset formula predicting k>=5 zero, CP-SAT 85 INFEASIBLE + 19 UNKNOWN excluded orbits without DRAT, LP only 2 infeasible); K3586 D2 two-block footprints and neutral degree distribution, SharpSAT-TD/DPLL bounded status; active round43 lanes (long CP-SAT on remaining 19, SharpSAT-TD exact-count rebuild, independent counts for 8 known orbits, alternate verifier/proofs); and repeated/rejected directions. It requests mechanisms proving remaining low-k excluded orbits infeasible and/or certifying exact counts, especially via two-block/color/neutral footprints or compact transferable certificates. These are prompt facts from the task/K items, not anything returned by a model.

Raw stdout for each call is 894 bytes, two NDJSON lines: one `step_start` carrying a sessionID, then one `type:"error"` object with `error.type:"provider.free-limit"`, `status:429`, the free-limit message, and `retryAfterMs`. Raw stderr is zero bytes for every call. `work/` is empty. `file_hashes.txt` lists size and SHA-256 of every file except itself.

Raw stdout SHA-256:

| file | bytes | SHA-256 |
|---|---:|---|
| `muse.attempt1.raw.stdout.jsonl` | 894 | `f58a276014f7ee93f274a091051e05e4621058530ec7ddf7a488f532d2d44bad` |
| `deepseek.attempt1.raw.stdout.jsonl` | 894 | `4921e1f173550e2486146a447c869b1dbe26e18dfb17716d867021349a418dd0` |
| `muse.retry1.raw.stdout.jsonl` | 894 | `41068ea2a22b4fa37b20c192dff7135c45e0e56823b8fe19c1af840cfd9911fb` |
| `deepseek.retry1.raw.stdout.jsonl` | 894 | `0e70b77f2174bd0568df62b58f65dc31f578709c677bf2ea390b9cd485f53a24` |

All four `*.meta.json` files record the exact start/end, `timed_out=false`, `exit_code=1`, `stdout_bytes=894`, `stderr_bytes=0`, `raw_lines=2`, `text_events=0`, `answer_chars=0`, `answer_words=0`, and the single free-limit error message. All four answer files are zero bytes (SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`). Full hashes of all evidence files are in `file_hashes.txt`.

## What the models proposed

Nothing. Zero textual answer events were produced by any of the four calls, so there are no model claims, fallback ideas, or AI-generated research directions to quote, verify, or rank. No fabricated output is included.
