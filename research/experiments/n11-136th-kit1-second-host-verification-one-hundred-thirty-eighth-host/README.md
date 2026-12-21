# n11 138th host kit 4 (audit-only): second-host verification of the 136th host kit 1

Experiment date: 2026-12-05. Long-term lane, 138th host execution,
fourth kit of the session (kit 1 commit cf0a0a17, kit 2 commit
7c1d6dba, kit 3 commit f6ee97bb). Audit-only profile identical to
hosts 104-137 (no compiler toolchain, no git binary, direct
network 403, node + python3 only, GitHub via the connector API). No
measurements were made in this kit and none are claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

Second-host verification of the 136th host kit 1 (commit 055eb25e,
itself the second-host verification of the 134th kit 3, the
structural re-collection audit of the closeout window (82cd61b6,
b154f8d2], 17 commits / 243 path-instances). After this session's
kits 2 and 3 closed the 136th kits 2 and 4, this kit closes the
136th kit 1; only the 136th host kit 3 (heavy, 257 embedded pins)
remains without second-host coverage.

The verified properties:

- **[0] Payload integrity**: the 7 published files re-fetched from
  main are sha256-exact against the published MANIFEST-sha256
  (7/7, session log included; the run1/run2 captures carry the
  same sha256 and are mutually byte-identical).
- **[1] Mirror reconstruction**: the 5 pinned files of the 134th
  kit 3 (script, output, README, MANIFEST, session log) re-fetched
  from main via the connector are git-blob-sha1-exact against the
  5 pins embedded in the published script (5/5, no transcription);
  the 3 run-time inputs the published script reads from its own
  namespace (run1/run2 captures + the RECOL2 json) are sha256-exact
  against the published MANIFEST (3/3); all 8 mirror files are
  byte-identical to the connector fetches; none of the 8 mirror
  paths appears in the window LIVE_RECOL (all were added outside
  the window, consistent with the audited kits post-dating
  b154f8d2).
- **[2] Re-execution**: the published script re-run unchanged with
  the mirror as <repo_root> exits 0 twice; the runs are
  byte-identical to each other and to the published
  output/second-host-verification.txt (sha256 42a5581d...), so
  every embedded gate (input integrity, re-execution recount,
  live re-collection, prose-vs-data, negative controls) re-PASSes
  on a second host.
- **[3] RECOL equality**: this host's own live re-collection of
  the window (82cd61b6, b154f8d2] (one get_commit per commit,
  detail=stats, perPage=100) is IDENTICAL to the published RECOL2:
  17/17 commits equal in sha, stats.additions, deletions after
  the documented absent->0 normalization (5 commits carry real
  deletions, window delsSum 24), and 243/243 path-instances equal
  in (path, status, additions) and in order. Dates: 13/17
  identical as collected; the remaining 4 (702973f1, fb21a8a3,
  04bfc9e6, 428e0941, all web-UI commits) have author date !=
  committer date; the published RECOL2 records the author date,
  this host's raw collection recorded the committer date; the
  author dates were live-verified via get_commit
  (commit.author.date) on this host and substituted, after which
  the dates are 17/17 identical. The raw committer dates are
  embedded in the verifier for transparency.
- **[4] Arithmetic re-derivation** from the LIVE_RECOL: addsSum ==
  stats.additions 17/17, 243 path-instances, window addsSum 20854,
  delsSum 24, timestamps strictly increasing (chronological,
  oldest first), first commit b5cc5020, last commit the right
  bound b154f8d2, left bound 82cd61b6 absent.
- **[5] Pagination fact re-verified live**: 986c35fa carries 64
  files, live-paginated 30+30+4 at perPage=30 on this host,
  stats.additions 2026, matching the embedded MAX_FILES 64 and the
  published pagination constant [30, 30, 4].
- **[6] Negative controls T1-T6**: a tampered mirror pin, a
  tampered live addition, a dropped path-instance, a tampered
  payload pin, a tampered (swapped) author date and a tampered
  pagination constant all break their checks.

## Result

FAILURES: 0 (verifier run three times, byte-identical output). The
136th host kit 1's payload pins, 8-file mirror closure, embedded
RECOL2, and every embedded gate are confirmed by an independent
live re-collection, mirror reconstruction and re-execution on this
host; the 136th kit 1 script now has byte-identical executions on
two hosts.

## Honesty

- The re-execution and mirror facts ([1]/[2]) are recorded facts
  of this host's runs, embedded as constants; the verifier itself
  is offline and deterministic.
- The author-date normalization in [3] is a disclosed
  pre-publication finding of this host: the raw live collection
  recorded committer dates, the published RECOL2 convention is
  the author date, and the two differ for exactly the 4 web-UI
  commits; the substituted author dates were themselves
  live-verified through the connector before use.
- The 136th host kit 3 remains without second-host coverage
  (candidate for a later host; it embeds 257 git-blob pins and a
  ~121 s cascade re-execution per run).

## Files

- `scripts/verify-136th-kit1-second-host-one-hundred-thirty-eighth-host.py` -
  the offline deterministic verifier (embedded payload pins + the
  5 mirror blob pins + 3 mirror output pins + author/committer
  date constants + LIVE_RECOL, layers [0]-[6], FAILURES counter,
  UNKNOWN footer; the trailing output-sha256 line covers all lines
  before itself). Generated by a deterministic builder from this
  host's live collection JSON (no hand transcription).
- `output/second-host-verification.txt` - its output (76 lines).
- `MANIFEST-sha256` - sha256 of every published file in this kit.
