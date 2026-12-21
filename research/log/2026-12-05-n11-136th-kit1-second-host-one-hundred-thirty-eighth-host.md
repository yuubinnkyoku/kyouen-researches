# 2026-12-05 n11 136th kit 1 second-host verification 138th host (kit 4)

Long-term lane, 138th host execution, fourth kit. Audit-only; no
measurement; standard 11x11 empty board UNKNOWN at all times; no
verdict consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.

## What was done

Second-host verification of the 136th host kit 1 (commit 055eb25e,
itself the second-host verification of the 134th kit 3, the
structural re-collection audit of the closeout window (82cd61b6,
b154f8d2], 17 commits / 243 path-instances). This session's kits 2
and 3 closed the 136th kits 2 and 4; this kit closes the 136th kit
1. Only the 136th host kit 3 remains unverified (heavy: 257
embedded pins, ~121 s cascade re-execution per run).

Live work on this host: the 7 published kit files re-fetched and
sha256-verified (7/7); the mirror rebuilt (the 134th kit 3's 5
pinned files re-fetched via the connector and git-blob-sha1-
verified 5/5, plus the 3 run-time inputs from the kit's own
namespace sha256-verified 3/3); the published script re-run
unchanged twice with the mirror as repo root; an independent live
re-collection of all 17 window commits (list_commits chain + one
get_commit per commit, detail=stats, perPage=100); the pagination
fact re-verified live (986c35fa at perPage=30 -> 30+30+4 = 64
files).

## Verified facts (all gates PASS, verifier 3 runs byte-identical)

- Payload integrity 7/7 sha256-exact (run1/run2 captures mutually
  byte-identical).
- Mirror reconstruction: 5/5 git-blob-sha1-exact + 3/3 output
  sha256-exact; no mirror path appears inside the window LIVE_RECOL
  (all 8 were added outside the window).
- Re-execution: exit 0 twice, byte-identical runs, byte-identical
  with the published output (sha256 42a5581d...), so every embedded
  gate re-PASSes here.
- Live RECOL == published RECOL2: 17/17 commits identical in sha,
  stats.additions, deletions (absent->0 normalized; delsSum 24,
  5 commits with real deletions); 243/243 path-instances identical
  in (path, status, additions) and in order. Dates 13/17 identical
  as collected; 4 web-UI commits (702973f1, fb21a8a3, 04bfc9e6,
  428e0941) have author date != committer date; the published
  convention is the author date, this host's raw collection
  recorded committer dates; the author dates were live-verified
  via get_commit (commit.author.date) and substituted (disclosed
  pre-publication finding; raw committer dates embedded in the
  verifier).
- Arithmetic: addsSum == stats.additions 17/17, window addsSum
  20854, delsSum 24, timestamps strictly increasing, first commit
  b5cc5020, last commit the right bound b154f8d2, left bound
  82cd61b6 absent.
- Pagination fact live: 986c35fa 64 files, 30+30+4 at perPage=30,
  stats.additions 2026.
- Negative controls T1-T6 fail-closed.

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 central-reply roots,
two-stone root {60,27}, third move {100,108}, S2, and all closure
classes (12643, 13758, 14103, 16513 included) are UNKNOWN at every
point of this kit. This kit audits session-chain integrity and
published arithmetic only; no measurement was made and no verdict
was consumed.

## Artifacts

- research/experiments/n11-136th-kit1-second-host-verification-one-hundred-thirty-eighth-host/
  (README.md, MANIFEST-sha256, output/second-host-verification.txt,
  scripts/verify-136th-kit1-second-host-one-hundred-thirty-eighth-host.py)
