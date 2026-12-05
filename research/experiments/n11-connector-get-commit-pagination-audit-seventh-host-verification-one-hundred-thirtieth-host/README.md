# n11 130th host (audit-only), kit 3: seventh-host verification of the 126th kit 3 (pagination-audit chain)

Experiment date: 2026-12-05. Long-term lane, 130th host execution,
third kit of the session (renumbered from 129th after a host-number
collision with a parallel lane's commit 92db738d; this session's
first kit was published as c5d78185, the second as a3a5f5da),
audit-only profile identical to hosts 104-129 (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements were made and none are
claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone
root {60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

Seventh-host verification of the 126th host's kit 3 (namespace
`n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-twenty-sixth-host`,
commit 45732d77), the 126th host's sixth-host verification of the
124th kit 4 (the 121st kit 2 fifth-host verification chain of the
118th k1 window audit's 6-commit / 255-path re-collection set). The
126th kit 3 script had never been re-executed on a second host.
This kit closes that gap: with its target chain (124th k4 -> 121st
k2 -> 120th k1 -> 119th k1 -> 118th k1) the pagination-audit content
is now seventh-host verified (after the 118th, 119th, 120th, 121st,
124th and 126th hosts).

## Layers

- **[0] Input integrity**: 33 git blob sha1 pins verified at the
  repo root: the 126th kit 3's five published files plus its 28
  embedded pins (the 124th kit 4's five, the 121st kit 2's five,
  the 120th kit 1's five, the 119th kit 1's five, the 118th kit
  1's five, and the 115th/116th/117th closeout outputs). All 33
  pins are published in the kit script, so any future host can
  rebuild the exact mirror from the pin list alone.
- **[1] Self-claim recount**: the 126th kit 3's five published
  files recount exactly (script md5 `be73fc86...` / 398 lines,
  output md5 `36c2fb8b...` / 53 lines, README md5 `e853553f...` /
  110 lines, audit-logs md5 `9de6717d...` / 99 lines, session log
  md5 `ee1b01d2...` / 74 lines); its embedded claims recount
  exactly (28 pins, each also a 130th-host pin with the same sha,
  the 124th kit 4's published script md5 `d9dbd913...` / 364 lines
  and output md5 `12939827...` / 48 lines, 6 live entries with
  per-entry addsSum == stats.additions 6/6 over 255 paths, 3
  raw-null entries), all read from the pinned script loaded as a
  module, no transcription.
- **[2] Unchanged re-execution**: the 126th kit 3 script re-runs
  twice from the repo root, both runs exit 0 and both are
  byte-identical to its published output (md5 `36c2fb8b...` / 53
  lines). Seventh host for the pagination-audit content; each run
  cascades (124th k4 x2 -> 121st k2 x2 -> 120th k1 x2 -> 119th
  k1 x2 -> 118th k1 x2, sixty-four leaf runs) at ~4 s per run on
  this profile, so the x2 embed is safe within the 300 s bash cap.
- **[3] Eighth live re-collection**: the 6 window commits
  (multi-page 70f5d345 [30, 30, 30, 30, 30, 30, 2] = 182 files,
  0bb735da [30, 6] = 36, d297d74d [30, 3] = 33, and three
  single-page controls) re-collected pagination-aware at the
  130th-host verification HEAD (main, 2026-12-05, 2ed841da at
  collection time) match the 126th kit 3's embedded RECOL7
  exactly (6/6: page sizes, stats.additions, complete file
  lists); the raw-null set is identical (3 binary .npy entries,
  A_q3/A_q5/A_q7.npy in 0bb735da). Embedded-chain consistency:
  RECOL7 also matches the 124th kit 4's embedded RECOL5 exactly
  (6/6) with an identical raw-null set.
- **[4] Negative controls**: tampered re-collection entries (one
  against the fresh RECOL8, one against the embedded RECOL7), a
  tampered pin, a wrong-sha pin and a tampered published-output
  byte are all detected; no-op guards hold.

## Result

FAILURES: 0. Two consecutive kit runs byte-identical
(deterministic; ~8.4 s per run; all data embedded, no network at
run time).

## Provenance note

The kit 3 mirror (33 files) was built from scratch on this host:
the 126th kit 3 script was fetched first and its 28-pin closure
extracted from its PINS constant (regex on the published bytes,
re-read via importlib module load for the kit itself), then all
33 files were fetched fresh via get_file_contents and verified
git-blob-sha1-exact before kit generation. The eighth live
re-collection used the exact sha list re-extracted from the pinned
126th kit 3 module (the session's earlier sha-typo incident in
the kit 2 collection motivated this). The full pin list is
published in the kit script.

## Verdict-neutral statement

This kit audits observation-instrument integrity and published
path counts only; no measurement was made and none is claimed.
The 11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-connector-get-commit-pagination-audit-seventh-host-verification-one-hundred-thirtieth-host/scripts/connector-get-commit-pagination-audit-seventh-host-verification-one-hundred-thirtieth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `1e4dc770ca6c6737d345570623f3cff4`, 63 lines), deterministic
across runs (~8.4 s per run). Session verifications are recorded
in `output/audit-logs.txt`.

## Residual risk

The pagination-audit chain is now seventh-host verified with its
full mirror closure published as a pin list. The 126th session's
kit 4 (db6de505, heavy at ~6.3 min/run, detached execution
required), the 124th session's other kits (b54339af kit 2,
0836487e kit 4) and the 125th session's kit scripts remain
unre-executed on a second host, plus the measurement rows (13758
gate battery 50, 14103 WIN 11, 14103 LOSS+fresh 648/650, 16513
651-703) which still await a measurement host; the 16513 rows
651-703 are claimed by a parallel lane and are not to be
collided with.
