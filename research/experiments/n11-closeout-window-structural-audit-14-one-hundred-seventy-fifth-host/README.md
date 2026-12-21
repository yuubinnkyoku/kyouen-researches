# Closeout window structural audit 14 (175th host kit 1, nominal at build time)

Structural audit of the closeout window **(e648e910, fe5ae07c]** on
`yuubinnkyoku/kyouen-researches` main: **7 commits** landed between
2026-12-07T07:42:37Z (0c7eaafb, the 174th host closeout window
structural audit 13) and 2026-12-07T09:33:39Z (fe5ae07c, the 171st
host kit transport, published by this session). The window before it,
(c05e2e41, e648e910], was audited by the 174th host as audit-13.
This kit closes the next window named in the 174th session resume
notes. Audit-only: no measurement, no verdict consumption; the
standard 11x11 empty board remains UNKNOWN.

## Collection (2026-12-07 ~09:45-10:05Z, this host)

- `list_commits` (date order) from the HEAD at collection start
  (fe5ae07c) back to the boundary commit e648e910 (excluded):
  7 commits. The window end was pinned at fe5ae07c, the HEAD when
  collection started; commits landing during the audit belong to the
  next window (fe5ae07c, new HEAD].
- `get_commit detail=stats` for all 7 commits: per-file (filename,
  status, additions, deletions) for all 38 paths. All 7 commits are
  pure-addition commits (deletions 0 on every path; the connector
  omits the deletions key when 0, recorded as 0 with this note).
- **Blob-level verification at 100% coverage: all 38 status-added
  files** were fetched at their pinned commit SHA via
  `get_file_contents` and their git blob sha1 recomputed locally with
  a pure-JS SHA-1. The implementation was self-tested before use on
  four vectors: sha1("abc") = a9993e36..., sha1("") = da39a3ee...,
  git-blob("") = e69de29b..., and a real-world vector (the git blob
  sha1 of the 316-byte MANIFEST-sha256 published by fe5ae07c in this
  window, recomputed = 74e6de7a... = the connector banner SHA). All
  four passed before any census record was produced.

## Findings (all machine-checked; gates in output/structural-audit.txt)

1. **addsSum == stats.additions: 7/7 exact; deletions 7/7 exact
   (both sides 0).** Window additions total **4,445**, deletions 0,
   paths 38; status counts added 38 / modified 0 / removed 0.
2. **Raw-null additions: 0 files** (every added file transported and
   sha-verified; no fetch errors, no schema errors).
3. **Timestamp chain: 0 reversals, 0 ties** (strictly increasing,
   0c7eaafb 07:42:37Z -> fe5ae07c 09:33:39Z).
4. **0 merge-message commits: the window is linear** (method: commit
   message prefix; get_commit does not return parents - standing
   convention, disclosed).
5. **Multi-experiment-namespace commits: 0** (the planar-k2d evidence
   commits 3ce20045/61521de8/d10ae842 all touch only
   planar-k2d-column-exact-20261207).
6. **Blob census: 38/38 git blob sha1 exact matches** (local pure-JS
   SHA-1 == connector banner sha; **228,988 bytes verified**). For
   all 38 added files the fetched line count == stats additions
   (**38/38**).
7. Log-less commits: 3 (the planar-k2d multi-part publishes that
   land their log in a later commit of the same lane; the standing
   legal lane pattern, disclosed, not gated).

## Verification kit

- `scripts/closeout-window-structural-audit-14-one-hundred-seventy-fifth-host.py`
  recomputes gates 1-11 from the published data file
  (`output/window-audit-data-175.json`) only: 4 runs byte-identical,
  rc=0, FAILURES: 0.
- Negative controls (in-memory tamper, `--tamper=T1..T5`), all
  measured before this README was pinned: T1 (flip a census blob sha)
  fires gates 3.1, 8.1, 11.4; T2 (bump a stats.additions) fires
  gates 2.1, 2.3, 11.3; T3 (swap two commit dates) fires gate 4.1;
  T4 (drop a census record) fires gates 7.1, 8.1, 9.1, 10.1; T5 (bump
  the pinned byte total) fires gate 10.1. All controls rc=1.
- Two driver bugs were found and fixed by the fixed-point runs
  before any capture was pinned (honest record): the tamper argument
  parser compared parsed values against unparsed strings, so T2-T5
  initially hit the fail-closed unknown-tamper branch (which itself
  fired correctly, rc=1); after the fix all five controls fire their
  measured gate sets.

## Honest limits

- Blob verification covers all **added** files; this window has no
  modified or removed paths (0/0), so coverage is complete at 100%
  of changed paths, not just added ones.
- `get_commit` does not return parents, so chain order is the
  `list_commits` date order (the standing convention); merge
  detection is by commit message prefix only (disclosed above).
- The window end was pinned at fe5ae07c (HEAD at collection start);
  commits landing during the audit belong to the next window
  (fe5ae07c, new HEAD].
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
(no repo checkout on this host; standing disclosure).
