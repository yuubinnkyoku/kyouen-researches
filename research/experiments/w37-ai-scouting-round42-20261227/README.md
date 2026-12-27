# Round42 AI scouting (scratch, task-204)

Untracked scratch only. No tracked edits and no commits. Only this new directory `scratch/opencode-round42-ai/` was written. The only work was preparing the prompt, copying the tracked round17 runner verbatim, making the bounded model calls, and recording their evidence. No mathematics/search code was written or run here.

## Outcome

**No model produced any answer. Both providers refused all four calls (one initial call plus one retry per model) with HTTP 429 `provider.free-limit` / `FreeUsageLimitError`: "Free usage limit reached."** Each call exited with code 1 in 8.2-9.8 s, `timed_out=false`, zero text events, zero answer characters/words, two raw stdout lines (894 bytes), and zero-byte stderr. This is a provider rate-limit refusal, not the round41 `Transport: ETIMEDOUT` failure. The raw error objects carry `retryAfterMs` of about 64.4 minutes on the initial calls and 65.1-74.0 minutes on the retry calls.

There is therefore **no model answer and no AI-generated idea** to report. `muse.answer.md`, `deepseek.answer.md`, `muse.attempt1.answer.md`, `deepseek.attempt1.answer.md`, `muse.retry1.answer.md`, and `deepseek.retry1.answer.md` are all intentionally zero-byte faithful outputs. Nothing in this directory should be attributed to Muse or DeepSeek beyond the recorded errors.

| model tag | model | attempt | started (+09:00) | ended | wall s | exit | timeout | raw stdout lines / bytes | text events | answer | provider error |
|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---|
| muse | `opencode/muse-ember-1.1-free#max` | attempt1 | 2026-12-28T07:52:03.4545236+09:00 | 07:52:13.2309955 | 9.78 | 1 | false | 2 / 894 | 0 | 0 bytes | 429 free-limit, `retryAfterMs=3865000` |
| deepseek | `opencode/deepseek-v4.1-flash-free` | attempt1 | 2026-12-28T07:52:03.4503829+09:00 | 07:52:13.2178181 | 9.77 | 1 | false | 2 / 894 | 0 | 0 bytes | 429 free-limit, `retryAfterMs=3866000` |
| muse | `opencode/muse-ember-1.1-free#max` | retry1 | 2026-12-28T07:52:29.5777373+09:00 | 07:52:37.7961970 | 8.22 | 1 | false | 2 / 894 | 0 | 0 bytes | 429 free-limit, `retryAfterMs=3904000` |
| deepseek | `opencode/deepseek-v4.1-flash-free` | retry1 | 2026-12-28T07:52:29.5689957+09:00 | 07:52:37.7823365 | 8.21 | 1 | false | 2 / 894 | 0 | 0 bytes | 429 free-limit, `retryAfterMs=4441000` |

The two initial calls were launched together as separate managed background `pwsh` jobs with `-TimeoutSec 180`. Both returned HTTP 429 free-limit errors; because a rate limit with an explicit retry delay is plausibly transient, the single allowed retry per model was made: the two retry calls were launched together the same way. Both retries failed identically with HTTP 429 free-limit. The bounded retry policy was then exhausted; no third call was made. The reported retry delays (about 64-74 minutes) mean an immediate further retry would not have been useful within the task timebox.

## Transport and artifacts

`run_one.ps1` was copied verbatim into this scratch directory from tracked `research/experiments/w37-ai-scouting-round17-20261226/run_one.ps1`: 4,118 bytes, SHA-256 `d7437fc0b7f0022bea8696b529fc7262d5b31ab8fba95337eede45a0b1f14d0c` (hash matches source). It runs `opencode run --standalone --auto -m "<model>" --format json`, sends the UTF-8 prompt on stdin, kills at timeout, and extracts only textual `text` events.

Prompt `prompt.txt`: **2,109 chars, 283 whitespace words** (four model-output ideas requested within <=320 words), SHA-256 `a2b9dcd20295c7b568ee76c152585feaf726c49731673d1abae2f96964a21c94`. It states the verified round42 frontier from the task handoff: anchored-C4 completeness target 286 H-orbits / 37,296 raw completions (K3582), corrected prior-known baseline 104 orbits / 14,580 raw, lex-leader CNF 52,789 vars / 230,380 clauses with 286 canonical / 37,010 noncanonical candidates and bounded SAT giving no model/no UNSAT (K3584), the matching-pair data (24 demand-1 points, 12 pair-lines, perfect matching + 6 singletons each, known counts by k=0..4 and 148 distinct pair subsets), the active round42 lanes (pair-subset decomposition 4,096 vs 148, broader outside SAT portfolio/proof, exact counting/DPLL, DRAT a8), and repeated/rejected directions. It asks for genuinely new concrete mechanisms exploiting the pair matching, proof certificates, or symmetry to prove outside-known absence or find a witness. No fabricated references or computed results were supplied to the models.

File naming: canonical `muse.*` and `deepseek.*` metadata/raw/answer files are copies of the `retry1` outputs; `muse.retry1.*` and `deepseek.retry1.*` are the originals. Raw stdout for every attempt is 894 bytes, two NDJSON lines: one `step_start` carrying a sessionID, then one `type:"error"` object with `error.type:"provider.free-limit"`, `status:429`, the free-limit message, and `retryAfterMs`. Raw stderr is 0 bytes for all attempts. `work/` is empty. `file_hashes.txt` lists size and SHA-256 of every file except itself.

Raw stdout SHA-256:

| file | bytes | SHA-256 |
|---|---:|---|
| `muse.attempt1.raw.stdout.jsonl` | 894 | `80430c8dcb18b526784c91784a23855493b54df1ab6454b16d564a50762714b5` |
| `muse.retry1.raw.stdout.jsonl` = canonical `muse.raw.stdout.jsonl` | 894 | `1102c792cb1f60aa52fc9b5ca27aa0d5761a8e5ad1789b9917fce1cb0665c937` |
| `deepseek.attempt1.raw.stdout.jsonl` | 894 | `722c1f93554b0509d357c55a7c5ffcbd173586264a1e1f694f82df609a6f67e3` |
| `deepseek.retry1.raw.stdout.jsonl` = canonical `deepseek.raw.stdout.jsonl` | 894 | `e9028fce083ae3c8b8b7014a2b37ba2587c4af9d55abb09ad47a8fbc76724fb5` |

All six `*.meta.json` files record `timed_out=false`, `exit_code=1`, `stdout_bytes=894`, `stderr_bytes=0`, `raw_lines=2`, `text_events=0`, `answer_chars=0`, `answer_words=0`, and the single free-limit error message. Full hashes of the evidence files are in `file_hashes.txt`.

## What the models proposed

Nothing. Zero textual answer events were produced by any of the four calls, so there are no model claims to quote, verify, or rank. No fallback ideas are included here because the task calls for model scouting output only and nothing may be presented as fabricated model output.
