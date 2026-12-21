# Closeout window structural audit 16 (179th host, nominal at build time)

Structural audit of the closeout window **(19129fa5, fb394c58]** on
`yuubinnkyoku/kyouen-researches` main: **7 commits** landed between
2026-12-07T09:56:49Z (19129fa5, the planar-k2d K1798 addendum, the
audit-15 window end) and 2026-12-07T10:35:50Z (fb394c58, the 177th
host indef-100M battery part 2/2, the HEAD when collection started).
The window before it, (fe5ae07c, 19129fa5], was audited by the 176th
host as audit-15 (same session, published as push f86c02c7 which is
itself inside this window). Audit-only: no measurement, no verdict
consumption; the standard 11x11 empty board remains UNKNOWN.

## Collection (2026-12-07 ~10:41-10:5xZ, this host)

- `list_commits` (date order) from the HEAD at collection start
  (fb394c58) back to the boundary commit 19129fa5 (excluded):
  7 commits. The window end was pinned at fb394c58; commits landing
  during the audit belong to the next window (fb394c58, new HEAD].
- `get_commit detail=stats` for all 7 commits, paginated (30 files
  per page; no commit in this window exceeds one page, the loop
  still paginated and recorded it): per-file (filename, status,
  additions, deletions) for all 64 paths. 60 paths status-added,
  4 status-modified (c8e6ee15: 1; ad7b1e79: 3), 0 removed;
  deletions total 7.
- **Blob-level verification at 100% coverage: all 64 changed
  paths** (60 added + 4 modified) were fetched at their pinned
  commit SHA via `get_file_contents` and their git blob sha1
  recomputed locally with the same pure-JS SHA-1 as audit-15
  (self-tested on four vectors there; the implementation is
  unchanged and re-verified by the census agreement below).

## Findings (all machine-checked; gates in output/structural-audit.txt)

1. **addsSum == stats.additions: 7/7 exact; deletions 7/7 exact.**
   Window additions total **4,800**, deletions **7**, paths 64;
   status counts added 60 / modified 4 / removed 0.
2. **Raw-null additions: 0 files** (every changed path transported
   and sha-verified; no fetch errors, no schema errors).
3. **Timestamp chain: 0 reversals, 0 ties** (strictly increasing,
   c8e6ee15 09:58:25Z -> fb394c58 10:35:50Z).
4. **0 merge-message commits: the window is linear** (method:
   commit message prefix; get_commit does not return parents -
   standing convention, disclosed).
5. **Multi-experiment-namespace commits: 0.**
6. **Blob census: 64/64 git blob sha1 exact matches** (local
   pure-JS SHA-1 == connector banner sha; **239,945 bytes
   verified**), including the 4 modified paths. For all 60 added
   files the fetched line count == stats additions (**60/60**);
   for the 4 modified files line-count equality does not apply
   (additions counts only new lines) and is disclosed, not gated.
7. Log-less commits: 4 (the planar-k2d witness/evidence publishes
   and the 177th battery part 1/2, whose logs land in a later
   commit of the same lane; the standing legal lane pattern,
   disclosed, not gated).

## Verification kit

- `scripts/closeout-window-structural-audit-16-one-hundred-seventy-ninth-host.py`
  recomputes gates 1-11 from the published data file
  (`output/window-audit-data-179.json`) only: 4 runs
  byte-identical (md5 660c5d9f846dad57f5b868a23ec08b3f), rc=0,
  FAILURES: 0.
- Negative controls (in-memory tamper, `--tamper=T1..T5`), all
  measured before this README was pinned: T1 (flip a census blob
  sha) fires gates 3.1, 8.1, 11.4, 11.6; T2 (bump a
  stats.additions) fires gates 2.1, 2.3, 11.3; T3 (swap two commit
  dates) fires gate 4.1; T4 (drop the last census record, an added
  file in this window) fires gates 7.1, 8.1, 9.1, 10.1, 11.6; T5
  (bump the pinned byte total) fires gate 10.1. All controls rc=1.

## Honest limits

- Blob verification covers all **changed** paths (added and
  modified); this window has no removed paths (0), so coverage is
  complete at 100% of changed paths.
- `get_commit` does not return parents, so chain order is the
  `list_commits` date order (the standing convention); merge
  detection is by commit message prefix only (disclosed above).
- The connector paginates commit files at 30 per page (pitfall
  found and documented by audit-15); the collection loop paginated
  every commit to a short page. No commit in this window needed a
  second page (largest: 24 files).
- The window end was pinned at fb394c58 (HEAD at collection
  start); commits landing during the audit belong to the next
  window (fb394c58, new HEAD].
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
