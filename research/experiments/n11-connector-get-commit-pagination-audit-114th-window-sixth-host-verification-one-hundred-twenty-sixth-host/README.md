# n11 126th host (audit-only), kit 2: sixth-host verification of the 124th kit 3 (114th closeout window pagination re-audit chain)

Experiment date: 2026-12-05. Long-term lane, 126th host execution,
second kit of the session, audit-only profile identical to hosts
104-125 (no compiler toolchain, no git binary, direct network 403,
python3 only, GitHub via the connector API). No measurements were
made and none are claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone
root {60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

Sixth-host verification of the 124th host's kit 3 (namespace
`n11-connector-get-commit-pagination-audit-114th-window-fifth-host-verification-one-hundred-twenty-fourth-host`,
commit 656c2e3b), the 124th host's fifth-host verification of the
121st kit 3 (114th closeout window pagination re-audit). The 124th
kit 3 script had never been re-executed on a second host: the 126th
host's kit 1 window audit (334b38aa, 0836487e] verified its commit
structure and timestamps only. This kit closes that gap: with its
target chain (121st k3 -> 120th k2 -> 119th k2 -> 118th k2) the
114th-window pagination-audit content is now sixth-host verified
(after the 118th, 119th, 120th, 121st and 124th hosts).

## Layers

- **[0] Input integrity**: 26 git blob sha1 pins verified at the
  repo root: the 124th kit 3's five published files plus its 21
  embedded pins (the 121st kit 3's five, the 120th kit 2's five,
  the 119th kit 2's five, the 118th kit 2's five, and the 114th
  closeout output). All 26 pins are published in the kit script,
  so any future host can rebuild the exact mirror from the pin
  list alone.
- **[1] Self-claim recount**: the 124th kit 3's five published
  files recount exactly (script md5 `25ed3262...` / 351 lines,
  output md5 `247be4a8...` / 46 lines); its embedded claims
  recount exactly (21 pins, each also a 126th-host pin with the
  same sha, the 121st kit 3's published script md5 `45e2dd66...` /
  265 lines and output md5 `cec8c04a...` / 38 lines, 11 live
  entries with per-entry addsSum == stats.additions 11/11 over 84
  paths, 1 raw-null entry), all read from the pinned script loaded
  as a module, no transcription.
- **[2] Unchanged re-execution**: the 124th kit 3 script re-runs
  twice from the repo root, both runs exit 0 and both are
  byte-identical to its published output (md5 `247be4a8...` / 46
  lines). Sixth host for the 114th-window pagination-audit
  content; each run cascades (121st k3 x2 -> 120th k2 x2 -> 119th
  k2 x2 -> 118th k2 x2, sixteen leaf runs) at ~2 s per run on this
  profile, so the x2 embed is safe within the 300 s bash cap.
- **[3] Sixth live re-collection**: the 11 window commits
  (multi-page ea86bc9d [30, 5] and ten single-page controls)
  re-collected pagination-aware at the 126th-host verification
  HEAD (9ebd0e78, the 126th host kit 1's own commit) match the
  124th kit 3's embedded RECOL5 exactly (11/11: page sizes,
  stats.additions, complete file lists); the raw-null set is
  identical (1 markdown entry, K1656-four-row-q8-mu-values.md in
  ea86bc9d).
- **[4] Negative controls**: a tampered re-collection entry, a
  tampered pin and a tampered published-output byte are all
  detected; no-op guards hold.

## Result

FAILURES: 0. Five consecutive kit runs byte-identical
(deterministic; ~3.6 s per run; all data embedded, no network at
run time).

## Provenance note

The kit 2 mirror (26 files) was built from the 124th kit 3's own
pin closure: sixteen pins were already present byte-exact in the
126th host's kit-1 mirror, the remaining ten (the 124th kit 3's
five published files and the 121st kit 3's five) were fetched
fresh via the connector API; all 26 verified blob-exact before
kit generation. The sixth live re-collection was performed at the
126th-host verification HEAD (9ebd0e78, 2026-12-05) with the same
pagination-aware procedure as the 118th-124th hosts (page through
get_commit until a page returns fewer than 30 files).

## Verdict-neutral statement

This kit audits observation-instrument integrity and published
path counts only; no measurement was made and none is claimed.
The 11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-connector-get-commit-pagination-audit-114th-window-sixth-host-verification-one-hundred-twenty-sixth-host/scripts/connector-get-commit-pagination-audit-114th-window-sixth-host-verification-one-hundred-twenty-sixth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `f36c79cac33adc8108ed11a71f3feb36`, 51 lines), deterministic
across runs (~3.6 s per run). Session verifications are recorded in
`output/audit-logs.txt`.

## Residual risk

The 114th-window pagination-audit chain is now sixth-host verified
with its full mirror closure published as a pin list. The 124th
session's other kits (b54339af kit 2, 0836487e kit 4) and the 125th
session's kit scripts remain unre-executed on a second host, plus
the measurement rows (13758 gate battery 50, 14103 WIN 11, 14103
LOSS+fresh 648/650, 16513 651-703) which still await a measurement
host.
