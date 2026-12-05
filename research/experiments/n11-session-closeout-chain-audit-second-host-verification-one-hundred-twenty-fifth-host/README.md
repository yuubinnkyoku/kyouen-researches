# n11 125th host kit 2 (audit-only): second-host verification of the 124th kit 2

Experiment date: 2026-12-05. Long-term lane, 125th host execution,
second kit of the session. Audit-only profile identical to hosts
104-124 (no compiler toolchain, no git binary, direct network 403,
python3 only, GitHub via the connector API). No measurements were
made and none are claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

Second-host verification of the 124th kit 2 (commit b54339af, the
124th host's second-host verification of the 122nd kit 2, commit
441bbe0f). The 124th kit 2 was published seven minutes before this
host's kit 1 push and belongs to the next closeout window
(334b38aa, new HEAD]; its ~6.5 min re-execution had only ever run
on its own host. This kit closes that gap: the full 169-file
mirror closure is published as a pin list, the 124th kit 2's
self-claims are recounted from pinned bytes with no transcription,
and the re-execution is performed detached.

## Layers

- **[0] Input integrity**: 169 git blob sha1 pins verified at the
  repo root: the 124th kit 2's five published files and the 164
  pins its script embeds directly (the 122nd kit 2's five
  published files and the 159 pins that script embeds -- the 117th
  kit 7's five published files, the 23 pins that script embeds,
  the recursive pin closure down through the 116th..112th
  verification chains to the 102nd-host input kits, and the 12
  unpinned kit files its line-sum layer reads). All 169 pins are
  published in the kit script, so any future host can rebuild the
  exact mirror from the pin list alone.
- **[1] Self-claim recount**: the 124th kit 2's five published
  files recount exactly (script md5 `3461ed5f...` / 911 lines,
  output md5 `3c5f146a...` / 41 lines); its embedded claims recount
  exactly (the 122nd kit 2 script md5 `19e33b2e...` / 868 lines,
  output md5 `95c182e1...` / 34 lines; its 164-pin list a
  sha-exact subset of this kit's 169 pins), all parsed from the
  pinned script bytes and recounted with no transcription.
- **[2] Unchanged re-execution**: the 124th kit 2 script re-runs
  once from the repo root, exits 0 and is byte-identical to its
  published output (md5 `3c5f146a...` / 41 lines). The embedded
  re-execution is single by design (~6.5 min per run on this
  1-core profile, its own layer [2] re-executes the 122nd kit 2
  script, which re-executes the 117th kit 7 script, cascading
  through the 116th..112th chains); the x2 determinism evidence is
  the 124th host's original two runs plus this host's two
  standalone detached runs plus this kit's own two publication
  runs, all byte-identical to the published output and recorded in
  `output/audit-logs.txt`.
- **[3] Negative controls**: a tampered pin, a tampered
  published-output byte and a tampered self-claim md5 are all
  detected; no-op replace guards hold.

## Result

FAILURES: 0. Two consecutive kit runs byte-identical
(deterministic; ~6.3 min per run, dominated by the single embedded
re-execution of the 124th kit 2 script; all data embedded, no
network at run time; on this profile the kit must be run detached
-- the 300 s bash cap cannot hold one run).

## Provenance note

A workspace reset hit this session between this host's kit 1 push
and the start of this kit 2 (fifth documented occurrence of this
failure mode): a 120 s-timeout shell command during the
Knowledge-entry verification wiped the sandbox filesystem. Nothing
published was lost -- the 125th host kit 1 was already pushed
(commit 71bbb84e), its fetch-back verified 5/5 byte-equal before
the reset, and its Knowledge entry saved. This kit 2 was then built
entirely from published bytes: the pin list re-extracted from the
published 124th kit 2 script, all 169 mirror files re-fetched and
re-verified blob-exact, and every run performed post-reset. No
in-flight evidence predates the reset; the full incident is
disclosed in `output/audit-logs.txt` Section E.

The 124th kit 2 script now has six byte-identical executions
across two hosts: its host's original two publication runs, this
host's two standalone detached runs, and this kit's two embedded
re-executions. The 122nd kit 2 chain it verifies (and through it
the 117th kit 7 and the 116th..112th verification chains) is
thereby second-host confirmed at every level.

## Verdict-neutral statement

This kit audits session-chain integrity and published arithmetic
only; no measurement was made and none is claimed. The 11x11
empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fifth-host/scripts/session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fifth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `dc427512f3e2d40bdba017bf4d863761`, 41 lines), deterministic
across runs; on this profile run it detached (~6.3 min per run,
over the 300 s bash cap). Session verifications are recorded in
`output/audit-logs.txt`.

## Residual risk

The 124th kit 2's re-execution determinism now rests on six
byte-identical executions across two hosts (its host's two, this
host's two standalone plus two embedded). The heavy cascade kits
below it (the 122nd kit 2, the 117th kit 7, the 116th..112th
chains) are pinned and recounted transitively through the embedded
re-execution but not re-executed standalone on this host. The
measurement rows (13758 gate battery 50, 14103 WIN 11, 14103
LOSS+fresh 648/650, 16513 651-703) still await a measurement host.
The next closeout window (334b38aa, new HEAD] contains the 124th
kit 2, this host's kit 1 and this kit 2 and remains unaudited
until the following closeout chain audit.
