# n11 124th host (audit-only), kit 3: fifth-host verification of the 121st kit 3 (114th closeout window pagination re-audit chain)

Experiment date: 2026-12-05. Long-term lane, 124th host execution,
third kit of the session, audit-only profile identical to hosts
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

Fifth-host verification of the 121st host's kit 3 (namespace
`n11-connector-get-commit-pagination-audit-114th-window-fourth-host-verification-one-hundred-twenty-first-host`,
commit 7e399566), the 121st host's second-host verification of the
120th kit 2 (114th closeout window pagination re-audit). The 121st
kits 1-4 had never had their scripts re-executed on a second host:
the 123rd host's window audit (adf63123, 7c2d793c] verified their
commit structure and timestamps only. This kit closes that gap for
kit 3: with its target chain (120th k2 -> 119th k2 -> 118th k2)
the 114th-window pagination-audit content is now fifth-host
verified (after the 118th, 119th, 120th and 121st hosts).

## Layers

- **[0] Input integrity**: 21 git blob sha1 pins verified at the
  repo root: the 121st kit 3's five published files, the 120th kit
  2's five, the 119th kit 2's five, the 118th kit 2's five, and
  the 114th closeout output (cd5dee64...). All 21 pins are
  published in the kit script, so any future host can rebuild the
  exact mirror from the pin list alone.
- **[1] Self-claim recount**: the 121st kit 3's five published
  files recount exactly (script md5 `45e2dd66...` / 265 lines,
  output md5 `cec8c04a...` / 38 lines); its embedded claims
  recount exactly (5 pins, the 120th kit 2's published output md5
  `d3b3a6cc...` / 40 lines, 11 live entries with per-entry
  addsSum == stats.additions 11/11 over 84 paths, 1 raw-null
  entry), all read from the pinned script loaded as a module, no
  transcription.
- **[2] Unchanged re-execution**: the 121st kit 3 script re-runs
  twice from the repo root, both runs exit 0 and both are
  byte-identical to its published output (md5 `cec8c04a...` / 38
  lines). Fifth host for the 114th-window pagination-audit
  content; each run cascades (120th k2 x2 -> 119th k2 x2 -> 118th
  k2 x2, eight leaf runs) at ~1 s per run on this profile, so the
  x2 embed is safe within the 300 s bash cap.
- **[3] Fifth live re-collection**: the 11 window commits
  (multi-page ea86bc9d [30, 5] and ten single-page controls)
  re-collected pagination-aware at the 124th-host verification
  HEAD match the 121st kit 3's embedded RECOL4 exactly (11/11:
  page sizes, stats.additions, complete file lists); the raw-null
  set is identical (1 markdown entry, K1656-four-row-q8-mu-
  values.md in ea86bc9d).
- **[4] Negative controls**: a tampered re-collection entry, a
  tampered pin and a tampered published-output byte are all
  detected; no-op guards hold.

## Result

FAILURES: 0. Two consecutive kit runs byte-identical
(deterministic; ~2 s per run; all data embedded, no network at run
time).

## Provenance note

This is the third kit of a session that suffered the fourth
documented workspace reset (see the 124th host kit 2's README and
audit-logs for the incident record). The kit 3 mirror (21 files)
was fetched fresh after the reset via the connector API and
verified blob-exact before kit generation; the fifth live
re-collection was performed at the post-reset verification HEAD
(b54339af, 2026-12-05) with the same pagination-aware procedure
as the 118th-121st hosts (page through get_commit until a page
returns fewer than 30 files).

## Verdict-neutral statement

This kit audits observation-instrument integrity and published
path counts only; no measurement was made and none is claimed.
The 11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-connector-get-commit-pagination-audit-114th-window-fifth-host-verification-one-hundred-twenty-fourth-host/scripts/connector-get-commit-pagination-audit-114th-window-fifth-host-verification-one-hundred-twenty-fourth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `247be4a856047f1f3479bd44dd52d202`, 46 lines), deterministic
across runs (~2 s per run). Session verifications are recorded in
`output/audit-logs.txt`.

## Residual risk

The 121st kit 3 chain is now fifth-host verified with its full
mirror closure published. The 121st kits 1, 2 and 4 (7ce6afc6,
dad6fe2a, 50ffc1d8) remain the outstanding unre-executed kit
scripts of the 121st session, plus the measurement rows (13758
gate battery 50, 14103 WIN 11, 14103 LOSS+fresh 648/650, 16513
651-703) which still await a measurement host.
