# n11 126th host (audit-only), kit 3: sixth-host verification of the 124th kit 4 (connector get_commit pagination-audit chain)

Experiment date: 2026-12-05. Long-term lane, 126th host execution,
third kit of the session, audit-only profile identical to hosts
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

Sixth-host verification of the 124th host's kit 4 (namespace
`n11-connector-get-commit-pagination-audit-fifth-host-verification-one-hundred-twenty-fourth-host`,
commit 0836487e), the 124th host's fifth-host verification of the
121st kit 2 (connector get_commit pagination audit). The 124th
kit 4 script had never been re-executed on a second host: the
126th host's kit 1 window audit (334b38aa, 0836487e] verified its
commit structure and timestamps only. This kit closes that gap:
with its target chain (121st k2 -> 120th k1 -> 119th k1 -> 118th
k1) the pagination-audit content is now sixth-host verified
(after the 118th, 119th, 120th, 121st and 124th hosts).

## Layers

- **[0] Input integrity**: 28 git blob sha1 pins verified at the
  repo root: the 124th kit 4's five published files plus its 23
  embedded pins (the 121st kit 2's five, the 120th kit 1's five,
  the 119th kit 1's five plus the 115th/116th/117th closeout
  outputs, and the 118th kit 1's five). All 28 pins are published
  in the kit script, so any future host can rebuild the exact
  mirror from the pin list alone.
- **[1] Self-claim recount**: the 124th kit 4's five published
  files recount exactly (script md5 `d9dbd913...` / 364 lines,
  output md5 `12939827...` / 48 lines); its embedded claims
  recount exactly (23 pins, each also a 126th-host pin with the
  same sha, the 121st kit 2's published script md5 `1465029f...` /
  272 lines and output md5 `91c635af...` / 37 lines, 6 live
  entries with per-entry addsSum == stats.additions 6/6 over 255
  paths, 3 raw-null entries), all read from the pinned script
  loaded as a module, no transcription.
- **[2] Unchanged re-execution**: the 124th kit 4 script re-runs
  twice from the repo root, both runs exit 0 and both are
  byte-identical to its published output (md5 `12939827...` / 48
  lines). Sixth host for the pagination-audit content; each run
  cascades (121st k2 x2 -> 120th k1 x2 -> 119th k1 x2 -> 118th
  k1 x2, sixteen leaf runs) at ~2 s per run on this profile, so
  the x2 embed is safe within the 300 s bash cap.
- **[3] Sixth live re-collection**: the six audited commits
  (multi-page 70f5d345 [30,30,30,30,30,30,2], 0bb735da [30,6],
  d297d74d [30,3] and single-page controls 4a3ae64b / e76848be /
  c158558e) re-collected pagination-aware at the 126th-host
  verification HEAD (d650ce60, 2026-12-05) match the 124th kit
  4's embedded RECOL5 exactly (6/6: page sizes, stats.additions,
  complete file lists over 255 paths); the raw-null set is
  identical (3 binary .npy entries of 0bb735da).
- **[4] Negative controls**: a tampered re-collection entry, a
  tampered pin and a tampered published-output byte are all
  detected; no-op guards hold.

## Result

FAILURES: 0. Five consecutive kit runs byte-identical
(deterministic; ~4 s per run; all data embedded, no network at
run time).

## Provenance note

The kit 3 mirror (28 files) was built from the 124th kit 4's own
pin closure: eighteen pins were already present byte-exact in the
126th host's earlier mirrors (kit 1 and kit 2), the remaining ten
(the 124th kit 4's five published files and the 121st kit 2's
five) were fetched fresh via the connector API; all 28 verified
blob-exact before kit generation. The sixth live re-collection
was performed at the 126th-host verification HEAD (d650ce60,
2026-12-05) with the same pagination-aware procedure as the
118th-124th hosts (page through get_commit until a page returns
fewer than 30 files).

## Verdict-neutral statement

This kit audits observation-instrument integrity and published
path counts only; no measurement was made and none is claimed.
The 11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-twenty-sixth-host/scripts/connector-get-commit-pagination-audit-sixth-host-verification-one-hundred-twenty-sixth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `36c2fb8b08c9d637d3468a91a42def39`, 53 lines), deterministic
across runs (~4 s per run). Session verifications are recorded in
`output/audit-logs.txt`.

## Residual risk

The connector get_commit pagination-audit chain is now sixth-host
verified with its full mirror closure published as a pin list. The
124th session's kit 2 (b54339af, already second-host verified by
the 125th host kit 2) and the 125th session's kit scripts remain
the outstanding unre-executed kit scripts, plus the measurement
rows (13758 gate battery 50, 14103 WIN 11, 14103 LOSS+fresh
648/650, 16513 651-703) which still await a measurement host.
