# 2026-12-05 n11 session closeout chain audit, 130th host (audit-only)

Long-term lane, 130th host execution, single kit of the session.
Window (0836487e, a4303bed]: 41 commits / 417 paths. Audit-only
profile identical to hosts 104-129. No measurements were made and
none are claimed; no verdict is consumed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times.**

## Host-number incident

This session collected its window and built its kit as the
"129th host" before the parallel lane's 129th host commit
(92db738d, 2026-12-05T12:34:36Z, class-14103 second-host
verification: independent full re-measurement of rows 598-650
converging with the 128th host on every raw line wallS-excluded,
results CSV byte-identical 0e45559b, 11 WIN + 42 LOSS unchanged,
51/51 premeasure agreement, 580/628 key four-host-confirmed)
landed on main. The pre-push re-fetch found the collision; this
session ceded the number, renumbered the kit to 130th host,
regenerated, and re-ran the renumbered artifact from scratch
(2 runs, rc=0, FAILURES: 0, byte-identical). No content overlap:
disjoint namespaces and disjoint windows (92db738d is after this
window's end a4303bed and belongs to the next window).

## What this session did

1. Re-fetched latest main and confirmed the 127th (bae70df4,
   class-13758 third-impl premeasure rows 545-597) and 128th
   (a4303bed, class-14103 third-impl premeasure rows 598-650)
   host claims; took the closeout window (0836487e, a4303bed].
2. Collected the full window via list_commits with pagination
   awareness (37accd3b 190 files / 7 pages, 1601ae6a 49,
   aec600b8 43), stats per commit, and built the 201-pin mirror:
   156 pins from the 126th kit 1 script (git-blob-sha1 verified
   156/156), 25 kit-commit published files (md5s match the
   126th/125th hosts' recorded values), 20 measurement-commit
   files (MANIFEST-sha256 16/16 MATCH).
3. Re-ran the 126th kit 1 script twice from the repo root
   (run126-1.txt / run126-2.txt, rc=0, ~107 s each,
   byte-identical to the published output md5 4003cbfa).
4. Generated and published the 130th-host closeout chain audit
   kit (scripts/session-closeout-chain-audit-one-hundred-
   thirtieth-host.py, md5 68882f7d5fba64f57d4c2c6557367d30,
   746 lines). Two runs against the mirror after the renumber:
   rc=0, FAILURES: 0 each, byte-identical (run 2 timed
   1m47.5s). The pre-renumber 129th-numbered build of the same
   data had also run three times rc=0 byte-identical; only the
   130th artifact is published.
5. NEW layer [5] measurement-publication integrity, published
   bytes only: cross-host node-exact convergence of the 127th
   and 128th hosts' measurements against the 96th host's pinned
   premeasure CSVs on (key, legal, cap, verdict, nodes,
   ttOverwrites): 53/53 for class 13758, 51/51 overlapping for
   class 14103 (fresh rows 648/650). Verdict encoding confirmed
   from published bytes: 1 = WIN, 2 = LOSS, 0 = INDET
   (15000001 nodes, runlimit:cap). Escalated rows: 13758 [574,
   597]; 14103 [606, 608, 611, 616, 617, 618, 644, 648].
   k18 calibration 3206199 nodes both passes, both commits.

## Window facts (all embedded in the kit and re-verified at run time)

- 41 commits / 417 paths; 5 kit commits (9ebd0e78 1003 adds,
  3350723d 599, 648ee2b1 718, 45732d77 734, 4e6b186a 601),
  2 measurement commits (bae70df4 486, a4303bed 542), 34
  non-kit commits with zero n11 paths.
- addsSum == stats.additions 39/41 exact; 2 removal-only
  commits with absent stats.additions (9295a825 del 79,
  55465356 del 68), all-null additions, 0-normalized,
  disclosed.
- 51 raw-null file entries across 3 commits (9295a825: 1,
  37accd3b: 48 .err files, 55465356: 2). The earlier manual
  estimate of 52 (37accd3b = 49) was corrected to 51 by
  recount before publication; the kit asserts the recounted
  value.
- 10 commits carry stats.deletions (additions-only boundary
  observation).
- 1 non-monotonic timestamp pair: 65c4c257 09:26:02Z ->
  2c07784a 09:25:48Z, a delayed-push instrument observation of
  the same class as the da8a847d precedent.
- 201 pins blob-exact; the 126th kit's 156 pins are a sha-exact
  subset.

## Incident log (honest failures)

- Host-number collision with the parallel 129th host (see
  above); resolved by renumbering to 130th with a full re-run of
  the renumbered artifact.
- The kit generator (not published) went through several
  unterminated-string and off-by-one edit bugs; every one was
  caught by ast.parse of the emitted script or by the kit's own
  FAIL labels before publication. Notable: a pass-line column
  misread (f[8] is wall seconds, ttOverwrites lives in the
  f[13] "ttOverwrites=N" field), a RECOL-order inversion in
  the boundary checks (RECOL is oldest-first), an 8-vs-10
  character prefix mismatch in the non-monotonic pair literal,
  and three bad.append format strings missing arguments. All
  fixed and re-verified; no buggy version was published.
- The 14103 measurement commit lists the final passA line
  before the INDET line, the opposite order from 13758; the
  escalated-row checks were made order-agnostic and both
  orders verified.

## Epistemic state

11x11 UNKNOWN. No verdict consumed, no class closed, no cache
advanced. The 127th/128th hosts' measurement rows remain
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner. This kit audits session-chain integrity, published
arithmetic and measurement-publication integrity only.

## Next window and carry-over

- Next closeout window: (a4303bed, next HEAD], which already
  contains the parallel 129th host commit 92db738d (class-14103
  second-host verification) and will contain this kit's own
  commit.
- Gate battery 16513 rows 651-703 still awaiting a measurement
  host.
- The 125th/126th session's other kit scripts remain future
  re-run candidates for unchanged re-execution layers.
