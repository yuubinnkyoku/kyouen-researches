# Closeout window structural audit 17 (182nd host, nominal at build time)

Structural audit of the closeout window **(fb394c58, 2a6e821a]** on
`yuubinnkyoku/kyouen-researches` main: **20 commits** landed between
2026-12-07T10:35:50Z (fb394c58, the 177th host indef-100M battery part
2/2, the audit-16 window end) and 2026-12-07T11:43:27Z (2a6e821a, the
181st host audit-16 second-host verification, the HEAD when collection
started). The window before it, (19129fa5, fb394c58], was audited by
the 179th host as audit-16. Audit-only: no measurement, no verdict
consumption; the standard 11x11 empty board remains UNKNOWN.

## Collection (2026-12-07 ~11:44-12:1xZ, this host)

- `list_commits` (date order) from the HEAD at collection start
  (2a6e821a) back to the boundary commit fb394c58 (excluded):
  20 commits. The window end was pinned at 2a6e821a; commits landing
  during the audit belong to the next window (2a6e821a, new HEAD].
- `get_commit detail=stats` for all 20 commits, paginated (30 files
  per page; **edd3b647 = 56 files = 2 pages**, the first multi-page
  commit since the audit-15 pagination pitfall was documented; all
  other commits single-page): per-file (filename, status, additions,
  deletions) for all 199 paths. 185 paths status-added, 14
  status-modified, 0 removed; deletions total 24.
- **Blob-level verification at 100% coverage: all 199 changed
  paths** (185 added + 14 modified) were fetched at their pinned
  commit SHA via `get_file_contents` and their git blob sha1
  recomputed locally with Python hashlib (the same implementation
  the 181st host used for the audit-16 second-host verification;
  independent of the 179th session's pure-JS SHA-1).

## Findings (all machine-checked; gates in output/structural-audit.txt)

1. **addsSum == stats.additions: 20/20 exact; deletions 20/20 exact.**
   Window additions total **10,800**, deletions **24**, paths 199;
   status counts added 185 / modified 14 / removed 0.
2. **Raw-null additions: 0 files** (every changed path transported
   and sha-verified; no fetch errors, no schema errors).
3. **Timestamp chain: 0 reversals, 0 ties** (strictly increasing,
   edd3b647 10:43:14Z -> 2a6e821a 11:43:27Z).
4. **0 merge-message commits: the window is linear** (method:
   commit message prefix; get_commit does not return parents -
   standing convention, disclosed).
5. **Multi-experiment-namespace commits: 0.**
6. **Blob census: 199/199 git blob sha1 exact matches** (local
   Python hashlib == connector banner sha; **616,769 bytes
   verified**), including the 14 modified paths. For all 185
   added files the fetched line count == stats additions
   (**185/185**); for the 14 modified files line-count equality
   does not apply (additions counts only new lines) and is
   disclosed, not gated.
7. Log-less commits: 12 (the 178th battery input/output/script
   pushes whose session log lands in the battery's [3/3] commit,
   the planar-k2d evidence pushes, and the 180th kit pushes whose
   logs ship inside the kit dirs; the standing legal lane
   pattern, disclosed, not gated).

## Self-audit disclosure

This window contains this session's own 181st host publish (2a6e821a,
the audit-16 second-host verification kit) and the 179th audit-16
(3af0034e) which verified the previous window: both are audited here
like any other commit, at the same 100% blob coverage.

## Verification kit

- `scripts/closeout-window-structural-audit-17-one-hundred-eighty-second-host.py`
  recomputes gates 1-11 from the published data file
  (`output/window-audit-data-182.json`) only: 4 runs
  byte-identical (md5 ed2d57a13aed1cdc191ddefc844c1c35), rc=0,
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
  every commit (edd3b647 needed and got 2 pages).
- The window end was pinned at 2a6e821a (HEAD at collection
  start); commits landing during the audit belong to the next
  window (2a6e821a, new HEAD].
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
