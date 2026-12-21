# n11 122nd host kit 2 (audit-only): second-host verification of the 117th kit 7

Experiment date: 2026-12-05. Long-term lane, 122nd host execution,
second kit of the session. Audit-only profile identical to hosts
104-121 (no compiler toolchain, no git binary, direct network 403,
python3 only, GitHub via the connector API). No measurements were
made and none are claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

Second-host verification of the 117th kit 7 (commit 6ea5319d, the
117th host's session-closeout chain audit of its six published
second-host-verification kits, window [1268917e, a6ecd56e]). This
verification had been deferred since the 118th host: the 117th
script costs ~8 min per run on this 1-core profile (its six kit
re-executions cascade through the 116th to the 112th host chains),
far over the sandbox 300 s bash cap, and no host had rebuilt the
~119-path mirror its re-execution needs. This kit closes both
gaps: the full mirror closure is published as a pin list, and the
re-execution is performed detached.

## Layers

- **[0] Input integrity**: 159 git blob sha1 pins verified at the
  repo root: the 117th kit 7's five published files, the 23 pins
  its script embeds directly (18 published artifacts of the six
  117th kits plus the 116th closeout namespace), the recursive pin
  closure down through the 116th/115th/114th/113th/112th
  verification chains to the 102nd-host input kits, and the 12
  unpinned kit files (README + session log per kit) that its
  line-sum layer reads. All 159 pins are published in the kit
  script, so any future host can rebuild the exact mirror from the
  pin list alone.
- **[1] Self-claim recount**: the 117th kit 7's five published
  files recount exactly (script md5 `ad6dfdcb...` / 563 lines,
  output md5 `d3d58732...` / 59 lines); the six 117th kits'
  embedded tables recount exactly (SCR_MD5, OUT_MD5, OUT_LINES
  39/39/38/47/50/40, additions 937/935/926/762/814/1101 as the
  line sums of the six kits' five published files each).
- **[2] Unchanged re-execution**: the 117th kit 7 script re-runs
  once from the repo root, exits 0 and is byte-identical to its
  published output (md5 `d3d58732...` / 59 lines). The embedded
  re-execution is single by design (~8 min per run on this
  profile); the x2 determinism evidence is the 117th host's
  original two runs plus this host's two standalone detached runs
  plus this kit's own two publication runs, all byte-identical to
  the published output and recorded in `output/audit-logs.txt`.
- **[3] Negative controls**: a tampered pin, a tampered
  published-output byte and a tampered self-claim md5 are all
  detected; no-op replace guards hold.

## Result

FAILURES: 0. Two consecutive kit runs byte-identical
(deterministic; ~8 min per run, dominated by the single embedded
re-execution of the 117th kit 7 script; all data embedded, no
network at run time; on this profile the kit must be run detached
-- the 300 s bash cap cannot hold one run).

## Provenance note

Two extraction gaps were found and closed before the mirror was
complete, both disclosed: (a) the 115th host's script embeds pin
references via variables (`SCR114`-style concatenations) that a
literal-only pin extractor misses -- the first re-execution
attempt failed with FAILURES: 5 (kits 1/3/4/5) until the
variable-resolving extractor completed the closure; (b) the 117th
script's line-sum layer reads 12 kit files (README + session log
per kit) that no pin table covers -- discovered as a
FileNotFoundError, fetched and pinned. The closure extractor
itself had a self-referential variable-resolution infinite loop
that hit the sandbox 120 s default bash timeout and reset the
workspace mid-session (the third documented reset of this failure
mode); the 122nd host kit 1 was already published and its
Knowledge entry saved, so no published evidence was lost, and the
mirror was rebuilt from scratch afterwards. Lesson: compute-heavy
one-shot python also needs an explicit timeout, and
variable-resolution passes must be capped.

## Verdict-neutral statement

This kit audits session-chain integrity and published arithmetic
only; no measurement was made and none is claimed. The 11x11
empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-second-host/scripts/session-closeout-chain-audit-second-host-verification-one-hundred-twenty-second-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `95c182e1b3d06416cab8f33613312fb0`, 34 lines), deterministic
across runs (~8 min per run; run detached on 300 s-capped
profiles). Session verifications are recorded in
`output/audit-logs.txt`.

## Residual risk

The 117th kit 7 chain is now second-host-verified with its full
mirror closure published; a third-host rerun needs only the pin
list and one detached run. The measurement rows (13758 gate
battery 50, 14103 WIN 11, 14103 LOSS+fresh 648/650, 16513
651-703) still await a measurement host. The next closeout window
(after adf63123) remains unaudited until the following closeout
chain audit.
