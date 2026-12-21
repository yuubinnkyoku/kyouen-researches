# n11 130th host (audit-only), kit 2: seventh-host verification of the 126th kit 2 (114th closeout window pagination re-audit chain)

Experiment date: 2026-12-05. Long-term lane, 130th host execution,
second kit of the session (renumbered from 129th after a
host-number collision with a parallel lane's commit 92db738d; this
session's first kit was published as c5d78185), audit-only profile
identical to hosts 104-129 (no compiler toolchain, no git binary,
direct network 403, python3 only, GitHub via the connector API).
No measurements were made and none are claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone
root {60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

Seventh-host verification of the 126th host's kit 2 (namespace
`n11-connector-get-commit-pagination-audit-114th-window-sixth-host-verification-one-hundred-twenty-sixth-host`,
commit 648ee2b1), the 126th host's sixth-host verification of the
124th kit 3 (114th closeout window pagination re-audit). The 126th
kit 2 script had never been re-executed on a second host. This kit
closes that gap: with its target chain (124th k3 -> 121st k3 ->
120th k2 -> 119th k2 -> 118th k2) the 114th-window pagination-audit
content is now seventh-host verified (after the 118th, 119th, 120th,
121st, 124th and 126th hosts).

## Layers

- **[0] Input integrity**: 31 git blob sha1 pins verified at the
  repo root: the 126th kit 2's five published files plus its 26
  embedded pins (the 124th kit 3's five, the 121st kit 3's five,
  the 120th kit 2's five, the 119th kit 2's five, the 118th kit
  2's five, and the 114th closeout output). All 31 pins are
  published in the kit script, so any future host can rebuild the
  exact mirror from the pin list alone.
- **[1] Self-claim recount**: the 126th kit 2's five published
  files recount exactly (script md5 `33d93a4a...` / 385 lines,
  output md5 `f36c79ca...` / 51 lines, README md5 `3b485aed...` /
  109 lines, audit-logs md5 `c9b659e2...` / 99 lines, session log
  md5 `202f5047...` / 74 lines); its embedded claims recount
  exactly (26 pins, each also a 130th-host pin with the same sha,
  the 124th kit 3's published script md5 `25ed3262...` / 351 lines
  and output md5 `247be4a8...` / 46 lines, 11 live entries with
  per-entry addsSum == stats.additions 11/11 over 84 paths, 1
  raw-null entry), all read from the pinned script loaded as a
  module, no transcription.
- **[2] Unchanged re-execution**: the 126th kit 2 script re-runs
  twice from the repo root, both runs exit 0 and both are
  byte-identical to its published output (md5 `f36c79ca...` / 51
  lines). Seventh host for the 114th-window pagination-audit
  content; each run cascades (124th k3 x2 -> 121st k3 x2 -> 120th
  k2 x2 -> 119th k2 x2 -> 118th k2 x2, thirty-two leaf runs) at
  ~4 s per run on this profile, so the x2 embed is safe within
  the 300 s bash cap.
- **[3] Seventh live re-collection**: the 11 window commits
  (multi-page ea86bc9d [30, 5] and ten single-page controls)
  re-collected pagination-aware at the 130th-host verification
  HEAD (main, 2026-12-05, 2ed841da at collection time) match the
  126th kit 2's embedded RECOL6 exactly (11/11: page sizes,
  stats.additions, complete file lists); the raw-null set is
  identical (1 markdown entry, K1656-four-row-q8-mu-values.md in
  ea86bc9d). Embedded-chain consistency: RECOL6 also matches the
  124th kit 3's embedded RECOL5 exactly (11/11) with an identical
  raw-null set.
- **[4] Negative controls**: tampered re-collection entries (one
  against the fresh RECOL7, one against the embedded RECOL6), a
  tampered pin, a wrong-sha pin and a tampered published-output
  byte are all detected; no-op guards hold.

## Result

FAILURES: 0. Two consecutive kit runs byte-identical
(deterministic; ~8.0 s per run; all data embedded, no network at
run time).

## Provenance note

The kit 2 mirror (31 files) was rebuilt from scratch on this
host: the 126th kit 2 script was fetched first and its 26-pin
closure extracted by loading it as a module (importlib, no
transcription), then all 31 files (the 26 embedded pins plus the
126th kit 2's five published files) were fetched fresh via
get_file_contents and verified git-blob-sha1-exact before kit
generation. A mid-session execution-environment reset wiped the
session work directory after the first mirror build and the first
kit generation; the rebuild reproduced the pre-reset kit script
byte-identically (the pre-RECOL7 generation had md5
`e8a50fdc...` on both sides of the reset) and all kit results
were re-established post-reset. One get_commit call in the live
re-collection used a mistyped sha (58451b11d8b0... instead of
58451b11d8f0...) and failed with "No commit found"; the exact
sha list was then re-extracted from the pinned module and the
collection completed 11/11. Both incidents are disclosed in the
audit log.

## Verdict-neutral statement

This kit audits observation-instrument integrity and published
path counts only; no measurement was made and none is claimed.
The 11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-connector-get-commit-pagination-audit-114th-window-seventh-host-verification-one-hundred-thirtieth-host/scripts/connector-get-commit-pagination-audit-114th-window-seventh-host-verification-one-hundred-thirtieth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `17df052adc8bcf459ebd46474738a428`, 62 lines), deterministic
across runs (~8.0 s per run). Session verifications are recorded
in `output/audit-logs.txt`.

## Residual risk

The 114th-window pagination-audit chain is now seventh-host
verified with its full mirror closure published as a pin list.
The 126th session's other kits (be73fc86 kit 3, db6de505 kit 4
heavy at ~6.3 min/run), the 124th session's other kits (b54339af
kit 2, 0836487e kit 4) and the 125th session's kit scripts remain
unre-executed on a second host, plus the measurement rows (13758
gate battery 50, 14103 WIN 11, 14103 LOSS+fresh 648/650, 16513
651-703) which still await a measurement host; the 16513 rows
651-703 are claimed by a parallel lane and are not to be
collided with.
