# n11 124th host (audit-only), kit 4: fifth-host verification of the 121st kit 2 (connector get_commit pagination audit chain)

Experiment date: 2026-12-05. Long-term lane, 124th host execution,
fourth kit of the session, audit-only profile identical to hosts
104-123 (no compiler toolchain, no git binary, direct network 403,
python3 only, GitHub via the connector API). No measurements were
made and none are claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone
root {60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

Fifth-host verification of the 121st host's kit 2 (namespace
`n11-connector-get-commit-pagination-audit-fourth-host-verification-one-hundred-twenty-first-host`,
commit dad6fe2a), the 121st host's second-host verification of the
120th kit 1 (the fourth-host verification of the connector
get_commit pagination audit, commit 0fb6b713). The 121st kit 2's
script had never been re-executed on a second host: the 123rd
host's window audit (adf63123, 7c2d793c] verified its commit
structure and timestamps only, and the 124th host's kit 3 closed
the same gap for the 121st kit 3. This kit closes the gap for
kit 2: with its target chain (120th k1 -> 119th k1 -> 118th k1)
the pagination-audit content is now fifth-host verified (after
the 118th, 119th, 120th and 121st hosts).

## Layers

- **[0] Input integrity**: 23 git blob sha1 pins verified at the
  repo root: the 121st kit 2's five published files, the 120th
  kit 1's five, the 119th kit 1's five plus the 115th/116th/117th
  closeout outputs, and the 118th kit 1's five. All 23 pins are
  published in the kit script, so any future host can rebuild
  the exact mirror from the pin list alone.
- **[1] Self-claim recount**: the 121st kit 2's five published
  files recount exactly (script md5 `1465029f...` / 272 lines,
  output md5 `91c635af...` / 37 lines); its embedded claims
  recount exactly (5 pins, the 120th kit 1's published output md5
  `673c7d7a...` / 39 lines, 6 live entries with per-entry
  addsSum == stats.additions 6/6 over 255 paths, 3 raw-null
  entries), all read from the pinned script loaded as a module,
  no transcription. Its deeper prose claim (the audited set at
  34 commits / 469 paths) is re-verified through the layer [2]
  re-execution, whose own [2] layer recounts it from the 119th
  kit 1's orig_commit_table.
- **[2] Unchanged re-execution**: the 121st kit 2 script re-runs
  twice from the repo root, both runs exit 0 and both are
  byte-identical to its published output (md5 `91c635af...` / 37
  lines). Fifth host for the pagination-audit content; each run
  cascades (120th k1 x2 -> 119th k1 x2 -> 118th k1 x2, eight
  leaf runs) at ~1 s per run on this profile, so the x2 embed is
  safe within the 300 s bash cap.
- **[3] Fifth live re-collection**: the same six commits
  (multi-page 70f5d345 [30,30,30,30,30,30,2], 0bb735da [30,6],
  d297d74d [30,3] and single-page controls 4a3ae64b / e76848be /
  c158558e) re-collected pagination-aware at the 124th-host
  verification HEAD match the 121st kit 2's embedded RECOL4
  exactly (6/6: page sizes, stats.additions, complete file
  lists); the raw-null set is identical (3 binary .npy entries
  of 0bb735da; null -> 0 normalization as disclosed by the
  chain).
- **[4] Negative controls**: a tampered re-collection entry, a
  tampered pin and a tampered published-output byte are all
  detected; no-op guards hold.

## Result

FAILURES: 0. Two consecutive kit runs byte-identical
(deterministic; ~2 s per run; all data embedded, no network at run
time).

## Provenance note

This is the fourth kit of a session that suffered the fourth
documented workspace reset (see the 124th host kit 2's README and
audit-logs for the incident record). The kit 4 mirror (23 files)
was fetched fresh after the reset via the connector API and
verified blob-exact before kit generation; the fifth live
re-collection was performed at the post-reset verification HEAD
(656c2e3b, 2026-12-05) with the same pagination-aware procedure
as the 118th-121st hosts (page through get_commit until a page
returns fewer than 30 files).

## Verdict-neutral statement

This kit audits observation-instrument integrity and published
path counts only; no measurement was made and none is claimed.
The 11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-connector-get-commit-pagination-audit-fifth-host-verification-one-hundred-twenty-fourth-host/scripts/connector-get-commit-pagination-audit-fifth-host-verification-one-hundred-twenty-fourth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `129398272a9e78358b7b75066b26bb7a`, 48 lines), deterministic
across runs (~2 s per run). Session verifications are recorded in
`output/audit-logs.txt`.

## Residual risk

The 121st kit 2 chain is now fifth-host verified with its full
mirror closure published. The 121st kits 1 and 4 (7ce6afc6,
50ffc1d8) remain the outstanding unre-executed kit scripts of the
121st session, plus the measurement rows (13758 gate battery 50,
14103 WIN 11, 14103 LOSS+fresh 648/650, 16513 651-703) which
still await a measurement host.
