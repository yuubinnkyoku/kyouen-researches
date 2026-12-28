# Round51 AI scouting (scratch, task-250)

Untracked scratch only. No tracked edits and no commits. The only directory written by this task is this new `scratch/opencode-round51-ai/` (ignored by `.gitignore`'s `scratch/` rule). At start HEAD was `37bba6c912` on `main`; 19 preexisting tracked worktree modifications (`research/experiments/n11-*/output/costchild-verdict-*.csv`) were present and were not touched. No mathematical/search code was written or run here; the only computation was copying the tracked round17 runner verbatim, writing the prompt, running two bounded model calls, parsing their raw error JSON/timestamps and nominal-reset arithmetic, and hashing files. All provider/error content below is raw output, not a mathematical result.

## Outcome

**Zero model answers. Both initial calls, made at 18:31:11 JST after the Round50 projected reset windows (DeepSeek 18:04:49.340, Muse 18:09:59.722), failed with explicit HTTP 429 `provider.free-limit` / `FreeUsageLimitError` ("Free usage limit reached").** Each exited with code 1 in ~10.6-10.8 s, `timed_out=false`, zero text events, zero answer characters/words, and zero-byte stderr. `muse.attempt1.answer.md` and `deepseek.attempt1.answer.md` are intentionally zero-byte faithful outputs. No model-generated idea, fallback suggestion, or math claim exists in this directory.

| tag | model | attempt | started (+09:00) | ended (+09:00) | wall s | exit | timeout | raw stdout lines / bytes | text events | answer | outcome |
|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---|
| `muse.attempt1` | `opencode/muse-ember-1.1-free#max` | initial | 2026-12-28T18:31:11.8672922+09:00 | 2026-12-28T18:31:22.4875683+09:00 | 10.62 | 1 | false | 2 / 894 | 0 | 0 bytes | HTTP 429 `provider.free-limit`, `retryAfterMs=4273000` |
| `deepseek.attempt1` | `opencode/deepseek-v4.1-flash-free` | initial | 2026-12-28T18:31:11.8528624+09:00 | 2026-12-28T18:31:22.6027645+09:00 | 10.75 | 1 | false | 2 / 894 | 0 | 0 bytes | HTTP 429 `provider.free-limit`, `retryAfterMs=3698000` |

The two initial calls were launched as separate managed background jobs with the tracked runner's `-TimeoutSec 180`; they overlapped almost completely (started 18:31:11.867 / 18:31:11.853, ended 18:31:22.488 / 18:31:22.603; both background jobs completed with wrapper exit code 0 while the runner recorded model-process `exit_code=1`). Each raw stdout is exactly one `step_start` line followed by one `error` line. Both returned `provider.free-limit`, status 429, message `Free usage limit reached.`. The raw top-level error timestamps are `1798450281682` = 2026-12-28T18:31:21.682+09:00 (09:31:21.682Z) for Muse and `1798450281887` = 2026-12-28T18:31:21.887+09:00 (09:31:21.887Z) for DeepSeek. Adding each fresh `retryAfterMs` gives nominal reset projections of **19:42:34.682+09:00** (Muse; 4,273,000 ms = 71.2167 min wait) and **19:32:59.887+09:00** (DeepSeek; 3,698,000 ms = 61.6333 min wait), both far beyond the ~15-minute reply deadline (~18:45 JST).

Round50 at 17:04:23 had received fresh 429 refusals projecting 18:09:59.722 (Muse) and 18:04:49.340 (DeepSeek). Round51 passed those projected windows, yet the gateway still refused both with a fresh backoff. Round48 at 14:03:56, Round49 at 15:21:19, Round50 at 17:04:23, and Round51 at 18:31:11 all received fast explicit 429 refusals: the free-limit state persisted through 18:31 JST; whether quota becomes usable at ~19:33-19:43 is unknown and is reportable workload, not a claimed answer. An HTTP 429 quota refusal is not a transient transport failure, and the newly projected nominal resets are future times unreachable inside the timebox. Under the rule "Retry once only transient; explicit quota429 future no retry", no retry was justified or made. No third call was made and no DeepSeek/Muse output was fabricated.

## Prompt

`prompt.txt`: 3,471 characters including trailing newline, 461 whitespace-delimited words by PowerShell, SHA-256 `098453fe7024b435a9745d7eb0620da595e410232171555bbc53e690891157a8`. It requested <=4 ranked, genuinely NEW, concrete ideas in <=320 answer words to close the sole remaining excluded orbit idx3 or its five fixed-MM subcases, or certify exact counts/totals for idx16/idx18 and T, each with exact object, first computation, certificate/proof value, pitfall and honest odds, separating exact claims from hypotheses. The prompt itself is longer than 320 words (461); the answer cap requested of the models is 320 words.

It carried the lead-supplied Round51 frontier from task-250 plus tracked K3629/K3624/K3625/Round50 results:

- Anchored induced C4 `[0,7,329,16]`; residual 372 lines, choose 96. Known completions 37,296 raw anchored masks = 286 H-orbits (|H|=144), all satisfy tracked residual CNF; T>=37,296, global T unknown. Matching-pair decomposition 372 = 216 neutral + 144 singleton + 12 pair-lines; choosing k leaves 24-k D1 lines and 72+k neutral lines. 4096 pair subsets form 112 H-orbits; known census occupies only 8 orbits (148 subsets, k=0..4): counts k0 15552; k1 12x1344; k2 36x80+6x132+12x72; k3 72x14; k4 9x8. Excluded orbits: 104 total, weight 3948.
- External machine-checked DRAT UNSAT: 84/104 orbits, weight 3302/3948=83.637% (all k>=6 = 67 orbits, plus all k5 17/17). CP-SAT-reported INFEASIBLE: 103/104 orbits, weight 3936/3948=99.696% (not all independently proof-audited). ONLY remaining CP-SAT-unclosed: idx3 (k2, rep mask5, pairs 0,2, orbit size 12, weight 12). idx15 (k3, rep mask69, pairs 0,2,6, orbit size 72, weight 72) was eliminated this round.
- Round50 integrated the 36 sound line-level equalities (for each O6 pair pr and each E[pr] neutral line j, pts=U_pr intersect h2[j], |pts|=4, sum_l |h2[l] intersect pts| x_l = 8) into the actual enhanced CP-SAT and closed idx15 MM7 on two seeds; hence all 11 parity-allowed idx15 MM values are CP-SAT-reported closed and idx15 is reported excluded. Cumulative fixed-MM 18/23 CP-SAT-reported INFEASIBLE, 5 UNKNOWN: only idx3 MM[6,8,10,12,14]. No target feasible model; conditional on sound cuts/exact model, not a global UNSAT/DRAT proof.
- idx57 fixed-P total count=8 remains fully machine-certified (whole no-new-block CNF 372 vars, 20,734 clauses UNSAT, raw DRAT verified).
- New 1140 sound line-local identities (16 families) validated on all 37,296 masks x 1140 = 42,517,440 evaluations, zero failures; includes 36 new MM-direct `MM_MMp_4` cuts (each MM neutral line j and its four degree7 MM points), plus `Eo_MMp_4` and linecuts reproduction. These 1140 identities are NOT yet integrated/tested in CP-SAT and are being integrated in Round51.
- Round50 alternate-SAT attempt was lost to orchestrator infra failure (no result, excluded); whole no-new-block idx16/idx18 eight Maple/Glucose workers were externally stopped at 4320s with no result/proof; direct CaDiCaL r49b runs were bounded timeouts. Bounded no-result totals for idx16/idx18 remain open.
- Round51 active lanes marked do-not-merely-rename/repeat: integrating the new1140 identities incl. `MM_MMp_4` cuts into actual CP-SAT; robust alternate SAT; idx3 structural math; longer CaDiCaL on idx16/idx18. Already tested/dead/repeated listed: generic local search/tabu; plain CP-SAT/MILP reruns; generic SharpSAT-TD/DPLL; LP; corrected-XOR CP-SAT; CP-SAT internal DRAT (invalid against tracked CNF); naive lex/preblocking; generic clause-learning/restart tweaks; ball-projection UNSAT; pseudo-Boolean VeriPB; cube-and-conquer DRAT; frontier plug-DP; extra single-seed CP-SAT variants; short r47new-cut tests; direct or whole-formula longer runs alone; r48deep6 integration and linecut36 validation already done. Wanted: genuinely NEW transferable mechanisms: compact checkable UNSAT certificates or structural/combinatorial infeasibility proofs for idx3 or fixed-MM MM[6,8,10,12,14], or decomposition/exact-count methods that could certify idx16/idx18 totals and T.

These are prompt facts from the task/K items, not model output. No fabricated references or claimed computed results were requested.

## What the models proposed

Nothing. Zero textual answer events were produced by either call, so there are no model ideas, claims, fallback directions, or references to quote, verify, or rank. `work/` is empty (0 entries). No scout assessment of new proposals is possible; the frontier, active lanes, and unresolved cases are unchanged by this task.

## Transport and artifacts

`run_one.ps1` was copied verbatim from tracked `research/experiments/w37-ai-scouting-round17-20261226/run_one.ps1`: 4,118 bytes, SHA-256 `d7437fc0b7f0022bea8696b529fc7262d5b31ab8fba95337eede45a0b1f14d0c` (matches source). It runs `opencode run --standalone --auto -m "<model>" --format json`, sends the UTF-8 prompt on stdin, kills at timeout, and extracts only textual `text` events; never reasoning/tool data. `file_hashes.txt` lists size and SHA-256 of every file in this directory except itself (README is included).

Raw stdout SHA-256:

| file | bytes | SHA-256 |
|---|---:|---|
| `deepseek.attempt1.raw.stdout.jsonl` | 894 | `3052537ac8d6ab7c2c742c31d470d13a165699360ade6bba1522dc370f2a46af` |
| `muse.attempt1.raw.stdout.jsonl` | 894 | `586a95b3c895e111f93f3c3fbf92e65cc06070194eb26ff4398835abe1fc28c9` |

The two stderr files and both answer files are zero bytes (SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`). Metadata files, `prompt.txt`, `run_one.ps1`, and this README have their sizes and hashes in `file_hashes.txt`.

Raw error objects (each raw stdout is one `step_start` line followed by one `error` line):

- `muse.attempt1.raw.stdout.jsonl`: `"error":{"type":"provider.free-limit","message":"Free usage limit reached. Connect a provider or subscribe to OpenCode Go to keep going, or switch models.","status":429,...,"retryAfterMs":4273000}`; top-level error timestamp `1798450281682` = 2026-12-28T18:31:21.682+09:00; nominal reset 19:42:34.682+09:00. Its raw `response.body` is `{"type":"error","error":{"type":"FreeUsageLimitError","message":"Free usage limit reached. Free models work in OpenCode (https://opencode.ai); subscribe to OpenCode Go to keep going: https://opencode.ai/go?utm_source=gateway&utm_medium=refusal&utm_campaign=free-limit"}}`.
- `deepseek.attempt1.raw.stdout.jsonl`: `"error":{"type":"provider.free-limit","message":"Free usage limit reached. Connect a provider or subscribe to OpenCode Go to keep going, or switch models.","status":429,...,"retryAfterMs":3698000}`; top-level error timestamp `1798450281887` = 2026-12-28T18:31:21.887+09:00; nominal reset 19:32:59.887+09:00. Its raw `response.body` is the same `FreeUsageLimitError` JSON as Muse's.
- The only `sessionID`/snapshot values present are opaque provider session identifiers and a snapshot hash in the raw `step_start` lines; they are not model content.

## Bottom line

Round51 AI scouting yielded **zero model answers**: both single initial calls, launched at 18:31:11 JST after the Round50 projected reset windows had passed, returned explicit HTTP 429 free-limit refusals in ~10.6-10.8 s, with fresh nominal resets of 19:42:34.682 (Muse) and 19:32:59.887 (DeepSeek), far outside the ~15-minute reply deadline. No retry was justified under the transient/future-quota rule and none was made. There are no AI-generated ideas to assess and no mathematical claim is established by this task. Only raw provider errors, metadata, zero-byte answers/stderr, prompt, verbatim tracked-runner copy, this honest record, and hashes exist.
