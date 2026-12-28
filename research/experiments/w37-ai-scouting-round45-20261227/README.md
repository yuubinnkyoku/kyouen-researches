# Round45 AI scouting retry (scratch, task-219)

Untracked scratch only. No tracked edits and no commits. Only this new directory `scratch/opencode-round45-ai/` (ignored by `.gitignore`'s `scratch/` rule) was written. Preexisting tracked modifications (19 `n11` `costchild-verdict-*.csv` files) were present at the start and still present unchanged at the end; they were not touched. No mathematics/search code was written or run here; the only computation was copying the tracked runner, writing the prompt, running four bounded model calls, parsing their error JSON/timestamps, and hashing files. All provider/error content below is raw output, not a mathematical result.

## Outcome

**Zero model answers. Both free providers refused both initial calls with HTTP 429 `provider.free-limit` / `FreeUsageLimitError`, then both single allowed retries at the nominal-reset window returned transport `ETIMEDOUT` with zero text events.** All four calls exited with code 1 in 10.36-11.98 s, `timed_out=false`, zero answer characters/words, and zero-byte stderr. `muse.attempt1.answer.md`, `deepseek.attempt1.answer.md`, `muse.retry1.answer.md`, and `deepseek.retry1.answer.md` are intentionally zero-byte faithful outputs. No model-generated idea, fallback suggestion, or math claim exists in this directory.

| tag | model | attempt | started (+09:00) | ended | wall s | exit | timeout | raw stdout lines / bytes | text events | answer | outcome |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---|
| `muse.attempt1` | `opencode/muse-ember-1.1-free#max` | initial | 2026-12-28T10:48:16.6590601+09:00 | 10:48:27.0179194 | 10.36 | 1 | false | 2 / 894 | 0 | 0 bytes | HTTP 429 free-limit, `retryAfterMs=4286000` |
| `deepseek.attempt1` | `opencode/deepseek-v4.1-flash-free` | initial | 2026-12-28T10:48:16.6788511+09:00 | 10:48:27.0493437 | 10.37 | 1 | false | 2 / 894 | 0 | 0 bytes | HTTP 429 free-limit, `retryAfterMs=4239000` |
| `deepseek.retry1` | `opencode/deepseek-v4.1-flash-free` | retry | 2026-12-28T10:56:09.0550996+09:00 | 10:56:19.6666349 | 10.61 | 1 | false | 1 / 178 | 0 | 0 bytes | transport `ETIMEDOUT` |
| `muse.retry1` | `opencode/muse-ember-1.1-free#max` | retry | 2026-12-28T10:56:14.9209573+09:00 | 10:56:26.9047422 | 11.98 | 1 | false | 1 / 178 | 0 | 0 bytes | transport `ETIMEDOUT` |

The two initial calls were launched as separate managed background jobs with the tracked runner's `-TimeoutSec 180`; they overlapped almost completely (both started ~10:48:16, both ended ~10:48:27). Both returned `provider.free-limit`, status 429, message `Free usage limit reached.` The fresh error timestamps were 10:48:26.414 for DeepSeek and 10:48:26.338 for Muse; adding their `retryAfterMs` values gives nominal reset projections of **11:59:05.414** (DeepSeek) and **11:59:52.338** (Muse), both far beyond the ~15 min timebox. Round44's older DeepSeek projection had been ~10:56:05. As authorized, each model got exactly one retry at the lead-indicated nominal-reset window (~10:56); the retries started 10:56:09 (DeepSeek) and 10:56:14 (Muse). Both retry raw outputs are a single `{"type":"error","timestamp":...,"sessionID":"","error":{"type":"unknown","message":"Transport: ETIMEDOUT: Unable to connect. Is the computer able to access the url?"}}` line (178 bytes, error timestamps 10:56:17.522 and 10:56:25.343). They were not HTTP 429 responses and carried no retry advice, so whether the free quota had reset is unknown. The retry policy was then exhausted; no third call was made and no output was fabricated.

## Prompt

`prompt.txt`: 2,325 characters including trailing newline (2,324 non-newline characters), 313 whitespace-delimited words, SHA-256 `e0d1dfc6cc2b3fc0e074c59b384fba181da91e40d9ac01248bfba32561579d3b`. It asked for <=4 ranked, genuinely NEW, concrete ideas in <=320 words to close the final two excluded pair-subset orbits and/or certify exact total counts, with exact object, first computation, certificate/proof value, pitfall/honest odds, separating exact claims from hypotheses. It carried the lead/K3591 frontier: anchored induced C4 `[0,7,329,16]`; residual 372 lines, choose 96; 37,296 known completions = 286 H-orbits (|H|=144), T>=37,296; 372 = 216 neutral + 144 singleton + 12 pair-lines, pair-lines perfect-matching the 24 demand-1 points as a partial spread, 4096 pair subsets in 112 H-orbits; known census only 8 orbits (148 subsets, k=0..4) with counts k0 15552, k1 12x1344, k2 36x80+6x132+12x72, k3 72x14, k4 9x8, k>=5 predicted zero; 104 excluded orbits, weight 3948; 77 externally DRAT-verified UNSAT (all k>=6 + ten k5), 102/104 CP-SAT-reported INFEASIBLE (97.872%, weight 3864/3948); remaining only idx3 (k2, rep mask5, pairs 0,2, orbit 12, weight 12) and idx15 (k3, rep mask69, pairs 0,2,6, orbit 72, weight 72); no outside model known; fixed-P exact totals open because internal known-block counts idx57=8 (2 blocks x4), idx16=14 (14x1), idx18=14 (14x1) are DRAT-exact but no-new-block exclusion is unproved, overall T unknown. It listed active round45 lanes (extended multi-seed CP-SAT on idx3/idx15; longer DRAT for k5/k4; long UNSAT proof of no-new-block for idx57/16/18; aggregate cuts/structural closure) as do-not-repeat, and repeated/dead directions (generic local search/tabu, plain CP-SAT/MILP reruns, generic SharpSAT-TD/DPLL, LP, corrected-XOR CP-SAT, CP-SAT internal DRAT, naive lex/preblocking, generic clause-learning/restart tweaks, Muse round44 ball-projection, pseudo-Boolean VeriPB, cube-and-conquer DRAT, frontier plug-DP). These are prompt facts from the task/K items, not model output.

## What the models proposed

Nothing. Zero textual answer events were produced by any of the four calls, so there are no model ideas, claims, fallback directions, or references to quote, verify, or rank. `work/` is empty; no files were created there.

## Transport and artifacts

`run_one.ps1` was copied verbatim from tracked `research/experiments/w37-ai-scouting-round17-20261226/run_one.ps1`: 4,118 bytes, SHA-256 `d7437fc0b7f0022bea8696b529fc7262d5b31ab8fba95337eede45a0b1f14d0c` (matches source). It runs `opencode run --standalone --auto -m "<model>" --format json`, sends the UTF-8 prompt on stdin, kills at timeout, and extracts only textual `text` events; never reasoning/tool data. `file_hashes.txt` lists size and SHA-256 of every file in this directory except itself (README is included).

Raw stdout SHA-256:

| file | bytes | SHA-256 |
|---|---:|---|
| `muse.attempt1.raw.stdout.jsonl` | 894 | `a675f765a2f1729dcd5c87be6c0c78523ba5b7f9d62f939a0cb3258eef17dee3` |
| `deepseek.attempt1.raw.stdout.jsonl` | 894 | `b27fecd6d614a737b2d496536c43cc49ead49f1f89d19ab4b28805df9dffeea4` |
| `deepseek.retry1.raw.stdout.jsonl` | 178 | `26a373c8b751fbaad156f947b8166ccda56702ec90d3b0d486611e0a6a8e351a` |
| `muse.retry1.raw.stdout.jsonl` | 178 | `a27c6bd4dbbbf1378278655c72fa55e765788c92f2df1cb3267ede67b4e52db2` |

The four stderr files and all four answer files are zero bytes (SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`). Metadata files, `prompt.txt`, `run_one.ps1`, and this README have their sizes and hashes in `file_hashes.txt`.

## Bottom line

Round45 AI scouting retry yielded **zero model answers**: two initial HTTP 429 free-limit refusals and two transport `ETIMEDOUT` failures on the single authorized retry per model. There are no AI-generated ideas to assess and no mathematical claim is established by this task. Only the raw provider errors, metadata, prompt, runner copy, and this honest record exist.
