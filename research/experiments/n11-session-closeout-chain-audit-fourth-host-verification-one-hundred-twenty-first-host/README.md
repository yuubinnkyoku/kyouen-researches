# n11 121st host (audit-only), kit 4: second-host verification of the 120th kit 3 (session closeout chain audit, window (6ea5319d, b77e442a], fourth host)

Experiment date: 2026-12-05. Long-term lane, 121st host execution,
audit-only profile identical to hosts 104-120 (no compiler toolchain,
no git binary, direct network 403, python3 only, GitHub via the
connector API). No measurements were made and none are claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone
root {60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

Independent second-host verification of the 120th host's kit 3
(namespace
`n11-session-closeout-chain-audit-third-host-verification-one-hundred-twentieth-host`,
commit 143e550a), which third-host verified the 119th kit 3 (closeout
chain audit of the 22-commit window (6ea5319d, b77e442a]). With the
120th kit 3's own target chain this makes the window chain-audit
content fourth-host verified. Making the internal re-execution chain
runnable on this host required mirroring the prereg chain 112th-118th
(25 blob pins, all exact).

## Layers

- **[0] Input integrity**: the 120th kit 3's five published files
  (script, output, audit-logs, README, session log) are
  git-blob-sha1-exact at the repo root (5/5 pins, fetched byte-exact
  via the connector), and its own 30-pin check (its 5 pins of the
  119th kit 3's published files plus the 119th kit 3's 25 kit-file
  pins) recounts exact (30/30).
- **[1] Unchanged re-execution**: the published 120th kit 3 script
  re-run twice from the repo root on this host exits 0 both times;
  both runs are byte-identical to the published output (md5
  `dfff782d94d98b127618a11ffa998ed3`, 39 lines) and to each other.
  ~105 s per run; each run internally re-executes the 119th kit 3
  script, which re-executes the five window kit scripts (which
  transitively re-execute the prereg chain 112th-118th). Fourth host
  for the window chain-audit content.
- **[2] Prose-vs-data**: the 119th kit 3's claims embedded in the
  chain recount exactly: 22 window commits / **88 paths** with
  addsSum == stats.additions 22/22; **17 non-kit commits / 63 paths /
  0 n11 paths**; 5 kit commits each exactly 5 files; 25 kit-file
  pins; 5 re-execution entries; 22 timestamps strictly increasing;
  all audited prose phrases are found in the 120th kit 3's published
  bytes.
- **[3] Fourth live re-collection**: all 22 window commits
  re-collected pagination-aware at the 121st-host verification HEAD
  match the 120th kit 3's embedded window exactly (22/22: page
  sizes, stats.additions, complete file lists) and all 22 commit
  timestamps match. 0 raw-null additions entries this time.
- **[4] Negative controls**: a tampered re-collection entry, a
  swapped timestamp pair, a tampered pin, and a tampered
  published-output byte are all detected; no-op replace guards.

## Result

FAILURES: 0. Two consecutive runs byte-identical (deterministic;
~105 s per run, dominated by the internal re-execution chain; all
data embedded, no network at run time).

## Reproduction

```sh
python3 research/experiments/n11-session-closeout-chain-audit-fourth-host-verification-one-hundred-twenty-first-host/scripts/session-closeout-chain-audit-fourth-host-verification-one-hundred-twenty-first-host.py <repo_root>
```

Output: `output/second-host-verification.txt` (md5 `1f8d9000d33649bb16a7fba740ee79b0`, 41 lines), deterministic across runs. Session verification record: `output/audit-logs.txt`.

## Residual risk

The closeout window (b77e442a, current HEAD] remains unaudited until
the next closeout chain audit; it now contains the 120th session's
kits 1-3, this session's kits 1-4, and other-lane commits. The
null-additions connector behavior did not appear in this window's
re-collection but remains an instrument fact to record per
re-collection.
