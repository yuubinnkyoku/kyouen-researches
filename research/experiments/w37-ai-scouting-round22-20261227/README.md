# Round 22 AI scouting (task-101, scratch only)

No tracked edits and no commits. Everything created is under `scratch/opencode-round22-ai/` (gitignored). The pre-existing tracked modifications (11 `n11-*` CSV files) were present before and after; `git status --short` showed the same 11 modified files before and after and no entry mentioning this scratch directory. No mathematical search code was written or run here; the only computation was four bounded model calls and metadata/hash extraction.

## Prompt and runner

- `prompt.txt`: 2058 characters, 291 whitespace words, SHA-256 `2e0ed34b6b8a0b65be3ea3fb0a94fc0d3c9ef831255a150814ec5aae6be3ffb8`. It carried the round-22 frontier from task-101, explicitly excluded the four round-21 proposals (plain `Stab(A1)` backtracking, symmetric-form quadrics, WL pair-LP, C4 character split) and generic search, and asked <=4 ranked concrete finite ideas with first computation, pitfalls and odds, <=350 words.
- `muse/run_one.ps1` and `deepseek/run_one.ps1`: verbatim copies of tracked `research/experiments/w37-ai-scouting-round17-20261226/run_one.ps1`, SHA-256 `d7437fc0b7f0022bea8696b529fc7262d5b31ab8fba95337eede45a0b1f14d0c` (4118 bytes each). Command: `opencode run --standalone --auto -m <model> --format json`, prompt on stdin, per-call timeout 240 s, extraction of only `type=text` events; stderr captured separately. Working directories: `<model>/work/`.

## Attempts: all failed, zero answer text

Both models were launched concurrently in separate background processes at local 2026-12-27 (JST); each was retried once, as authorized. Attempt 1 files were preserved as `<tag>.attempt1.*`; final filenames hold attempt 2.

| tag | model | attempt | started (JST) | wall | exit | text events | stdout bytes | raw stdout SHA-256 prefix | error |
|---|---|---:|---|---:|---:|---:|---:|---|---|
| muse | `opencode/muse-ember-1.1-free#max` | 1 | 02:35:57.258 | 12.18 s | 1 | 0 | 178 | `567fb618980b` | `Transport: ETIMEDOUT: Unable to connect...` |
| muse | same | 2 (final files) | 02:37:12.013 | 16.70 s | 1 | 0 | 178 | `e1b424a2009` | `Transport: ETIMEDOUT: Unable to connect...` |
| deepseek | `opencode/deepseek-v4.1-flash-free` | 1 | 02:35:57.101 | 42.00 s | 1 | 0 | 894 | `6b9528fe577c` | `provider.free-limit` HTTP 429: Free usage limit reached; `retryAfterMs=4357000` (~72.6 min) |
| deepseek | same | 2 (final files) | 02:37:18.409 | 10.76 s | 1 | 0 | 178 | `cd4a2e9fe354` | `Transport: ETIMEDOUT: Unable to connect...` |

All five-metadata truths: every raw stderr is 0 bytes SHA-256 `e3b0c44298fc...`; every `*.answer.md` is 0 bytes `e3b0c44298fc...`; every call had `timed_out=false`. DeepSeek attempt 1 was not a generation timeout or a content refusal: it returned an explicit free-usage quota error after a `step_start` event. Its retry and both Muse attempts were immediate transport timeouts (10.76–16.70 s), not negative mathematical results. Round 22 therefore produced **no model proposals**. Raw NDJSON, stderr, metas and empty answers are saved for each attempt.

## Scout-derived fallback directions (not model output; unverified, no computation performed)

Because no model answered, these are the scout's own candidates from the supplied frontier. Verify against current `research/knowledge/items/` before assigning; odds are calibrated guesses.

1. **(C) Partial-spread a=20 via transversal count on the union.** Let A be 20 pairwise-skew isotropic lines, S its 160 points. Count t(A)=# isotropic lines contained in S. Always >=20 (A itself); every extra contained line is a transversal meeting 8 distinct A-lines (one point each). A trade B requires at least 20 extras, hence t(A)>=40, and an exact cover of S by 20 extras (each point once). First computation: precompute 400 line masks of 8 points; t(A) is 400 cheap subset tests; random-sample/mini-hill-climb swap moves on A to measure the upper tail of t. Certificates: explicit A,B for positive; heuristic only for negative. Pitfalls: t>=40 necessary not sufficient; exact-cover search among extras may be empty; no exclusion follows without an exhaustive t upper-bound tree. Odds: finding a trade ~1–4% in tens of CPU-hours; exclusion by this heuristic ~0%.

2. **(B/A) Exact eigenspace/lattice form of E=0.** Let H be the 400x400 line-intersection adjacency of W(3,7), srg(400,56,6,8), eigenvalues 56^1,6^224,(-8)^175. For any 100-line set S with load vector l, e(S)=# intersecting pairs=sum_p C(l_p,2), and E=sum_p(l_p-2)^2=2e(S)-800. Hoffman's bound (x=1_S-1/4 1, norm^2=75) gives e(S)>=400, so E>=0 and **E=0 iff w=4*1_S-1 is in E_{-8}=ker(H+8I)**. Thus 2-covers correspond exactly to {−1,3}-vectors of norm^2 1200 in a 175-dimensional eigenspace. With w0 for Y0, Z disjoint from Y0 is equivalent to d=(w_Z-w0)/4 in E_{-8}∩{−1,0,1}^400, d=-1 on Y0 and +1 on Z. First computation: build H from tracked geometry, verify all known orbit masks (10,080) land in E_{-8}, compute an integer kernel basis and the rank of projection to the 100 Y0 coordinates. Then seek ternary/short lattice vectors by modular lifting, lattice enumeration or a ternary linear-code solver. Positive: new 2-cover, and if disjoint from Y0 solves fixed-Y0. Negative only if the enumeration/UNSAT is exhaustive. Pitfalls: dimension 175 is large; naive LLL/BKZ or CP-SAT on the dense kernel is unlikely to close; E>=0 is only the sharp spectral floor already attained at E=0, not an exclusion. Odds: reformulation proof value high; new cover via lattice enumeration <5–10% in tens of hours; full Y0 exclusion very low.

## Bottom line

Both models attempted twice and failed at transport/quota before generating text; there is no model answer to rank. Artifacts are complete and honest. The fallback spectral identity is an exact algebraic restatement of E=0 (not a new existence result); the transversal-count search is a concrete heuristic for the open partial-spread a20 gap.
