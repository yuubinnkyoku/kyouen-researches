# n11 126th host kit 2 session log: sixth-host verification of the 124th kit 3

Date: 2026-12-05. Long-term lane, 126th host execution, second kit
of the session. Audit-only profile (no compiler toolchain, no git
binary, direct network 403, python3 only, GitHub via the connector
API). No measurements; machine-verified arithmetic on published
bytes plus one host-side live re-collection embedded before any
kit run.

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.

## What was done

1. Identified a real verification debt: the 124th host's kit 3
   (656c2e3b, the fifth-host verification of the 121st kit 3) has
   never had its script re-executed on a second host; the 126th
   host's kit 1 window audit (334b38aa, 0836487e] verified its
   commit structure and timestamps only. Chose it as the session's
   second kit (the pagination chain, ~2 s per embedded run).
2. Built the 26-file mirror closure by loading the 124th kit 3
   script as a module and reading its PINS (21 pins: 121st k3 ->
   120th k2 -> 119th k2 -> 118th k2 -> 114th closeout output), plus
   the kit's five published files: sixteen pins were already
   byte-exact in the 126th host's kit-1 mirror, ten fetched fresh
   via get_file_contents, all 26 verified git-blob-sha1-exact.
3. Standalone re-executions of the 124th kit 3 script, two runs:
   both rc=0, FAILURES: 0, byte-identical to its published output
   (md5 247be4a8... / 46 lines), ~2 s each (sixteen leaf runs per
   execution).
4. Sixth live re-collection: the 11 window commits re-collected
   pagination-aware at the 126th-host verification HEAD (9ebd0e78,
   the kit 1 commit) match the 124th kit 3's embedded RECOL5
   exactly (11/11: page sizes, stats.additions, complete file
   lists); raw-null set identical (1 markdown entry). Embedded as
   RECOL6.
5. Generated the 126th host kit 2 script (26 pins, layers [0]-[4],
   x2 embedded re-execution) and ran it five times: all rc=0,
   FAILURES: 0, byte-identical outputs (md5 f36c79ca... / 51
   lines), ~3.6 s each.
6. Published the kit's five files to main after re-checking HEAD.

## Incidents (disclosed)

- One generator bug caught by a syntax check before any run: the
  first generation attempt embedded RECOL6/RAW_NULLS6 with doubled
  surrounding quotes (the template supplied json.loads quotes
  around a value that already carried them), producing an invalid
  literal. ast.parse caught it, the template was fixed, and all
  five kit runs came back clean. No FAILURES were observed at any
  point for this kit.

## Results

FAILURES: 0 across all layers, five kit runs byte-identical. The
124th kit 3 chain (and through it the 121st k3 -> 120th k2 ->
119th k2 -> 118th k2 chain) is now sixth-host verified with its
full mirror closure published as a pin list.

## Next steps

The 124th session's other kits (b54339af kit 2, 0836487e kit 4)
and the 125th session's kit scripts remain the outstanding
unre-executed kit scripts, plus the measurement rows (13758 gate
battery 50, 14103 WIN 11, 14103 LOSS+fresh 648/650, 16513
651-703) which still await a measurement host. The next closeout
window is (0836487e, new HEAD] including the 126th host's kit 1
(9ebd0e78) and this kit. The 11x11 empty board remains UNKNOWN.
