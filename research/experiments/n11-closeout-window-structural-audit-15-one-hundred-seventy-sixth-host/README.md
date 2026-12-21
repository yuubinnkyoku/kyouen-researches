# Closeout window structural audit 15 (176th host, nominal at build time)

Structural audit of the closeout window **(fe5ae07c, 19129fa5]** on
`yuubinnkyoku/kyouen-researches` main: **16 commits** landed between
2026-12-07T09:33:39Z (fe5ae07c, the 171st host kit transport, the
audit-14 window end) and 2026-12-07T09:56:49Z (19129fa5, the
planar-k2d K1798 addendum, the HEAD when collection started). The
window before it, (e648e910, fe5ae07c], was audited by the 175th host
as audit-14. This kit closes the next window named in the 175th
session resume notes. Audit-only: no measurement, no verdict
consumption; the standard 11x11 empty board remains UNKNOWN.

## Collection (2026-12-07 ~09:59-10:11Z, this host)

- `list_commits` (date order) from the HEAD at collection start
  (19129fa5) back to the boundary commit fe5ae07c (excluded):
  16 commits. The window end was pinned at 19129fa5, the HEAD when
  collection started; commits landing during the audit belong to the
  next window (19129fa5, new HEAD].
- `get_commit detail=stats` for all 16 commits, **paginated** (the
  connector returns at most 30 files per page; commit 08d3866e
  carries 56 files and needed 2 pages — the first window where the
  pagination pitfall was hit and recorded; audit-13/14 windows had
  no commit above the page size): per-file (filename, status,
  additions, deletions) for all 153 paths. 150 paths status-added,
  3 status-modified (the first closeout window with modified
  paths), 0 removed; deletions total 10 (all on the 3 modified
  paths of 19129fa5).
- **Blob-level verification at 100% coverage: all 153 changed
  paths** (150 added + 3 modified) were fetched at their pinned
  commit SHA via `get_file_contents` and their git blob sha1
  recomputed locally with a pure-JS SHA-1. The implementation was
  self-tested before use on four vectors: sha1("abc") =
  a9993e36..., sha1("") = da39a3ee..., git-blob("") = e69de29b...,
  and git-blob("what is up, doc?") = bd9dbf5a... (cross-checked
  against python hashlib on this host; the fourth vector was also
  confirmed against the real-world blob
  74e6de7a1531d8bb4fdbae91c1f30cb7b92e1789 of the 316-byte
  MANIFEST-sha256 published by fe5ae07c, recomputed locally from
  the lane mount copy). All passed before any census record was
  produced.

## Findings (all machine-checked; gates in output/structural-audit.txt)

1. **addsSum == stats.additions: 16/16 exact; deletions 16/16
   exact.** Window additions total **4,057**, deletions **10**
   (first window with non-zero deletions; all 10 on the 3 modified
   paths of 19129fa5), paths 153; status counts added 150 /
   modified 3 / removed 0.
2. **Raw-null additions: 0 files** (every changed path transported
   and sha-verified; no fetch errors, no schema errors).
3. **Timestamp chain: 0 reversals, 0 ties** (strictly increasing,
   7f01db13 09:44:21Z -> 19129fa5 09:56:49Z).
4. **0 merge-message commits: the window is linear** (method:
   commit message prefix; get_commit does not return parents -
   standing convention, disclosed).
5. **Multi-experiment-namespace commits: 0** (every commit touches
   a single experiment namespace or the knowledge/ lane it names).
6. **Blob census: 153/153 git blob sha1 exact matches** (local
   pure-JS SHA-1 == connector banner sha; **269,204 bytes
   verified**), including the 3 modified paths (first window
   where modified paths are blob-verified end-to-end). For all 150
   added files the fetched line count == stats additions
   (**150/150**); for the 3 modified files line-count equality
   does not apply (additions counts only new lines) and is
   disclosed, not gated.
7. Log-less commits: 13 (the planar-k2d enumeration/witness
   multi-part publishes and this lane's own 175th battery parts
   1/3-2/3b, whose logs land in a later commit of the same lane;
   the standing legal lane pattern, disclosed, not gated).

## Verification kit

- `scripts/closeout-window-structural-audit-15-one-hundred-seventy-sixth-host.py`
  recomputes gates 1-11 from the published data file
  (`output/window-audit-data-176.json`) only: 4 runs
  byte-identical (md5 4c0213ceb6fcedfaf7d4aa5e4cc5fa8d), rc=0,
  FAILURES: 0.
- Negative controls (in-memory tamper, `--tamper=T1..T5`), all
  measured before this README was pinned: T1 (flip a census blob
  sha) fires gates 3.1, 8.1, 11.4, 11.6; T2 (bump a
  stats.additions) fires gates 2.1, 2.3, 11.3; T3 (swap two commit
  dates) fires gate 4.1; T4 (drop the last census record, which is
  a modified path) fires gates 7.1, 8.1, 9.2, 10.1, 11.6; T5 (bump
  the pinned byte total) fires gate 10.1. All controls rc=1.

## Honest limits

- Blob verification covers all **changed** paths (added and
  modified); this window has no removed paths (0), so coverage is
  complete at 100% of changed paths.
- `get_commit` does not return parents, so chain order is the
  `list_commits` date order (the standing convention); merge
  detection is by commit message prefix only (disclosed above).
- The connector paginates commit files at 30 per page; the
  collection loop paginated every commit to a short page (<= 29
  files) and recorded the 56-file commit explicitly. A
  non-paginating collector would have silently undercounted this
  window (pitfall first hit and documented here).
- The window end was pinned at 19129fa5 (HEAD at collection
  start); commits landing during the audit belong to the next
  window (19129fa5, new HEAD].
- The blob sha comparison is against the connector-reported banner
  SHA (the GitHub API blob sha at the pinned commit); it verifies
  content integrity end-to-end for the fetched text but does not
  re-derive the sha from a git checkout on this host (no repo clone
  here; standing disclosure).

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}: all closure classes remain UNKNOWN at all times.
No verdicts consumed; all lane rows remain adoption-pending scratch;
WIN/LOSS rulings belong to the chain owner only. This kit performs no
measurement; nodes/wall_s figures in the audited commits are df-pn
bookkeeping owned by their respective lanes. check.py/build.py not run
on this host (no repo clone; standing disclosure).
