# n11 134th host (audit-only), kit 1: third-host re-execution of the 124th kit 4, sixth live re-collection, and first independent recount of the 133rd kit 3

Experiment date: 2026-12-05. Long-term lane, 134th host execution,
first kit of the session. Audit-only profile identical to hosts
104-133 (no compiler toolchain, no git binary, direct network 403,
python3 + node, GitHub via the connector API). No measurements
were made and none are claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone
root {60,27}, third move {100,108}, and every closure class
(12643, 13758, 14103, 16513 included) are UNKNOWN at all times.
No verdict is consumed, all rows are adoption-pending scratch,
WIN/LOSS adjudication belongs to the chain owner, nodes/wall_s
are df-pn bookkeeping.**

## Scope and provenance of scope

This kit was built as a second-host verification of the 124th
kit 4 (commit `0836487e`, the 124th host's fifth-host
verification of the 121st kit 2, commit dad6fe2a, the 121st
host's second-host verification of the 120th kit 1, the
fourth-host verification of the connector get_commit pagination
audit, commit 0fb6b713). While it was being built, the parallel
133rd host published its kit 3 (commit `9414eee0`, 2026-12-05
16:46:27Z), which already re-executed the 124th kits 2 and 4
unchanged. Rather than duplicate the second-host claim, this kit
is published under its honest additive scope:

1. a **third-host** unchanged re-execution of the 124th kit 4
   script (independent of both earlier hosts);
2. the **sixth live re-collection** of the six audited commits
   (pagination-aware, at this host's verification HEAD), which
   the 133rd kit 3 does not contain;
3. the **first independent recount** of the 133rd kit 3's
   published self-claims.

## Layers

- **[0] Input integrity**: 42 git blob sha1 pins verified at the
  repo root: the 124th kit 4's five published files, the 133rd
  kit 3's nine published files, the 124th kit 2's five published
  files, and the 23 pins the 124th kit 4's script embeds (the
  121st kit 2's five published files, the 120th kit 1's five,
  the 119th kit 1's five plus the 115th/116th/117th closeout
  outputs, and the 118th kit 1's five). All 42 pins are
  published in the kit script, so any future host can rebuild
  the exact mirror from the pin list alone.
- **[1] Self-claim recount (124th kit 4)**: its five published
  files recount exactly (script md5 `d9dbd913...` / 364 lines,
  output md5 `12939827...` / 48 lines); its embedded claims
  recount exactly (23 pins, the 121st kit 2's script md5
  `1465029f...` / 272 lines and output md5 `91c635af...` / 37
  lines against the pinned bytes, 6 live entries with per-entry
  addsSum == stats.additions 6/6 over 255 paths, 3 raw-null
  entries), all read from the pinned script loaded as a module,
  no transcription.
- **[2] Unchanged re-execution (third host)**: the 124th kit 4
  script re-runs twice from the repo root, both runs exit 0 and
  both are byte-identical to its published output (md5
  `12939827...` / 48 lines). Third host for the 124th kit 4
  script (after the 124th host's own two publication runs and
  the 133rd kit 3's two runs), seventh host for the
  pagination-audit content (118th, 119th, 120th, 121st, 124th,
  133rd, 134th); each run cascades (121st kit 2 x2 -> 120th kit
  1 x2 -> 119th kit 1 x2 -> 118th kit 1 x2, sixteen leaf runs)
  at seconds per run on this profile.
- **[3] First independent recount of the 133rd kit 3**: its
  MANIFEST-sha256 entries recount 8/8; its embedded
  K2_PUB_SHA256 (5) and K4_PUB_SHA256 (5) recount against the
  pinned bytes; its K2/K4 published-output md5 and line-count
  claims recount; its pin-count claims (164/23) recount via its
  own extract_pins on the pinned scripts; its retained run
  captures are byte-identical to the respective published
  outputs (k2-run1/2 == the 124th kit 2's published output md5
  `3c5f146a...` / 41 lines, k4-run1/2 == the 124th kit 4's
  published output); and its k4-pin claim (23/23) re-verifies
  against this host's independently constructed mirror. NOT
  re-verified here and still single-host: the 133rd kit 3's k2
  164-pin mirror re-check and its k2/k4 re-executions
  themselves (the k4 re-execution is independently re-performed
  by layer [2] of this kit; the k2 re-executions remain carried
  over).
- **[4] Sixth live re-collection**: the same six commits
  (multi-page 70f5d345 [30,30,30,30,30,30,2], 0bb735da [30,6],
  d297d74d [30,3] and single-page controls 4a3ae64b / e76848be /
  c158558e) re-collected pagination-aware at the 134th-host
  verification HEAD match both the 124th kit 4's RECOL5 and the
  121st kit 2's RECOL4 exactly (6/6 each: page sizes,
  stats.additions, complete file lists); the raw-null set is
  identical (3 binary .npy entries of 0bb735da; null -> 0
  normalization as disclosed by the chain).
- **[5] Negative controls**: a tampered re-collection entry, a
  tampered pin, a tampered published-output byte and a tampered
  raw-null entry are all detected; no-op guards hold.

## Result

FAILURES: 0. Two consecutive kit runs byte-identical
(deterministic; ~4 s per run; all data embedded, no network at
run time). The 124th kit 4 script now has six byte-identical
executions across three hosts (its own two publication runs,
the 133rd kit 3's two runs, this host's two standalone runs,
plus this kit's two embedded re-executions per run).

## Mirror provenance

The mirror was rebuilt from pin lists alone: the 23 pins
extracted from the 124th kit 4's published script (loaded as a
module, no transcription) plus its five published files, the
133rd kit 3's nine published files (fetched after its commit
landed mid-build), and the 124th kit 2's five published files;
every path fetched at main via the connector API and
git-blob-sha1-verified locally (42/42; the kit 4 published-file
shas cross-checked against the connector's directory listings
and download SHAs, 5/5). The 124th kit 4 script was re-run
UNCHANGED twice standalone before kit generation: both exit 0,
byte-identical to the published output and to each other
(~8 s and ~2 s wall). Captures published as
`output/run1-124k4-unchanged-rerun.out` and
`output/run2-124k4-unchanged-rerun.out`.

## Verdict-neutral statement

This kit audits observation-instrument integrity and published
path counts only; no measurement was made and none is claimed.
The 11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host/scripts/connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-thirty-fourth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `4780d3deec6de7e7017b97773667b429`, 70 lines), deterministic
across runs (~4 s per run). Session verifications are recorded in
`output/audit-logs.txt`.

## Residual risk

The 124th kit 4 chain is third-host verified with its full
42-pin mirror closure published. The 133rd kit 3 is now
second-host recounted except its k2 164-pin mirror re-check and
its k2/k4 re-executions (single-host; the k4 re-execution is
covered by this kit's layer [2]). The 125th kit script
(`71bbb84e`) remains the carried-over unre-executed kit script
of the audit lane, plus the 121st kits 1 and 4 (7ce6afc6,
50ffc1d8). The class-16513 segment is 53/53 resolved in
third-impl premeasure scratch (131st + 133rd hosts, rows
651-703); gate confirmation awaits a compiler host and chain
insertion awaits the chain owner. The next closeout window
remains (82cd61b6, next HEAD].
