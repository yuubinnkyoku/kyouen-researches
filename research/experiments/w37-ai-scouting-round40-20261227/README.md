# Round40 AI scouting (scratch, task-194)

Untracked scratch only. No tracked edits and no commits were made. The only work was preparing the prompt, copying the tracked runner, and making the two model calls (one initial call plus one retry per model). No mathematics/search code was written or run here.

## Outcome

**Both models were refused by the provider on both attempts with HTTP 429 `FreeUsageLimitError`: "Free usage limit reached."** Each call died in about 8.3-8.7 s with exit code 1, `timed_out=false`, zero text events, zero answer characters/words, and zero-byte stderr. There is therefore **no model answer and no AI-generated idea** to report. `muse.answer.md`, `deepseek.answer.md`, and all `*.attempt1.*` / `*.retry1.*` answer copies are intentionally zero-byte faithful outputs.

| model tag | model | attempt | started (+09:00) | ended | wall s | exit | timeout | text events | answer | provider error |
|---|---|---|---:|---:|---:|---:|---|---:|---:|---|
| muse | `opencode/muse-ember-1.1-free#max` | attempt1 | 05:57:02.4077019 | 05:57:11.0395869 | 8.63 | 1 | false | 0 | 0 bytes | 429 free-limit, `retryAfterMs=4279000` |
| muse | `opencode/muse-ember-1.1-free#max` | retry1 | 05:57:27.8186176 | 05:57:36.1365932 | 8.32 | 1 | false | 0 | 0 bytes | 429 free-limit, `retryAfterMs=4066000` |
| deepseek | `opencode/deepseek-v4.1-flash-free` | attempt1 | 05:57:02.3834306 | 05:57:11.0436180 | 8.66 | 1 | false | 0 | 0 bytes | 429 free-limit, `retryAfterMs=4162000` |
| deepseek | `opencode/deepseek-v4.1-flash-free` | retry1 | 05:57:29.2151683 | 05:57:37.4873380 | 8.27 | 1 | false | 0 | 0 bytes | 429 free-limit, `retryAfterMs=3610000` |

No third call was made. The `retryAfterMs` values are roughly 60-71 minutes, so an immediate further retry would not have been useful within the task timebox.

## Transport and artifacts

`run_one.ps1` was copied verbatim into this scratch directory from tracked `research/experiments/w37-ai-scouting-round17-20261226/run_one.ps1`: 4,118 bytes, SHA-256 `d7437fc0b7f0022bea8696b529fc7262d5b31ab8fba95337eede45a0b1f14d0c` (hash matches source). It runs `opencode run --standalone --auto -m "<model>" --format json`, sends the UTF-8 prompt on stdin, kills at timeout, and extracts only textual `text` events. Both initial calls were launched together as separate managed background pwsh jobs with `-TimeoutSec 240`; both retries were launched together the same way with `-TimeoutSec 240`.

Prompt `prompt.txt`: **2,402 chars, 327 whitespace words**, SHA-256 `dcc76f978cef44484fe2191dfe956b4d0128a82e53127588faaf09c08b747fe5`. It states the verified round40 frontier (K3578 no C4-free cover / sole fixed-C4-anchored completeness target 37296; K3576 explicit H order144 nonfree action, orbit data, 118 baseline completions in 87 H-orbits / 12132 raw completions; active CDCL/CP-SAT/H-canonical/#DPLL lanes), lists already-suggested dead/repeated directions, and asks for <=4 ranked genuinely new concrete ideas about nonfree-H symmetry breaking, exact counting/DPLL, structural identities, or SAT all-solutions tricks.

File naming: canonical `muse.*` / `deepseek.*` are the **retry** outputs; `*.retry1.*` are identical copies of those retry outputs; `*.attempt1.*` are the preserved first attempts. Raw stdout for every attempt is 894 bytes, 2 NDJSON lines: one `step_start`, then one `type:"error"` object with `provider.free-limit`, status 429 and the free-limit message. Raw stderr is 0 bytes for all attempts. `work/` is empty.

Raw stdout SHA-256 (first 12 hex shown in table, full hashes in `file_hashes.txt`):

| file | bytes | SHA-256 prefix |
|---|---:|---|
| `muse.attempt1.raw.stdout.jsonl` | 894 | `7f1f8e334490` |
| `muse.raw.stdout.jsonl` = `muse.retry1.raw.stdout.jsonl` | 894 | `26d3288d3af7` |
| `deepseek.attempt1.raw.stdout.jsonl` | 894 | `9b1bf993e031` |
| `deepseek.raw.stdout.jsonl` = `deepseek.retry1.raw.stdout.jsonl` | 894 | `4d1a12a8066f` |

All six `*.meta.json` files record `timed_out=false`, `exit_code=1`, `stdout_bytes=894`, `stderr_bytes=0`, `raw_lines=2`, `text_events=0`, `answer_chars=0`, `answer_words=0`, and the single free-limit error. Full hashes are in `file_hashes.txt`.

## What the models proposed

Nothing. Zero textual answer events were produced by any of the four calls, so there are no model claims to quote, verify, or rank. Any parent-facing ideas must come from elsewhere.

## Scout fallback ideas (NOT model output; own reasoning, unverified, nothing computed)

If useful while the AI lane is unavailable, two concrete ideas I would test first:

1. **Incremental orbit-blocking ALLSAT with the known 87 H-orbits pre-blocked.** Every anchored completion has exactly 96 selected lines among the 372 residual candidates. For each known baseline completion `x`, add one blocking clause `∨_{l∈h(x)} ¬z_l` for every distinct `h·x`, `h∈H` (reusing `Hcand_144x372`). Since all residual selections have size 96, containing `h(x)` forces equality to `h(x)`. Then run incremental CDCL/CP-SAT: each new model `x` is handled by blocking its whole H-orbit, not just `x`. UNSAT means every remaining H-orbit was enumerated exactly once; compute each orbit size `144/|Stab_H(x)|`, sum for the labelled count, and compare with 37,296. This handles the nonfree H action automatically, needs only one model per orbit instead of 37,296 models, and the final UNSAT plus orbit blocks is an auditable exhaustion certificate. First computation: dedupe the 118 baseline masks into their 87 orbits, emit blocks, count remaining orbits. Pitfall: model-finding may still be hard; pre-blocking known orbits at least avoids re-finding them.

2. **Burnside/cross-check via quotient counts of fixed subgroups.** For each nonidentity conjugacy-class representative `h∈H`, count anchored completions fixed by `h` using the residual CNF plus equality constraints `z_l = z_{h(l)}` (cycles collapse variables; many `h` likely have zero fixed completions). Orbit-blocking gives `O`; the fixed counts plus `N = 144·O − Σ_{h≠1}|Fix(h)|` give an independent check of `N=37,296`, and any mismatch localizes an outside orbit or an enumeration error. First computation: classify the 144 H elements by cycle type on the 372 residual candidates. This supplements, rather than replaces, the hard count.

I did not execute either idea; they are offered only as concrete starting points and must not be attributed to Muse or DeepSeek.
