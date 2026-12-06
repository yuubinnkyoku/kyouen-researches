# 2026-12-06 n11 long-term lane, 149th host, kit 4: second-host verification of the 148th host kit 1 (closeout chain audit of (2f90acb9, a630ca6c])

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and all closure classes UNKNOWN at all times.
No verdict consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner. Audit-only kit: no
game-theoretic measurement was made and none is claimed.

## What this kit did

Third-host coverage of the 148th host kit 1 (commit 2ccc042c), the
second-host verification of the 147th host kit 1 (closeout chain
structural audit of the fixed window (2f90acb9, a630ca6c], 139 commits
/ 746 path-instances / 961-entry ancestry / 21 kit README blob pins).

1. Mirrored the 148th kit 1 payload (4 kit files) and its session log
   from main; all 5 MANIFEST entries sha256-exact (README 357bbbf1...,
   driver 65458f31..., output 301c17bd..., live-recol-148.json
   f786e846..., log d8b6e47e...; MANIFEST self-hash f16ec418...
   pinned from this host's fetch).
2. Re-ran the unchanged 148th driver twice from the 147th kit 1 mirror
   (147th session log provided): rc=0 x2, byte-identical,
   byte-identical to the published capture. All 148th gates reproduce
   on a third host.
3. Fresh live re-collection at collection HEAD 0f4e1c30 (this host's
   kit 3 commit; the 148th collected at 451ff71a, the 147th at
   998ed63f): head walk 1326 positions (14 pages x 100, sha-scoped),
   tail walk 1100 positions sha-scoped from cf0a0a17 (11 pages x 100),
   139 get_commit detail=stats perPage=100 (max 95 files, no second
   page; commit 3f8de0b9 carries an empty file list in both
   collections), 139 sha-scoped list_commits perPage=2, 21 kit
   READMEs x 2 refs with local git-blob-sha1. Shipped as
   output/live-recol-149-kit4.json (sha256 8ae03acf...,
   323,139 chars).
4. Verifier (scripts/verify-148th-kit1-second-host-one-hundred-forty-ninth-host.py):
   gates [0]-[8] + negative controls T1-T7, FAILURES: 0, two runs
   byte-identical. Published capture output/second-host-verification.txt
   (sha256 7d2ef5d0...).

## Key findings

- Triple agreement (147th embedded DATA / 148th shipped recol / this
  host's fresh recol) on every dimension: chain order, 139 commit
  records with 746 path-instances, 139 parents, 961-entry ancestry,
  21 blob pins.
- The fresh raw commit records equal the shipped ones with zero
  normalization: the falsy-field omission pattern was identical in
  both collection sessions (experimental fact; comparators stay raw).
- The head-walk offset method: with the collection HEAD 26 commits
  deeper than the 148th's, the fresh walk is shipped 26 positions
  longer (1326) so its suffix [26,1326) covers the full 1300-position
  148th walk; the window sits at [35,174), the bound at 174,
  998ed63f at 34, 451ff71a at 26.
- With this kit, every kit published by the 147th and 148th host
  sessions (147th kits 1-3, 148th kits 1-3) has second-host coverage;
  the 149th session's own kits 1-3 are second-hosts of 147th kit 2,
  148th kit 2, and 148th kit 3 respectively.

## Resume (next session)

- The second-host coverage chain now runs: 147th kits 1-3 (covered by
  148th kit 1, 148th kit 2, 149th kit 1), 148th kits 1-3 (covered by
  this kit, 149th kit 2, 149th kit 3). New gaps will be opened by any
  kit published after this one; check the latest main for new
  experiment dirs named n11-*-one-hundred-forty-[n]th-host and their
  coverage status.
- 11x11 empty board remains UNKNOWN; no verdict was consumed by any
  kit in this chain. The next math-lane or audit work should resume
  from the latest main HEAD.
