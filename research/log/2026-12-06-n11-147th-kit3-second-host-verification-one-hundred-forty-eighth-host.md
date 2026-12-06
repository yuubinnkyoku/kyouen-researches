# n11 session log: 148th host kit 2 - second-host verification of the 147th host kit 3 (2026-12-06)

Long-term lane, 148th host execution, second kit of the session.
Audit-only: no game-theoretic measurement, no verdict consumed.

## Context

The 147th host published three kits; kit 3 (commit a6926edc) was the
structural closeout chain audit of the 9-commit window
(a630ca6c, 451ff71a]. Kit 1 of this session (commit 2ccc042c) had
already second-host-verified the 147th kit 1 (the heavy 139-commit
window (2f90acb9, a630ca6c]). This kit closes the remaining
147th-host kit: the second-host verification of kit 3.

## What was done

1. Mirrored the kit 3 payload from main (README.md, scripts/
   closeout-window-structural-audit-2-one-hundred-forty-seventh-host.py),
   sha256-exact against the kit's own published MANIFEST-sha256
   (f4885175... / 731d974e...).
2. Ran the kit 3 offline verifier twice unchanged: rc=0 both runs,
   outputs byte-identical, and identical to the published
   output/structural-audit.txt (sha256 d4edd187...). All 30 gates PASS
   including negative controls T1-T8.
3. Re-collected the window facts live on this host (main HEAD at
   collection 49e8327e): 9 x get_commit (detail=stats, perPage=100),
   9 x sha-scoped list_commits (perPage=2) parent walks, perPage=45/35
   head-vs-bound ancestry walks, 5 x get_file_contents at sha=451ff71a
   for the blob pins, each pin cross-checked by an independent local
   git blob sha1 recomputation of the fetched bytes.
4. Compared live vs the data embedded in the kit 3 verifier, field by
   field: 9/9 commit records, 97/97 path-instances, 9/9 parents,
   35/35 ancestry positions, 5/5 blob pins (triple agreement).
   Window aggregates re-derived from live per-file data: 97
   path-instances, addsSum 29,830, delsSum 17. All equal.
5. Recorded the API zero-value omission convention (falsy numeric
   fields are omitted; per-file deletions derived as changes -
   additions), validated on all 97 records including the three
   records with omitted fields.
6. Built and published this verification kit (driver with embedded
   CLAIMED data, shipped live-recol JSON, negative controls N1-N7).
   Driver bug found by its own gate during bring-up: [1.3] used a
   40-hex regex for a sha256 constant, fail-closed, fixed to 64-hex;
   both runs of the fixed driver byte-identical, ALL GATES PASS
   (25 checks).

## Result

The 147th host kit 3 is second-host verified: its payload is
sha256-exact, its verifier reproduces byte-identically on a second
host, and every window fact it embedded was independently
re-collected live and matched. FAILURES: 0.

## Epistemic state

Standard 11x11 empty board, 19 central-reply roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes remain
UNKNOWN at every point. All rows are adoption-pending scratch,
WIN/LOSS adjudication belongs to the chain owner, nodes/wall_s are
df-pn bookkeeping. This kit is a structural audit-chain verification
only.
