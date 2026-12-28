# Round48 AI scouting (scratch, task-234)

Untracked scratch only. No tracked edits and no commits. Only this new directory `scratch/opencode-round48-ai/` (ignored by `.gitignore`'s `scratch/` rule) was written. Preexisting tracked modifications (19 `n11` `costchild-verdict-*.csv` files) were present at the start and unchanged at the end (same 19 `M` entries, no other tracked status entries); they were not touched. No mathematics/search code was written or run here; the only computation was copying the tracked round17 runner verbatim, writing the prompt, running two bounded model calls, parsing their raw error JSON/timestamps and nominal-reset arithmetic, and hashing files. All provider/error content below is raw output, not a mathematical result.

## Outcome

**Zero model answers. Both initial calls, made after the Round47 projected 13:58-13:59 reset window, failed with explicit HTTP 429 `provider.free-limit` / `FreeUsageLimitError` ("Free usage limit reached").** Each call exited with code 1 in ~12.6 s, `timed_out=false`, zero text events, zero answer characters/words, and zero-byte stderr. `muse.attempt1.answer.md` and `deepseek.attempt1.answer.md` are intentionally zero-byte faithful outputs. No model-generated idea, fallback suggestion, or math claim exists in this directory.

| tag | model | attempt | started (+09:00) | ended (+09:00) | wall s | exit | timeout | raw stdout lines / bytes | text events | answer | outcome |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---|
| `muse.attempt1` | `opencode/muse-ember-1.1-free#max` | initial | 2026-12-28T14:03:56.8135021+09:00 | 14:04:09.4405098+09:00 | 12.63 | 1 | false | 2 / 894 | 0 | 0 bytes | HTTP 429 `provider.free-limit`, `retryAfterMs=3701000` |
| `deepseek.attempt1` | `opencode/deepseek-v4.1-flash-free` | initial | 2026-12-28T14:03:56.8398855+09:00 | 14:04:09.4051310+09:00 | 12.57 | 1 | false | 2 / 894 | 0 | 0 bytes | HTTP 429 `provider.free-limit`, `retryAfterMs=4153000` |

The two initial calls were launched as separate managed background jobs with the tracked runner's `-TimeoutSec 180`; they overlapped almost completely (started ~14:03:56.81 / 14:03:56.84, both ended ~14:04:09.41 / 14:04:09.44). Both returned `provider.free-limit`, status 429, message `Free usage limit reached.` The raw error timestamps are 14:04:08.732 (Muse) and 14:04:08.764 (DeepSeek). Adding each fresh `retryAfterMs` gives nominal reset projections of **15:05:49.732** (Muse; 61.683 min wait) and **15:13:21.764** (DeepSeek; 69.217 min wait), roughly an hour after the failure and far beyond the task's ~15-minute reply window (~14:16-14:19). The Round47 projection of a 13:58-13:59 reset did not result in usable quota: these calls were deliberately made at 14:03:56, after that window, and the gateway still refused both with a newly pushed-out backoff. An HTTP 429 quota refusal is not a transient transport failure, and neither new nominal reset was reachable inside the timebox, so the one permitted retry condition (transient error or reached nominal reset) was **not** met and no retry was made. No third call was made and no DeepSeek/Muse output was fabricated. Whether free quota will reset/service will be reachable at ~15:06-15:13 is unknown; that is reportable workload, not a claimed answer.

Round46 (12:00) had transport-layer failures (`ETIMEDOUT`/`EACCES`); Round47 (12:47) and this Round48 attempt both received fast explicit quota refusals with growing/repushed `retryAfterMs`. The transport failure does not currently mask the account/gateway free-limit refusal at this time.

## Prompt

`prompt.txt`: 3,427 characters including trailing newline, 459 whitespace-delimited words by PowerShell, SHA-256 `60c1b50d808080b37e3cf3ad2c341b79e27160c72f580850ca1c0be0cdc784cb`. It requested <=4 ranked, genuinely NEW, concrete ideas in <=320 answer words to close the remaining fixed-MM subcases or idx3/idx15, or certify exact counts/totals, each with exact object, first computation, certificate/proof value, pitfall and honest odds, separating exact claims from hypotheses. The prompt itself is longer than 320 words (459), but the answer cap requested of the models was 320 words.

It carried the lead-supplied round48 frontier from task-234 plus K3606/K3607/K3600 facts:

- Anchored induced C4 [0,7,329,16]; residual 372 lines, choose 96; known completions 37,296 raw anchored masks = 286 H-orbits (|H|=144), all satisfy tracked residual CNF; T>=37,296, global T unknown. Matching-pair decomposition 372 = 216 neutral + 144 singleton + 12 pair-lines; choosing k leaves 24-k D1 lines and 72+k neutral lines; 4096 pair subsets form 112 H-orbits with known census only 8 orbits (148 subsets, k=0..4): counts k0 15552; k1 12x1344; k2 36x80+6x132+12x72; k3 72x14; k4 9x8. Excluded 104 orbits weight 3948.
- External machine-checked DRAT UNSAT 84/104 orbits, weight 3302/3948=83.637% (all k>=6 = 67 orbits, plus all k5 17/17); remaining external-unproved 20 orbits, all k<=4, weight 646. CP-SAT-reported INFEASIBLE 102/104, weight 3864/3948=97.872% (not all independently proof-audited; CP-SAT-only 18 = k3 idx5,6,8,14 + all 14 k4). Only remaining CP-SAT-unclosed: idx3 (k2, rep mask5, pairs 0,2, orbit size 12, weight 12) and idx15 (k3, rep mask69, pairs 0,2,6, orbit size 72, weight 72); no outside model known.
- Round47 update: K3606 idx57 fixed-P total count=8 now fully machine-certified (whole no-new-block CNF 372 vars, 20,734 clauses UNSAT by CaDiCaL195; full raw DRAT 640MB fresh drat-trim `s VERIFIED` in 738s; known-block internal 4+4 exact). K3607 fixed-MM enh2-only CP-SAT at 1150s/case closed 6 more (idx3 MM2,16; idx15 MM3,5,11,15), cumulative 14/23 INFEASIBLE, 9/23 UNKNOWN; remaining UNKNOWN idx3 MM[4,6,8,10,12,14], idx15 MM[7,9,13]; alternate-seed retries all UNKNOWN. New sound cuts validated on all 37,296 known census masks: E0A,E0B each even; degree8 subset identities 2E0A+EoB+2zA=48+2k and block-B twin (zA=Z_SA neutral sum, zB=Z-zA); r47new cuts were NOT used by reported mm-cases portfolio, and own short tests only bounded UNKNOWN (idx3 MM4 seed7 170s; idx15 MM7 seed8 170s). K4 DRAT attempts idx20,21,32 (CaDiCaL195) and idx42 (CaDiCaL300) all timed out ~2282s, external stays 84/104. Whole-formula idx16/18 MapleChrono both timed out ~2320s, totals unresolved.
- Round48 active lanes marked do-not-merely-rename/repeat: direct CaDiCaL DRAT on idx3/idx15; whole no-new-block DRAT on idx16/idx18; applying r47new cuts to remaining 9 fixed-MM cases; aggregate deepening.
- Already tested/dead/repeated listed in the prompt: generic local search/tabu; plain CP-SAT/MILP reruns; generic SharpSAT-TD/DPLL; LP; corrected-XOR CP-SAT; CP-SAT internal DRAT (invalid against tracked CNF); naive lex/preblocking; generic clause-learning/restart tweaks; ball-projection UNSAT; pseudo-Boolean VeriPB; cube-and-conquer DRAT; frontier plug-DP; extra single-seed CP-SAT variants; short r47new-cut tests only. Wanted: genuinely new transferable mechanisms, compact checkable UNSAT certificates or structural/combinatorial infeasibility proofs for fixed-MM or idx3/idx15, or decomposition/exact-count methods that could certify idx16/18 totals and T.

These are prompt facts from the task/K items, not model output.

## What the models proposed

Nothing. Zero textual answer events were produced by either call, so there are no model ideas, claims, fallback directions, or references to quote, verify, or rank. `work/` is empty; no files were created there. The frontier, active lanes, and unresolved cases are unchanged by this task.

## Transport and artifacts

`run_one.ps1` was copied verbatim from tracked `research/experiments/w37-ai-scouting-round17-20261226/run_one.ps1`: 4,118 bytes, SHA-256 `d7437fc0b7f0022bea8696b529fc7262d5b31ab8fba95337eede45a0b1f14d0c` (matches source). It runs `opencode run --standalone --auto -m "<model>" --format json`, sends the UTF-8 prompt on stdin, kills at timeout, and extracts only textual `text` events; never reasoning/tool data. `file_hashes.txt` lists size and SHA-256 of every file in this directory except itself (README is included).

Raw stdout SHA-256:

| file | bytes | SHA-256 |
|---|---:|---|
| `muse.attempt1.raw.stdout.jsonl` | 894 | `0ae1d2bfc97f031949798b99efd77c2c567d9f19cf4b299fc5e07dc77ce307a2` |
| `deepseek.attempt1.raw.stdout.jsonl` | 894 | `cd7e64ba03bab1c5f5a9bce847b38f20cf4260655218d52b9473e7cdbd14683b` |

The two stderr files and both answer files are zero bytes (SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`). Metadata files, `prompt.txt`, `run_one.ps1`, and this README have their sizes and hashes in `file_hashes.txt`.

Raw error objects (each raw stdout is one `step_start` line followed by one `error` line):

- `muse.attempt1.raw.stdout.jsonl`: `"error":{"type":"provider.free-limit","message":"Free usage limit reached. Connect a provider or subscribe to OpenCode Go to keep going, or switch models.","status":429,...,"retryAfterMs":3701000}`; error timestamp `1798434248732` = 2026-12-28T14:04:08.732+09:00; nominal reset 15:05:49.732+09:00. Its raw `response.body` is `{"type":"error","error":{"type":"FreeUsageLimitError","message":"Free usage limit reached. Free models work in OpenCode (https://opencode.ai); subscribe to OpenCode Go to keep going: https://opencode.ai/go?utm_source=gateway&utm_medium=refusal&utm_campaign=free-limit"}}`.
- `deepseek.attempt1.raw.stdout.jsonl`: `"error":{"type":"provider.free-limit","message":"Free usage limit reached. Connect a provider or subscribe to OpenCode Go to keep going, or switch models.","status":429,...,"retryAfterMs":4153000}`; error timestamp `1798434248764` = 2026-12-28T14:04:08.764+09:00; nominal reset 15:13:21.764+09:00. Its raw `response.body` is `{"type":"error","error":{"type":"FreeUsageLimitError","message":"Free usage limit reached. Free models work in OpenCode (https://opencode.ai); subscribe to OpenCode Go to keep going: https://opencode.ai/go?utm_source=gateway&utm_medium=refusal&utm_campaign=free-limit"}}`.
- The only `sessionID`/snapshot values present are opaque provider session identifiers and a snapshot hash in the raw `step_start` lines; they are not model content.

## Bottom line

Round48 AI scouting yielded **zero model answers**: both initial calls, launched at 14:03:56 after the old projected reset window, returned explicit HTTP 429 free-limit refusals in ~12.6 s, with fresh nominal resets of 15:05:50 (Muse) and 15:13:22 (DeepSeek), far outside the ~15-minute reply deadline. No retry was justified under the transient/nominal-reset rule and none was made. There are no AI-generated ideas to assess and no mathematical claim is established by this task. Only raw provider errors, metadata, prompt, verbatim tracked-runner copy, this honest record, and hashes exist.
