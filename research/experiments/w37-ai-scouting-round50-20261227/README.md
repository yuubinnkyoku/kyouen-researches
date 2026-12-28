# Round50 AI scouting (scratch, task-245)

Untracked scratch only. No tracked edits and no commits. The only directory written by this task is this new `scratch/opencode-round50-ai/` (ignored by `.gitignore`'s `scratch/` rule). At start HEAD was `c5c9d579822308d8fea8135a3c83c1202af044bd` on `main`; 19 preexisting tracked worktree modifications (`research/experiments/n11-*/output/costchild-verdict-*.csv`) were present and were not touched. No mathematical/search code was written or run here; the only computation was copying the tracked round17 runner verbatim, writing the prompt, running two bounded model calls, parsing their raw error JSON/timestamps and nominal-reset arithmetic, and hashing files. All provider/error content below is raw output, not a mathematical result.

## Outcome

**Zero model answers. Both initial calls, made at 17:04:23 JST after the Round49 projected reset windows (Muse 16:33:34.476, DeepSeek 16:26:01.590), failed with explicit HTTP 429 `provider.free-limit` / `FreeUsageLimitError` ("Free usage limit reached").** Each exited with code 1 in ~11.6-11.9 s, `timed_out=false`, zero text events, zero answer characters/words, and zero-byte stderr. `muse.attempt1.answer.md` and `deepseek.attempt1.answer.md` are intentionally zero-byte faithful outputs. No model-generated idea, fallback suggestion, or math claim exists in this directory.

| tag | model | attempt | started (+09:00) | ended (+09:00) | wall s | exit | timeout | raw stdout lines / bytes | text events | answer | outcome |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---|
| `muse.attempt1` | `opencode/muse-ember-1.1-free#max` | initial | 2026-12-28T17:04:23.5556235+09:00 | 17:04:35.4422215+09:00 | 11.89 | 1 | false | 2 / 894 | 0 | 0 bytes | HTTP 429 `provider.free-limit`, `retryAfterMs=3925000` |
| `deepseek.attempt1` | `opencode/deepseek-v4.1-flash-free` | initial | 2026-12-28T17:04:23.5758449+09:00 | 17:04:35.1516402+09:00 | 11.58 | 1 | false | 2 / 894 | 0 | 0 bytes | HTTP 429 `provider.free-limit`, `retryAfterMs=3615000` |

The two initial calls were launched as separate managed background jobs with the tracked runner's `-TimeoutSec 180`; they overlapped almost completely (started 17:04:23.556 / 17:04:23.576, ended 17:04:35.442 / 17:04:35.152; both background jobs completed with wrapper exit code 0 while the runner recorded model-process `exit_code=1`). Each raw stdout is exactly one `step_start` line followed by one `error` line. Both returned `provider.free-limit`, status 429, message `Free usage limit reached.`. The raw top-level error timestamps are `1798445074722` = 2026-12-28T17:04:34.722+09:00 (08:04:34.722Z) for Muse and `1798445074340` = 2026-12-28T17:04:34.340+09:00 (08:04:34.340Z) for DeepSeek. Adding each fresh `retryAfterMs` gives nominal reset projections of **18:09:59.722+09:00** (Muse; 3,925,000 ms = 65.4167 min wait) and **18:04:49.340+09:00** (DeepSeek; 3,615,000 ms = 60.25 min wait), both far beyond the ~15-minute reply deadline (~17:16 JST).

Round50 passed the previously projected reset windows from Round49, yet the gateway still refused both with a fresh backoff. Round48 at 14:03:56, Round49 at 15:21:19, and Round50 at 17:04:23 all received fast explicit 429 refusals: the free-limit state persists at 17:04 JST; whether quota becomes usable at ~18:05-18:10 is unknown and is reportable workload, not a claimed answer. An HTTP 429 quota refusal is not a transient transport failure, and the newly projected nominal resets were future times unreachable inside the timebox. Under the rule "Retry once only transient; explicit quota429 future no retry", no retry was justified or made. No third call was made and no DeepSeek/Muse output was fabricated.

## Prompt

`prompt.txt`: 3,874 characters including trailing newline, 513 whitespace-delimited words by PowerShell, SHA-256 `5832eaf0d4ed5e8fb7acbace39e8652a80c3a3987ac4e37d3dba0048f17221f0`. It requested <=4 ranked, genuinely NEW, concrete ideas in <=320 answer words to close the remaining fixed-MM subcases or idx3/idx15, or certify exact counts/totals for idx16/idx18 and T, each with exact object, first computation, certificate/proof value, pitfall and honest odds, separating exact claims from hypotheses. The prompt itself is longer than 320 words (513); the answer cap requested of the models is 320 words.

It carried the lead-supplied Round50 frontier from task-245 plus tracked K3624/K3625/Round49 results:

- Anchored induced C4 [0,7,329,16]; residual 372 lines, choose 96; known completions 37,296 raw anchored masks = 286 H-orbits (|H|=144), all satisfy tracked residual CNF; T>=37,296, global T unknown. Matching-pair decomposition 372 = 216 neutral + 144 singleton + 12 pair-lines; choosing k leaves 24-k D1 lines and 72+k neutral lines; 4096 pair subsets form 112 H-orbits with known census only 8 orbits (148 subsets, k=0..4): counts k0 15552; k1 12x1344; k2 36x80+6x132+12x72; k3 72x14; k4 9x8. Excluded 104 orbits weight 3948.
- External machine-checked DRAT UNSAT 84/104 orbits, weight 3302/3948=83.637% (all k>=6 = 67 orbits, plus all k5 17/17); remaining external-unproved 20 orbits, all k<=4, weight 646. CP-SAT-reported INFEASIBLE 102/104, weight 3864/3948=97.872% (not all independently proof-audited; CP-SAT-only 18 = k3 idx5,6,8,14 + all 14 k4). Only remaining CP-SAT-unclosed: idx3 (k2, rep mask5, pairs 0,2, orbit size 12, weight 12) and idx15 (k3, rep mask69, pairs 0,2,6, orbit size 72, weight 72); no outside model known.
- Round49 update: integrating six r48deep6 refined degree-8 component identities into actual enh2+r47new CP-SAT (618 constraints/525 vars) newly closed idx3 MM4, idx15 MM9, idx15 MM13; cumulative fixed-MM 17/23 CP-SAT-reported INFEASIBLE, 6 UNKNOWN: only idx3 MM[6,8,10,12,14] and idx15 MM[7]. Idx3 is 7/12 closed; idx15 is 10/11 closed; no target feasible model. Conditional on sound cuts/exact model, not a global UNSAT/DRAT proof. Idx57 fixed-P total count=8 remains fully machine-certified (whole no-new-block CNF 372 vars, 20,734 clauses UNSAT, raw DRAT verified).
- New 36 sound line-level equalities: for each O6 pair pr and each E[pr] neutral line j, pts=U_pr intersect h2[j], |pts|=4, sum_l |h2[l] intersect pts| x_l = 8; own E line coeff4, opposite-block Eo lines4 coeff1, singleton16 coeff1, Z lines8 coeff1, no pair/MM coefficient. Validated all 37,296 x 36 = 1,342,656 evaluations, zero failures, but NOT yet integrated into actual CP-SAT. Aggregate refined relaxation (partition/multiplicity auxiliaries) remains feasible/OPTIMAL for all 23 parity-allowed fixed-MM values; hardness is x-level integrality/locality.
- Round49 direct CaDiCaL/MapleChrono r49b eight 3000s runs all TIMEOUT_SOLVE, no SAT/UNSAT/proof (lost first launch excluded); whole no-new-block idx16/idx18 four CaDiCaL workers externally stopped at 3905s, no result/proof.
- Round50 active lanes marked do-not-merely-rename/repeat: integrating the 36 line-level cuts into actual CP-SAT; alternate SAT solvers; idx15 MM7 structural math; longer MapleChrono on idx16/idx18. Already tested/dead/repeated listed: generic local search/tabu; plain CP-SAT/MILP reruns; generic SharpSAT-TD/DPLL; LP; corrected-XOR CP-SAT; CP-SAT internal DRAT (invalid against tracked CNF); naive lex/preblocking; generic clause-learning/restart tweaks; ball-projection UNSAT; pseudo-Boolean VeriPB; cube-and-conquer DRAT; frontier plug-DP; extra single-seed CP-SAT variants; short r47new-cut tests; direct or whole-formula longer runs alone; r48deep6 integration and linecut36 validation already done. Wanted: genuinely NEW transferable mechanisms: compact checkable UNSAT certificates or structural/combinatorial infeasibility proofs for fixed-MM or idx3/idx15, or decomposition/exact-count methods that could certify idx16/idx18 totals and T.

These are prompt facts from the task/K items, not model output. No fabricated references or claimed computed results were requested.

## What the models proposed

Nothing. Zero textual answer events were produced by either call, so there are no model ideas, claims, fallback directions, or references to quote, verify, or rank. `work/` is empty; no files were created there. The frontier, active lanes, and unresolved cases are unchanged by this task.

## Transport and artifacts

`run_one.ps1` was copied verbatim from tracked `research/experiments/w37-ai-scouting-round17-20261226/run_one.ps1`: 4,118 bytes, SHA-256 `d7437fc0b7f0022bea8696b529fc7262d5b31ab8fba95337eede45a0b1f14d0c` (matches source). It runs `opencode run --standalone --auto -m "<model>" --format json`, sends the UTF-8 prompt on stdin, kills at timeout, and extracts only textual `text` events; never reasoning/tool data. `file_hashes.txt` lists size and SHA-256 of every file in this directory except itself (README is included).

Raw stdout SHA-256:

| file | bytes | SHA-256 |
|---|---:|---|
| `muse.attempt1.raw.stdout.jsonl` | 894 | `9515c55293e9d7f25dc8921f32af1bda1d06ba1b668a918138892b62b9824423` |
| `deepseek.attempt1.raw.stdout.jsonl` | 894 | `53c3aa3460f3df37471d3defb3a25a96815dc73b460fc30274636b6a84875efe` |

The two stderr files and both answer files are zero bytes (SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`). Metadata files, `prompt.txt`, `run_one.ps1`, and this README have their sizes and hashes in `file_hashes.txt`.

Raw error objects (each raw stdout is one `step_start` line followed by one `error` line):

- `muse.attempt1.raw.stdout.jsonl`: `"error":{"type":"provider.free-limit","message":"Free usage limit reached. Connect a provider or subscribe to OpenCode Go to keep going, or switch models.","status":429,...,"retryAfterMs":3925000}`; top-level error timestamp `1798445074722` = 2026-12-28T17:04:34.722+09:00; nominal reset 18:09:59.722+09:00. Its raw `response.body` is `{"type":"error","error":{"type":"FreeUsageLimitError","message":"Free usage limit reached. Free models work in OpenCode (https://opencode.ai); subscribe to OpenCode Go to keep going: https://opencode.ai/go?utm_source=gateway&utm_medium=refusal&utm_campaign=free-limit"}}`.
- `deepseek.attempt1.raw.stdout.jsonl`: `"error":{"type":"provider.free-limit","message":"Free usage limit reached. Connect a provider or subscribe to OpenCode Go to keep going, or switch models.","status":429,...,"retryAfterMs":3615000}`; top-level error timestamp `1798445074340` = 2026-12-28T17:04:34.340+09:00; nominal reset 18:04:49.340+09:00. Its raw `response.body` is the same `FreeUsageLimitError` JSON as Muse's.
- The only `sessionID`/snapshot values present are opaque provider session identifiers and a snapshot hash in the raw `step_start` lines; they are not model content.

## Bottom line

Round50 AI scouting yielded **zero model answers**: both single initial calls, launched at 17:04:23 JST after the Round49 projected reset windows had passed, returned explicit HTTP 429 free-limit refusals in ~11.6-11.9 s, with fresh nominal resets of 18:09:59.722 (Muse) and 18:04:49.340 (DeepSeek), far outside the ~15-minute reply deadline. No retry was justified under the transient/future-quota rule and none was made. There are no AI-generated ideas to assess and no mathematical claim is established by this task. Only raw provider errors, metadata, zero-byte answers/stderr, prompt, verbatim tracked-runner copy, this honest record, and hashes exist.
