# Round47 AI scouting retry (scratch, task-229)

Untracked scratch only. No tracked edits and no commits. Only this new directory `scratch/opencode-round47-ai/` (ignored by `.gitignore`'s `scratch/` rule) was written. Preexisting tracked modifications (19 `n11` `costchild-verdict-*.csv` files) were present at the start and unchanged at the end (same 19 `M` entries, no other tracked status entries); they were not touched. No mathematics/search code was written or run here; the only computation was copying the tracked round17 runner verbatim, writing the prompt, running two bounded model calls, parsing their raw error JSON/timestamps and nominal-reset arithmetic, and hashing files. All provider/error content below is raw output, not a mathematical result.

## Outcome

**Zero model answers. Both initial calls failed with explicit HTTP 429 `provider.free-limit` / `FreeUsageLimitError` ("Free usage limit reached").** Each call exited with code 1 in 8.8 s, `timed_out=false`, zero text events, zero answer characters/words, and zero-byte stderr. `muse.attempt1.answer.md` and `deepseek.attempt1.answer.md` are intentionally zero-byte faithful outputs. No model-generated idea, fallback suggestion, or math claim exists in this directory.

| tag | model | attempt | started (+09:00) | ended | wall s | exit | timeout | raw stdout lines / bytes | text events | answer | outcome |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---|
| `muse.attempt1` | `opencode/muse-ember-1.1-free#max` | initial | 2026-12-28T12:47:09.1204787+09:00 | 12:47:17.9538247 | 8.83 | 1 | false | 2 / 894 | 0 | 0 bytes | HTTP 429 `provider.free-limit`, `retryAfterMs=4320000` |
| `deepseek.attempt1` | `opencode/deepseek-v4.1-flash-free` | initial | 2026-12-28T12:47:09.1685468+09:00 | 12:47:17.9635518+09:00 | 8.80 | 1 | false | 2 / 894 | 0 | 0 bytes | HTTP 429 `provider.free-limit`, `retryAfterMs=4253000` |

The two initial calls were launched as separate managed background jobs with the tracked runner's `-TimeoutSec 180`; they overlapped almost completely (started ~12:47:09.12 / 12:47:09.17, both ended ~12:47:17.95). Both returned `provider.free-limit`, status 429, message `Free usage limit reached.` The raw error timestamps are 12:47:17.242 (Muse) and 12:47:17.208 (DeepSeek). Adding each `retryAfterMs` gives nominal reset projections of **13:59:17.242** (Muse) and **13:58:10.208** (DeepSeek), roughly 71 minutes after the failure and far beyond the task's ~15-minute reply window (~13:00). An HTTP 429 quota refusal is not a transient transport failure, and the nominal reset was not reachable inside the timebox, so the one permitted retry condition (transient error or nominal reset) was **not** met and no retry was made. No third call was made and no DeepSeek/Muse output was fabricated. Whether the free quota will reset/service will be reachable at ~13:58-13:59 is unknown; that is reportable workload, not a claimed answer.

Round46 (12:00) had transport-layer failures (`ETIMEDOUT`/`EACCES`). In this Round47 attempt the provider responded quickly with an explicit quota refusal rather than a transport error, so the earlier transport failure no longer masks the account/gateway limit at this time.

## Prompt

`prompt.txt`: 3,229 characters including trailing newline, 418 whitespace-delimited words by PowerShell, SHA-256 `8638a716a2809f8a8e71db8a01546d8bd97491149449d94ea0621d1fcb94738e`. It requested <=4 ranked, genuinely NEW, concrete ideas in <=320 answer words to close the remaining 15 fixed-MM subcases, finish proofs/counts, or certify exact totals, each with exact object, first computation, certificate/proof value, pitfall and honest odds, separating exact claims from hypotheses. The prompt itself is longer than 320 words (418), but the answer cap requested of the models was 320 words.

It carried the lead-supplied round47 frontier from task-229 and K3600: K3600 external machine-checked DRAT UNSAT 84/104 excluded orbits, weight 3302/3948=83.637% (all k>=6 67 orbits plus all k5 17/17); CP-SAT-reported INFEASIBLE 102/104, weight 3864/3948=97.872% (not all proof-audited; CP-SAT-only 18 = k3 idx5,6,8,14 + all 14 k4); only remaining unclosed idx3 (k2, rep mask5, pairs 0,2, orbit12, weight12) and idx15 (k3, rep mask69, pairs 0,2,6, orbit72, weight72); external-unproved 20 orbits all k<=4, weight646. Fixed-MM split: idx3 MM in {0,2,...,22} (12 cases), idx15 MM in {1,3,...,21} (11 cases); enhanced-cut CP-SAT at 120 s/case reported INFEASIBLE for 8/23 (idx3 MM0,18,20,22; idx15 MM1,17,19,21), 15 UNKNOWN (idx3 MM2,4,6,8,10,12,14,16; idx15 MM3,5,7,9,11,13,15); not a whole-target UNSAT proof. Fixed-P exact totals open: internal known-block counts idx57=8, idx16=14, idx18=14 are DRAT-exact; idx57 whole no-new-block formula MapleChrono UNSAT (912.581 s) is solver-reported without whole DRAT, so conditional fixed-P count 8; idx16/18 unresolved; global T unknown, T>=37,296. It listed the active lanes (longer enhanced-cut CP-SAT on the remaining 15 fixed-MM cases; external k4 DRAT attempts idx20/21/32; dedicated whole-formula no-new-block proof attempts idx57/16/18) as do-not-merely-rename/repeat, and already-tested/dead/repeated directions as in the prompt. These are prompt facts from the task/K items, not model output.

## What the models proposed

Nothing. Zero textual answer events were produced by either call, so there are no model ideas, claims, fallback directions, or references to quote, verify, or rank. `work/` is empty; no files were created there. The frontier, active lanes, and unresolved cases are unchanged by this task.

## Transport and artifacts

`run_one.ps1` was copied verbatim from tracked `research/experiments/w37-ai-scouting-round17-20261226/run_one.ps1`: 4,118 bytes, SHA-256 `d7437fc0b7f0022bea8696b529fc7262d5b31ab8fba95337eede45a0b1f14d0c` (matches source). It runs `opencode run --standalone --auto -m "<model>" --format json`, sends the UTF-8 prompt on stdin, kills at timeout, and extracts only textual `text` events; never reasoning/tool data. `file_hashes.txt` lists size and SHA-256 of every file in this directory except itself (README is included).

Raw stdout SHA-256:

| file | bytes | SHA-256 |
|---|---:|---|
| `muse.attempt1.raw.stdout.jsonl` | 894 | `2eb0284619db66777176b71728ab2686153b81e8db35c052e22b90f792848613` |
| `deepseek.attempt1.raw.stdout.jsonl` | 894 | `101bbddef25d61e078d745968fd203444b3bafa1c5529299e7ba9c8311552c37` |

The two stderr files and both answer files are zero bytes (SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`). Metadata files, `prompt.txt`, and `run_one.ps1` have their sizes and hashes in `file_hashes.txt`.

Raw error objects (each raw stdout is one `step_start` line followed by one `error` line):

- `muse.attempt1.raw.stdout.jsonl`: `"error":{"type":"provider.free-limit","message":"Free usage limit reached. Connect a provider or subscribe to OpenCode Go to keep going, or switch models.","status":429,...,"retryAfterMs":4320000}`; error timestamp `1798429637242` = 2026-12-28T12:47:17.242+09:00; nominal reset 13:59:17.242+09:00.
- `deepseek.attempt1.raw.stdout.jsonl`: `"error":{"type":"provider.free-limit","message":"Free usage limit reached. Connect a provider or subscribe to OpenCode Go to keep going, or switch models.","status":429,...,"retryAfterMs":4253000}`; error timestamp `1798429637208` = 2026-12-28T12:47:17.208+09:00; nominal reset 13:58:10.208+09:00.

## Bottom line

Round47 AI scouting retry yielded **zero model answers**: both initial calls returned explicit HTTP 429 free-limit refusals in under 9 s, with nominal resets ~71 minutes later (13:58-13:59), outside the ~15-minute reply deadline. No retry was justified under the transient/nominal-reset rule and none was made. There are no AI-generated ideas to assess and no mathematical claim is established by this task. Only raw provider errors, metadata, prompt, verbatim tracked-runner copy, this honest record, and hashes exist.
