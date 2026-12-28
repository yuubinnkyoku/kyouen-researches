# Round49 AI scouting (scratch, task-239)

Untracked scratch only. No tracked edits and no commits. The only directory written by this task is this new `scratch/opencode-round49-ai/` (ignored by `.gitignore`'s `scratch/` rule). Preexisting tracked worktree changes were present at the start and were not touched. No mathematical/search code was written or run here; the only computation was copying the tracked round17 runner verbatim, writing the prompt, running two bounded model calls, parsing their raw error JSON/timestamps and nominal-reset arithmetic, and hashing files. All provider/error content below is raw output, not a mathematical result.

## Outcome

**Zero model answers. Both initial calls, made after the Round48 projected reset windows (Muse ~15:05:49, DeepSeek ~15:13:22), failed with explicit HTTP 429 `provider.free-limit` / `FreeUsageLimitError` ("Free usage limit reached").** Each call exited with code 1 in ~11.5 s, `timed_out=false`, zero text events, zero answer characters/words, and zero-byte stderr. `muse.attempt1.answer.md` and `deepseek.attempt1.answer.md` are intentionally zero-byte faithful outputs. No model-generated idea, fallback suggestion, or math claim exists in this directory.

| tag | model | attempt | started (+09:00) | ended (+09:00) | wall s | exit | timeout | raw stdout lines / bytes | text events | answer | outcome |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---|
| `muse.attempt1` | `opencode/muse-ember-1.1-free#max` | initial | 2026-12-28T15:21:19.7674574+09:00 | 15:21:31.2447864+09:00 | 11.48 | 1 | false | 2 / 894 | 0 | 0 bytes | HTTP 429 `provider.free-limit`, `retryAfterMs=4324000` |
| `deepseek.attempt1` | `opencode/deepseek-v4.1-flash-free` | initial | 2026-12-28T15:21:19.7941614+09:00 | 15:21:31.3344507+09:00 | 11.54 | 1 | false | 2 / 894 | 0 | 0 bytes | HTTP 429 `provider.free-limit`, `retryAfterMs=3871000` |

The two initial calls were launched as separate managed background jobs with the tracked runner's `-TimeoutSec 180`; they overlapped almost completely (started 15:21:19.767 / 15:21:19.794, ended 15:21:31.245 / 15:21:31.334). Each raw stdout is exactly one `step_start` line followed by one `error` line. Both returned `provider.free-limit`, status 429, message `Free usage limit reached.`. The raw top-level error timestamps are 15:21:30.476 (Muse) and 15:21:30.590 (DeepSeek). Adding each fresh `retryAfterMs` gives nominal reset projections of **16:33:34.476** (Muse; 72.067 min wait) and **16:26:01.590** (DeepSeek; 64.517 min wait), both far beyond the ~15-minute reply window (~15:33-15:36).

Round49 passed the previously projected reset windows from Round48, yet the gateway still refused both with a fresh backoff. An HTTP 429 quota refusal is not a transient transport failure, and the newly projected nominal resets were future times unreachable inside the timebox. Under the rule "Retry once only transient; explicit quota429 future no retry", no retry was justified or made. No third call was made and no DeepSeek/Muse output was fabricated. Round48 at 14:03:56 and Round49 at 15:21:19 both received fast explicit refusals: the free-limit state persists at 15:21 JST; whether quota becomes usable at ~16:26-16:34 is unknown and is reportable workload, not a claimed answer.

## Prompt

`prompt.txt`: 3,399 characters including trailing newline, 446 whitespace-delimited words by PowerShell, SHA-256 `dd9be8d8aa14b2fe7c3c17c5d8541bbe89ceacb183df38bdab561419e0dcbeca`. It requested <=4 ranked, genuinely NEW, concrete ideas in <=320 answer words to close the remaining fixed-MM subcases or idx3/idx15, or certify exact counts/totals, each with exact object, first computation, certificate/proof value, pitfall and honest odds, separating exact claims from hypotheses. The prompt itself is longer than 320 words (446); the answer cap requested of the models is 320 words.

It carried the lead-supplied round49 frontier from task-239 plus the tracked K3613/Round48 results:

- Anchored induced C4 [0,7,329,16]; residual 372 lines, choose 96; known completions 37,296 raw anchored masks = 286 H-orbits (|H|=144), all satisfy tracked residual CNF; T>=37,296, global T unknown. Matching-pair decomposition 372 = 216 neutral + 144 singleton + 12 pair-lines; choosing k leaves 24-k D1 lines and 72+k neutral lines; 4096 pair subsets form 112 H-orbits with known census only 8 orbits (148 subsets, k=0..4): counts k0 15552; k1 12x1344; k2 36x80+6x132+12x72; k3 72x14; k4 9x8. Excluded 104 orbits weight 3948.
- External machine-checked DRAT UNSAT 84/104 orbits, weight 3302/3948=83.637% (all k>=6 = 67 orbits, plus all k5 17/17); remaining external-unproved 20 orbits, all k<=4, weight 646. CP-SAT-reported INFEASIBLE 102/104, weight 3864/3948=97.872% (not all independently proof-audited; CP-SAT-only 18 = k3 idx5,6,8,14 + all 14 k4). Only remaining CP-SAT-unclosed: idx3 (k2, rep mask5, pairs 0,2, orbit size 12, weight 12) and idx15 (k3, rep mask69, pairs 0,2,6, orbit size 72, weight 72); no outside model known.
- Round48 update: idx57 fixed-P total count=8 remains fully machine-certified (whole no-new-block CNF 372 vars, 20,734 clauses UNSAT, raw DRAT verified). Six refined degree-8 component identities were validated on all 37,296 masks x6=223,776 evaluations, zero failures; pure aggregate relaxation remains feasible/OPTIMAL for all 23 parity-allowed fixed-MM values, so remaining hardness is finer/local integrality. Actual CP-SAT enh2+r47new runs on the remaining nine fixed-MM cases (idx3 MM[4,6,8,10,12,14]; idx15 MM[7,9,13]) were all UNKNOWN at 900s; cumulative fixed-MM 14/23 INFEASIBLE, 9/23 UNKNOWN. Direct CaDiCaL195/300 on idx3/idx15 (6 workers) all timed out at 2400s, no SAT/UNSAT or proof. Whole no-new-block idx16/idx18 CaDiCaL (4 workers) were externally stopped at 3096s with no result/proof; idx16/idx18 totals and global T unresolved.
- Round49 active lanes marked do-not-merely-rename/repeat: longer CaDiCaL seeds/alternate SAT direct on final idx3/idx15; longer no-new-block idx16/idx18 with external watchdog; integrating refined cuts into actual CP-SAT for the remaining nine; idx3 structural contradiction. Already tested/dead/repeated listed: generic local search/tabu; plain CP-SAT/MILP reruns; generic SharpSAT-TD/DPLL; LP; corrected-XOR CP-SAT; CP-SAT internal DRAT (invalid against tracked CNF); naive lex/preblocking; generic clause-learning/restart tweaks; ball-projection UNSAT; pseudo-Boolean VeriPB; cube-and-conquer DRAT; frontier plug-DP; extra single-seed CP-SAT variants; short r47new-cut tests; direct or whole-formula longer runs alone. Wanted: genuinely new transferable compact checkable UNSAT certificates or structural/combinatorial infeasibility proofs, or decomposition/exact-count methods that could certify idx16/18 totals and T.

These are prompt facts from the task/K items, not model output.

## What the models proposed

Nothing. Zero textual answer events were produced by either call, so there are no model ideas, claims, fallback directions, or references to quote, verify, or rank. `work/` is empty; no files were created there. The frontier, active lanes, and unresolved cases are unchanged by this task.

## Transport and artifacts

`run_one.ps1` was copied verbatim from tracked `research/experiments/w37-ai-scouting-round17-20261226/run_one.ps1`: 4,118 bytes, SHA-256 `d7437fc0b7f0022bea8696b529fc7262d5b31ab8fba95337eede45a0b1f14d0c` (matches source). It runs `opencode run --standalone --auto -m "<model>" --format json`, sends the UTF-8 prompt on stdin, kills at timeout, and extracts only textual `text` events; never reasoning/tool data. `file_hashes.txt` lists size and SHA-256 of every file in this directory except itself (README is included).

Raw stdout SHA-256:

| file | bytes | SHA-256 |
|---|---:|---|
| `muse.attempt1.raw.stdout.jsonl` | 894 | `2935e942c9dea5ff74ca8e483295470ef9e4d5aee69eeb9d861dc6cf4f558a04` |
| `deepseek.attempt1.raw.stdout.jsonl` | 894 | `5bdadcfcdc078b8f824f874f1d93261ea7210b7fa4239599cbe8681b08293316` |

The two stderr files and both answer files are zero bytes (SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`). Metadata files, `prompt.txt`, `run_one.ps1`, and this README have their sizes and hashes in `file_hashes.txt`.

Raw error objects (each raw stdout is one `step_start` line followed by one `error` line):

- `muse.attempt1.raw.stdout.jsonl`: `"error":{"type":"provider.free-limit","message":"Free usage limit reached. Connect a provider or subscribe to OpenCode Go to keep going, or switch models.","status":429,...,"retryAfterMs":4324000}`; top-level error timestamp `1798438890476` = 2026-12-28T15:21:30.476+09:00; nominal reset 16:33:34.476+09:00. Its raw `response.body` is `{"type":"error","error":{"type":"FreeUsageLimitError","message":"Free usage limit reached. Free models work in OpenCode (https://opencode.ai); subscribe to OpenCode Go to keep going: https://opencode.ai/go?utm_source=gateway&utm_medium=refusal&utm_campaign=free-limit"}}`.
- `deepseek.attempt1.raw.stdout.jsonl`: `"error":{"type":"provider.free-limit","message":"Free usage limit reached. Connect a provider or subscribe to OpenCode Go to keep going, or switch models.","status":429,...,"retryAfterMs":3871000}`; top-level error timestamp `1798438890590` = 2026-12-28T15:21:30.590+09:00; nominal reset 16:26:01.590+09:00. Its raw `response.body` is the same `FreeUsageLimitError` JSON as Muse's.
- The only `sessionID`/snapshot values present are opaque provider session identifiers and a snapshot hash in the raw `step_start` lines; they are not model content.

## Bottom line

Round49 AI scouting yielded **zero model answers**: both single initial calls, launched at 15:21:19 after the Round48 projected reset windows had passed, returned explicit HTTP 429 free-limit refusals in ~11.5 s, with fresh nominal resets of 16:33:34 (Muse) and 16:26:02 (DeepSeek), far outside the ~15-minute reply deadline. No retry was justified under the transient/future-quota rule and none was made. There are no AI-generated ideas to assess and no mathematical claim is established by this task. Only raw provider errors, metadata, zero-byte answers/stderr, prompt, verbatim tracked-runner copy, this honest record, and hashes exist.
