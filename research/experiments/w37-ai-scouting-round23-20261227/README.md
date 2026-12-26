# Round23 AI scouting (task-107, scratch only)

No tracked edits and no commits. Everything created is under `scratch/opencode-round23-ai/` (gitignored). The same 11 pre-existing modified `n11-*` CSVs were present before and after; `git status --short` showed no other tracked entry and no entry for this scratch directory. No mathematical search code was written or run here; the only computation was four bounded model calls plus metadata/hash extraction.

## Prompt and runner

- `prompt.txt`: 1,367 characters, 202 whitespace words, SHA-256 `6a34716dcc684a331f80adb5f597b33343520195365152ddf15ef5b951d24c29`. It carried the round22 results and round23 active directions from task-107, excluded generic SAT/local-search repeats, and asked for <=4 ranked fresh concrete finite ideas with exact object, first computation, certificate/proof value, pitfalls and honest odds, total answer <=350 words, no tools/essay.
- `run_one.ps1`: verbatim copy (4,118 bytes) of tracked `research/experiments/w37-ai-scouting-round17-20261226/run_one.ps1`, SHA-256 `d7437fc0b7f0022bea8696b529fc7262d5b31ab8fba95337eede45a0b1f14d0c` for both source and copy. Command: `opencode run --standalone --auto -m <model> --format json`, prompt on stdin, per-call timeout 240 s, extraction of only `type=text` events; stderr captured separately. Working directory: `work/`.

## Attempts: both models failed both attempts, zero answer text

Both models were launched concurrently in separate background processes, each with one authorized retry after the first transport failure. Attempt 1 files are preserved as `<tag>.attempt1.*`; final filenames hold attempt 2.

| tag | model | attempt | started (JST 2026-12-27) | wall | exit | text events | stdout bytes | raw stdout SHA-256 prefix | error |
|---|---|---:|---|---:|---:|---:|---:|---|---|
| muse | `opencode/muse-ember-1.1-free#max` | 1 | 03:19:14.514 | 3.25 s | 1 | 0 | 178 | `aef863e9aee10a18` | `Transport: ETIMEDOUT: Unable to connect...` |
| muse | same | 2 (final files) | 03:19:44.971 | 17.08 s | 1 | 0 | 894 | `92551ee5551e1490` | `provider.free-limit` HTTP 429, `retryAfterMs=4096000` (~68.3 min) |
| deepseek | `opencode/deepseek-v4.1-flash-free` | 1 | 03:19:14.555 | 3.18 s | 1 | 0 | 178 | `6c55a6a74f4061dd` | `Transport: ETIMEDOUT: Unable to connect...` |
| deepseek | same | 2 (final files) | 03:19:44.980 | 17.10 s | 1 | 0 | 894 | `7751f9a86158e51e` | `provider.free-limit` HTTP 429, `retryAfterMs=4426000` (~73.8 min) |

Four metadata truths: every raw stderr is 0 bytes and every `*.answer.md` is 0 bytes (both SHA-256 `e3b0c44298fc1c14...`); every call had `timed_out=false`; every stdout was only one error event (attempt 1) or one `step_start` + one error event (attempt 2); exit code was 1 throughout. Attempt 1 was an immediate transport timeout on both models; attempt 2 reached the provider and returned an explicit shared free-usage quota error on both models. Neither was a generation timeout, refusal or negative mathematical result. Round23 therefore produced **zero model proposals**; no third attempt was made because each authorized retry was used and both providers report roughly 68–74 minutes until free capacity.

## Scout-derived fallback directions (NOT model output; unverified, no computation performed)

1. **Partial a20: residual exact-cover oracle inside the 7^5 crosser backtracking.** Once a crosser tuple is fixed, N is 20 pairwise-skew lines partitioning S (160 points). Fix P0. Every other candidate P-line must be skew to P0 and meet exactly 8 distinct N-lines (never at the P0-crosser intersection); its mask covers 8 residual points. After removing P0's 8 points, select 19 such masks partitioning the remaining 152 points (equivalently 7 more points on each crosser and 8 on each of 12 skew N-lines). Run bitmask Algorithm X and cache feasibility by residual symmetry signature of the crosser tuple. First computation: candidate-mask histogram for one tuple. Certificate: positive gives P; exhaustive memoized UNSAT only per verified orbit. Pitfall: candidate pool and tree may be large; cache soundness requires checking the residual stabilizer.
2. **Y0: capacity-2 exact cover with pair branching.** Outside Y0 each point lies on 6 lines; Z must choose 2. Branch on an unordered pair of lines through a chosen point (15 branches), decrement capacities at the other points on both lines, and propagate forced/forbidden lines. Choose points with fewest feasible pairs, memoize residual states, and use Stab(Y0) (order16) only to canonicalize the first branch level. Certificate: explicit 100-line Z; UNSAT only if the memoized tree is exhaustive. Pitfall: tree size; leftover 200 outside lines would be an m4 cover.
3. **Conditional signed-kernel reduction.** If the signed-kernel vectors are `{0,±1}` vectors annihilating the point-incidence matrix, they are exactly trades: equal point sums imply equal side sizes a, support=2a<=40 gives a<=20, and the conditional nonpartial lower bound >=22 forces a partial-spread trade, i.e. only partial a20 remains. Verify the kernel definition before using this.

## Bottom line

Both models failed at transport (attempt 1) and shared free-quota HTTP 429 (attempt 2) before any answer text. Prompt, runner, four raw stdout/stderr pairs, four metas and empty answers are saved here. There is no model answer to rank; the three items above are the scout's own conditional fallback suggestions, not model claims, and no new mathematical evidence or certificate was produced.
