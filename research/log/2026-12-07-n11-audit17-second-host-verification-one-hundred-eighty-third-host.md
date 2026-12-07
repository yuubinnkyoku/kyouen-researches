# 2026-12-07 n11 audit-17 second-host verification (183rd host, nominal)

## Summary

Second-host verification of the 182nd closeout window structural audit 17
(window `(fb394c58, 2a6e821a]`, 20 commits, 199 changed paths, FULL blob
census). Published as
`research/experiments/n11-audit17-second-host-verification-one-hundred-eighty-third-host/`
(README.md, MANIFEST-sha256, scripts/verify-audit17-second-host-one-hundred-eighty-third-host.py,
output/second-host-verification.txt, output/live-recol-audit17-183.json).

## What was verified (all offline against a main-fetched mirror)

1. Mirror payload: 6/6 files git blob sha1 exact (fetched via
   get_file_contents; banner blob sha == local re-computed git blob sha1
   for all 6), capture sha256
   `0fbef688dfbe38a3e4f23bca9038e08c05c9d73c62dd010ec144a8e8233d9fb7`,
   dataset sha256
   `c692219377b67efc825bf11a5341d95ab59a8b10b5199470498a1cad5661748e`,
   audit-17 MANIFEST intake 5/5 sha256-exact.
2. Unmodified audit-17 driver: 3 live runs rc=0, byte-identical, and
   byte-identical with the published capture (md5 `ed2d57a13aed1cdc191ddefc844c1c35`,
   matching the 182nd commit message).
3. Tamper controls T1-T5 (unmodified driver, measured then pinned):
   T1 rc=1 {3.1, 8.1, 11.4, 11.6}; T2 rc=1 {2.1, 2.3, 11.3}; T3 rc=1
   {4.1}; T4 rc=1 {7.1, 8.1, 9.1, 10.1, 11.6}; T5 rc=1 {10.1}. Same
   control structure as audit-15/16; audit-17's T4 fires 9.1 (line-count
   gate on added files) where audit-15's fired 9.2, per the driver's
   gate layout.
4. Live re-collection (2026-12-07 ~12:05-12:09Z, collection head
   `f3ac471e`): all 20 window commits re-collected with
   `get_commit detail=stats perPage=100`; 0 mismatches against the
   audit-17 dataset on commit shas (oldest-first order), committer
   dates, message first lines, per-commit stats, and all 199 per-file
   records (filename, status, additions, deletions). Window totals
   re-derived live: adds=10800, dels=24, paths=199 (== dataset
   totals). `edd3b647` (56 files) returned in one page at perPage=100;
   the audit-15 pagination pitfall (30/page default) is confirmed
   handled by explicit perPage. Zero-omission normalization disclosed:
   the live API omits the `deletions` key on 13 commits with
   deletions=0; the dataset stores explicit 0; both sides normalized to
   0 for comparison (documented API rule, same as the 148th kit 2
   finding).
5. Census blob re-derivation at the pinned window head `2a6e821a`:
   19/19 sample paths (all 11 unique modified paths at their latest
   in-window instance + the 8 largest added paths) have banner git
   blob sha1 == census pin. This independently re-derives the census
   layer including the modified-path instances that audit-17 added to
   the census scope (14 modified path-instances; 11 unique files).

## Driver

22 gates, ALL GATES PASS, fixed-point capture: 3 consecutive runs
byte-identical at the pinned MANIFEST (bootstrap: placeholder-capture
MANIFEST -> all-pass run -> re-pin -> byte-identical re-run). Capture
sha256
`6ae33492217926eb0a966d3610003e9ef88ab3bb773f31248d6ea71be410c620`.

## Incidents / lessons

- First driver draft had a hand-rolled fail-gate label parser that
  mis-sliced labels (caught as a self-inconsistency during bring-up
  before any capture was pinned); replaced with an anchored regex
  `^\[([^\]]+)\] FAIL`. Gate 4.2's first draft used an opaque
  prefix-expansion expression; simplified to a three-way list equality
  before bootstrapping. No data was affected.
- The kit was built while the class-12857 lane driver (relaunched by
  this session at 12:04Z after finding the previous driver dead
  mid-r1248; see the lane section of the knowledge log) was running on
  the same box; the verification is offline and did not interfere.

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2, all closure classes remain UNKNOWN at every
point. Audit-only: no verdict consumed, no measurement made; nodes and
wall_s figures in the audited commits are df-pn bookkeeping owned by
their respective lanes. check.py/build.py not run (no repo checkout in
the verification sandbox; disclosed per convention).

## Remaining second-host gaps after this kit

- 176th audit-15 (f86c02c7) is now the oldest unverified closeout
  window audit in the 170th+ series.
- The SH verification kits themselves (180th kits 1-3, 181st, this
  183rd kit) remain single-host, as usual for verification-of-
  verification layers; future hosts may verify them.
- Next closeout window after audit-17 is (2a6e821a, new HEAD].
