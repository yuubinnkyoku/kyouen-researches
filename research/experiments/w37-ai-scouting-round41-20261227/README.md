# Round41 AI scouting (scratch, task-199)

Untracked scratch only. No tracked edits and no commits. Only this new directory `scratch/opencode-round41-ai/` was written. The only work was preparing the prompt, copying the tracked round17 runner verbatim, making the bounded model calls, and recording their evidence. No mathematics/search code was written or run here.

## Outcome

**No model produced any answer. Both providers failed all four calls (one initial call plus one retry per model) at the transport layer with `Transport: ETIMEDOUT: Unable to connect. Is the computer able to access the url?`.** No HTTP status (429 or otherwise) was observed in round41; unlike round40 there is no `provider.free-limit` / `retryAfterMs` payload here. Each call exited with code 1 in 8.0-9.7 s, `timed_out=false`, zero text events, zero answer characters/words, one raw stdout line (178 bytes), and zero-byte stderr. The general site `https://opencode.ai` answered HTTP 200 to a separate read-only probe at 06:54:30 +09:00, but the CLI transport still failed both before and after that probe. The underlying endpoint/network cause was not established further, and no additional provider calls were made.

There is therefore **no model answer and no AI-generated idea** to report. `muse.answer.md`, `deepseek.answer.md`, `muse.attempt1.answer.md`, `deepseek.attempt1.answer.md`, `muse.retry1.answer.md`, and `deepseek.retry1.answer.md` are all intentionally zero-byte faithful outputs. Nothing in this directory should be attributed to Muse or DeepSeek beyond the recorded errors.

| model tag | model | attempt | started (+09:00) | ended | wall s | exit | timeout | raw stdout lines / bytes | text events | answer | error |
|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---|
| muse | `opencode/muse-ember-1.1-free#max` | attempt1 | 2026-12-28T06:52:14.5100493+09:00 | 06:52:22.5246217 | 8.01 | 1 | false | 1 / 178 | 0 | 0 bytes | `Transport: ETIMEDOUT: Unable to connect. Is the computer able to access the url?` |
| deepseek | `opencode/deepseek-v4.1-flash-free` | attempt1 | 2026-12-28T06:52:14.0851162+09:00 | 06:52:23.1829723 | 9.10 | 1 | false | 1 / 178 | 0 | 0 bytes | `Transport: ETIMEDOUT: Unable to connect. Is the computer able to access the url?` |
| muse | `opencode/muse-ember-1.1-free#max` | retry1 | 2026-12-28T06:53:06.9613906+09:00 | 06:53:16.6746586 | 9.71 | 1 | false | 1 / 178 | 0 | 0 bytes | `Transport: ETIMEDOUT: Unable to connect. Is the computer able to access the url?` |
| deepseek | `opencode/deepseek-v4.1-flash-free` | retry1 | 2026-12-28T06:53:06.5957025+09:00 | 06:53:15.6073052 | 9.01 | 1 | false | 1 / 178 | 0 | 0 bytes | `Transport: ETIMEDOUT: Unable to connect. Is the computer able to access the url?` |

The two initial calls were launched together as separate managed background `pwsh` jobs with `-TimeoutSec 180`, followed by the two retry calls launched together the same way. After the first pair failed at transport, I waited ~43 s, confirmed `https://opencode.ai` was reachable from PowerShell (HTTP 200), and used the single allowed transient retry per model. Both retries failed identically at the transport layer, so the bounded retry policy was exhausted; no third call was made.

## Transport and artifacts

`run_one.ps1` was copied verbatim into this scratch directory from tracked `research/experiments/w37-ai-scouting-round17-20261226/run_one.ps1`: 4,118 bytes, SHA-256 `d7437fc0b7f0022bea8696b529fc7262d5b31ab8fba95337eede45a0b1f14d0c` (hash matches source). It runs `opencode run --standalone --auto -m "<model>" --format json`, sends the UTF-8 prompt on stdin, kills at timeout, and extracts only textual `text` events.

Prompt `prompt.txt`: **2,412 chars, 319 whitespace words** (answer requested <=4 ranked ideas within <=320 words), SHA-256 `becb754056ff1f76e7309e3380da3450e634b2931e63e0714a3d1f4251d43c2a`. It records the round41 frontier (K3578 no C4-free cover / single anchored-C4 completeness target 37,296; K3576 nonfree H order144; K3581 orbit-blocking ALLSAT 91 distinct H-orbits / 12,708 raw known = 34.073%, orbit4 stall >1,500 s and >1M conflicts; CP-SAT fleet 24 unique/~7,770 s and multiworker repeats unsound), names the active round41 lanes (parallel multi-seed shared orbit-blocking portfolio, symmetry-breaking lex CNF, known-orbit constructive generation, DRAT a9), lists repeated/rejected directions, and asks for genuinely new algorithmic mechanisms to escape the stall or obtain an exact count/certificate. No fabricated references or computed results were supplied to the models.

File naming: canonical `muse.*` and `deepseek.*` metadata are copies of the `retry1` outputs; canonical zero-byte answer files are copies of the retry1 zero-byte answers. Raw stdout for every attempt is 178 bytes, one NDJSON line: a single `type:"error"` object with `error.type:"unknown"` and the transport ETIMEDOUT message; there is no `step_start` and no sessionID. Raw stderr is 0 bytes for all attempts. `work/` is empty. `network_probe.txt` records the separate HTTP 200 probes of `https://opencode.ai` (not a model call).

Raw stdout SHA-256:

| file | bytes | SHA-256 |
|---|---:|---|
| `muse.attempt1.raw.stdout.jsonl` | 178 | `a4cfcdc1a494649122571aa9aa9e9ec4d1060e03d54342391b00290bf9853e2c` |
| `deepseek.attempt1.raw.stdout.jsonl` | 178 | `5c09731ef73588d7232721085cdcadece9a9590c75264447afe80200b85c18a4` |
| `muse.retry1.raw.stdout.jsonl` = canonical `muse.raw.stdout.jsonl` copy | 178 | `29ee08b71e7672bafedf8a3a8553efcbd9819d3c61f38a361f291e1bb5cc45f7` |
| `deepseek.retry1.raw.stdout.jsonl` = canonical `deepseek.raw.stdout.jsonl` copy | 178 | `c95a1b11c780eac878eb29f058615957c78f0a0c6359c642956225e45f2f5a47` |

All six `*.meta.json` files record `timed_out=false`, `exit_code=1`, `stdout_bytes=178`, `stderr_bytes=0`, `raw_lines=1`, `text_events=0`, `answer_chars=0`, `answer_words=0`, and the single transport error. Full hashes of the evidence files are in `file_hashes.txt`.

## What the models proposed

Nothing. Zero textual answer events were produced by any of the four calls, so there are no model claims to quote, verify, or rank. No fallback ideas are included here because the task calls for model scouting output only and nothing may be presented as fabricated model output.
