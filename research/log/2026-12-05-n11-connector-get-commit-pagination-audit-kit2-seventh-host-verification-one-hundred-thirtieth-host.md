# n11 130th host kit 2 session log: seventh-host verification of the 126th kit 2

Date: 2026-12-05. Long-term lane, 130th host execution, second kit
of the session (renumbered from 129th after a host-number
collision with a parallel lane's commit 92db738d; the session's
first kit was published as c5d78185). Audit-only profile (no
compiler toolchain, no git binary, direct network 403, python3
only, GitHub via the connector API). No measurements;
machine-verified arithmetic on published bytes plus one host-side
live re-collection embedded before any kit run.

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.

## What was done

1. Identified a real verification debt: the 126th host's kit 2
   (648ee2b1, the sixth-host verification of the 124th kit 3) has
   never had its script re-executed on a second host. Chose it as
   the session's second kit (the pagination chain, ~4 s per
   embedded run).
2. Built the 31-file mirror closure by fetching the 126th kit 2
   script and reading its PINS (26 pins: 124th k3 -> 121st k3 ->
   120th k2 -> 119th k2 -> 118th k2 -> 114th closeout output),
   plus the kit's five published files: all 31 fetched fresh via
   get_file_contents and verified git-blob-sha1-exact.
3. Standalone re-executions of the 126th kit 2 script, two runs
   (pre-reset): both rc=0, FAILURES: 0, byte-identical to its
   published output (md5 f36c79ca... / 51 lines), ~3.8 s each
   (thirty-two leaf runs per execution).
4. Seventh live re-collection: the 11 window commits re-collected
   pagination-aware at the 130th-host verification HEAD (main,
   2026-12-05, 2ed841da at collection time) match the 126th kit
   2's embedded RECOL6 exactly (11/11: page sizes,
   stats.additions, complete file lists); raw-null set identical
   (1 markdown entry). Embedded as RECOL7.
5. Generated the 130th host kit 2 script (31 pins, layers [0]-[4],
   x2 embedded re-execution, RECOL7) and ran it twice: both rc=0,
   FAILURES: 0, byte-identical outputs (md5 17df052a... / 62
   lines), ~8.0 s each.
6. Publishing the kit's five files to main after re-checking HEAD.

## Incidents (disclosed)

- Mid-session execution-environment reset: after the first mirror
  build, the first kit generation (pre-RECOL7 variant) and its
  first successful run, the upgraded sandbox was reset and the
  session work directory was wiped. The mirror was rebuilt from
  scratch (31 fresh fetches, all blob-exact) and the regenerated
  pre-RECOL7 kit script was byte-identical to the pre-reset
  generation (md5 e8a50fdc... on both sides). All kit runs
  reported in the kit's audit-logs were executed post-reset.
- One get_commit call used a mistyped sha (58451b11d8b0...
  instead of 58451b11d8f0...) and failed with "No commit found";
  the exact sha list was re-extracted from the pinned module and
  the collection completed 11/11.

## Results

FAILURES: 0 across all layers, two kit runs byte-identical. The
126th kit 2 chain (and through it the 124th k3 -> 121st k3 ->
120th k2 -> 119th k2 -> 118th k2 chain) is now seventh-host
verified with its full mirror closure published as a pin list,
and a fresh live re-collection at the 130th-host HEAD matches the
embedded data 11/11.

## Next steps

The 126th session's other kits (be73fc86 kit 3, db6de505 kit 4
heavy at ~6.3 min/run), the 124th session's other kits (b54339af
kit 2, 0836487e kit 4) and the 125th session's kit scripts remain
the outstanding unre-executed kit scripts, plus the measurement
rows (13758 gate battery 50, 14103 WIN 11, 14103 LOSS+fresh
648/650, 16513 651-703) which still await a measurement host; the
16513 rows 651-703 are claimed by a parallel lane and are not to
be collided with. The next closeout window is (c5d78185, new
HEAD] including this kit. The 11x11 empty board remains UNKNOWN.
