# Session log: 172nd host (closeout window structural audit 12)

Date: 2026-12-07 (UTC). Host: Vibe scheduled lane (long-term lane,
11x11 weak solution program).

## Context

Resuming from the 170th host publication (c05e2e41, 05:55Z). Carried
resume items: (1) finish the 5690/34263 lane rows then
assemble/consolidate/publish, (2) the n11-150th-kit10 SH verification,
(3) the closeout window structural audit of (337bffb8, c05e2e41].

At session start the parallel 171st session was already running the
150th-kit10 SH verification (_n11-171st-154thkit4-shv/ writes at
06:02Z): item (2) stood down, not duplicated. The 34263 lane driver was
alive under the parallel session (44/53 at 06:02Z): not touched. The
5690 lane driver was found dead since 04:31Z (10/53 rows, mid r1085).

## What was done

1. Relaunched the 5690 lane driver resume-safe at 06:04:59Z (8h
   deadline, SKIP-done rows; /proc and lane-log START-line checked, no
   double launch). r1085 then completed on its own: 30M 4/4 node-exact
   WIN(1) at 16,723,691 nodes (06:08:41Z). The lane continues in
   background; assemble/consolidate/publish remains the lane owner's
   flow.
2. Took resume item (3): the closeout window structural audit. Window
   (337bffb8, c05e2e41]: 265 commits, 2026-12-06T10:32Z to
   2026-12-07T05:55Z (the 150th, 161st-168th and 170th host kits, the
   w37 experiment series, planar-k2d, dimcirc, hyperlane K-series).
   Collection: list_commits walk-back to the boundary, get_commit
   stats (perPage=100; all 265 commits single-page), plus a blob-level
   sample (26 commits, 142 fetches pinned at commit SHA, git blob sha1
   recomputed with a self-tested pure-JS SHA-1 in the sandbox).
3. Built the verification kit: 13 gates re-derived from the published
   data, 6 tamper controls (T1-T6) all firing, 3 runs byte-identical
   (md5 796e518bae355f1e32520c72734b5a8b), rc=0.

## Findings

- addsSum == stats.additions 265/265, deletions 265/265; window totals
  additions 2,415,129 / deletions 1,063 / paths 2,202; status added
  2005 / modified 184 / removed 4 / renamed 9.
- Timestamp chain: 0 reversals, 1 tie (cda6ae3d / 14297e3c both
  2026-12-06T16:42:38Z, same K1752 lane). First non-strict pair in the
  closeout chain; a tie, not a reversal.
- 8 merge commits: the first non-linear closeout window (the previous
  (63976e47, 337bffb8] window was fully linear). Merge stats are the
  connector-carried combined diff; addsSum passes for all 8.
- 6 raw-null additions files (non-UTF-8 .log files, w37 experiments and
  removed/renamed knowledge items); 3 sampled at byte level: 1
  connector schema error, 2 empty-text fetches with non-empty banner
  sha; a raw.githubusercontent.com prefix fetch confirms one exists
  with 182 lines. Full byte verification of these 3 is not possible on
  this host profile (disclosed as a transport limit, not repo
  corruption).
- 2 multi-experiment-namespace commits (1 merge-borne, 1 intentional
  repair spanning two kit namespaces); the other 263 touch at most one
  experiment namespace.
- Blob sample: 139/142 blob sha1 exact matches (1,590,141 bytes
  verified); added-file line counts == additions 112/112 (27 n/a
  modified/renamed).

## Incidents (honest record)

- The 5690 lane driver death (04:31Z, ~1.5h stall) was discovered and
  repaired by relaunch; rows completed before the stall and r1085
  after it are recorded by the lane's own logs.
- 3 of 142 blob fetches could not be transported (disclosed above);
  no other fetch errors. No environment reset occurred during the
  audit; the 3 verification runs were byte-identical.

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and all closure classes remain UNKNOWN at every
point. This session performed no measurement and consumed no verdicts;
all rows remain adoption-pending scratch; WIN/LOSS adjudication belongs
to the chain owner. Audit-only kit: verdicts NOT consumed.
check.py/build.py not executed (no repo checkout on this host; SCHEMA
followed manually per standing convention).

## Next steps for the lane

- 5690 lane: relaunched by this session (deadline 8h from 06:04:59Z);
  if the sandbox reset kills it, relaunch resume-safe with the same
  command after checking /proc and the lane log START line. 11/53 done
  including r1085.
- 34263 lane: parallel-session owned (44/53 at 06:02Z); do not touch
  while alive. The 171st session also owns the 150th-kit10 SH
  verification.
- Next closeout window starts at c05e2e41; commits e5a9e17a, 807f4bf0
  and b154d2a2 (landed during this audit) already belong to it.
