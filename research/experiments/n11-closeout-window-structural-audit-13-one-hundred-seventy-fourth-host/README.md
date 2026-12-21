# Closeout window structural audit 13 (174th host kit, nominal at build time)

Structural audit of the closeout window **(c05e2e41, e648e910]** on
`yuubinnkyoku/kyouen-researches` main: **17 commits** landed between
2026-12-07T06:07:38Z (e5a9e17a, n11 170th host kit 3 second-host
verification) and 2026-12-07T07:29:52Z (e648e910, K1794 addendum). The
previous audited boundary is c05e2e41 (n11 170th host exploratory 100M
battery); the window before it, (337bffb8, c05e2e41], was audited by the
172nd host as audit-12. This kit closes the next window named in the
172nd session resume notes. Audit-only: no measurement, no verdict
consumption; the standard 11x11 empty board remains UNKNOWN.

## Collection (2026-12-07 ~07:30Z, this host)

- `list_commits` (date order) from HEAD at collection start back to the
  boundary commit c05e2e41 (excluded): 17 commits. The window end was
  pinned at e648e910, the HEAD when collection started; one commit
  (e648e910 itself) landed between the pre-collection HEAD check and the
  collection run and is included as the window end, disclosed here.
- `get_commit detail=stats` for all 17 commits: per-file (filename,
  status, additions, deletions) for all 258 paths (max 77 files per
  commit, single page for all).
- **Blob-level verification at 100% coverage: all 241 status-added
  files** were fetched at their pinned commit SHA via
  `get_file_contents` and their git blob sha1 recomputed locally with a
  pure-JS SHA-1 (self-tested on `abc` / empty-string / canonical
  empty-blob / quick-brown-fox vectors before use; the empty-string
  expectation typo was caught against local `sha1sum` ground truth).
  This upgrades the audit-12 sample design (142/2,202 paths) to a full
  census for this window. 4 upstream rate-limit fetch errors were
  retried successfully; no transport failures remain.

## Findings (all machine-checked; gates in output/structural-audit.txt)

1. **addsSum == stats.additions: 17/17 exact; deletions 17/17 exact.**
   Window additions total **24,462**, deletions **23**, paths **258**;
   status counts added 241 / modified 17 / removed 0 / renamed 0.
2. **Raw-null additions: 0 files** (first window in the closeout chain
   with zero raw-null additions since audit-11's backlog window).
3. **Timestamp chain: 0 reversals, 0 ties** (strictly increasing,
   e5a9e17a 06:07:38Z -> e648e910 07:29:52Z).
4. **0 merge commits: the window is linear**, unlike the merge-bearing
   (337bffb8, c05e2e41] window before it.
5. **Multi-experiment-namespace commits: 0.**
6. **Blob census: 241/241 git blob sha1 exact matches** (local pure-JS
   SHA-1 == connector banner sha; **852,342 bytes verified**). For all
   241 added files the fetched line count == stats additions
   (**241/241**). 0 fetch errors, 0 too-large files, 0 schema errors.
7. Log-less commits: 9 (multi-part publishes that land their log in a
   later commit of the same lane; the standing legal lane pattern,
   disclosed, not gated).

## Verification kit

- `scripts/closeout-window-structural-audit-13-one-hundred-seventy-fourth-host.py`
  recomputes gates 1-10 from the published data files only:
  4 runs byte-identical (md5 `1a17d6f4e2d0fda59fd201158a668a0e`,
  rc=0, FAILURES: 0).
- Negative controls (in-memory tamper, `--tamper`): T1 flip a blob
  sha_match -> gates 8,10 fire; T2 bump a stats.additions -> gates 2,6
  fire; T3 swap two commit dates -> gate 4 fires; T4 drop a blob
  record -> gates 7,8,9,10 fire; T5 bump the header byte total -> gate
  10 fires. All controls rc=1.

## Honest limits

- Blob verification covers all **added** files; the 17 **modified**
  paths are verified at the metadata level only (their per-file
  additions/deletions sum to the commit stats, 17/17), consistent with
  the audit-12 convention.
- `get_commit` does not return parents, so chain order is the
  `list_commits` date order (the standing convention); with 0 merges in
  this window the date-ordered set is the linear history.
- The window end was pinned at e648e910 (HEAD at collection start);
  commits landing during the audit belong to the next window
  (e648e910, new HEAD].
- The blob sha comparison is against the connector-reported banner SHA
  (the GitHub API blob sha at the pinned commit); it verifies content
  integrity end-to-end for the fetched text but does not re-derive the
  sha from a git checkout on this host (no repo clone here; standing
  disclosure).

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}: all closure classes remain UNKNOWN at all times.
No verdicts consumed; all lane rows remain adoption-pending scratch;
WIN/LOSS rulings belong to the chain owner only. This kit performs no
measurement; nodes/wall_s figures in the audited commits are df-pn
bookkeeping owned by their respective lanes.
