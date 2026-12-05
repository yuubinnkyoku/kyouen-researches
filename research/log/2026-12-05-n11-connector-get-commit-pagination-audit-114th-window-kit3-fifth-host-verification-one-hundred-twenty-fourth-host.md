# n11 124th host kit 3 session log: fifth-host verification of the 121st kit 3

Date: 2026-12-05. Long-term lane, 124th host execution, third kit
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

1. Identified a real verification debt: the 121st host's kits 1-4
   (7ce6afc6, dad6fe2a, 7e399566, 50ffc1d8) have never had their
   scripts re-executed on a second host; the 123rd host's window
   audit (adf63123, 7c2d793c] verified their commit structure and
   timestamps only. Chose kit 3 (the 114th-window pagination
   chain, the cheapest at ~1 s per run) to close first.
2. Built the 21-file mirror closure by loading each script as a
   module and reading its PINS (121st k3 -> 120th k2 -> 119th k2;
   the 118th k2 has no pins and is pure embedded arithmetic):
   fetched all files byte-exact via get_file_contents, verified
   21/21 pins git-blob-sha1-exact.
3. Standalone re-executions of the 121st kit 3 script, two runs:
   both rc=0, FAILURES: 0, byte-identical to its published output
   (md5 cec8c04a... / 38 lines), ~1 s each (the 118th k2 leaf
   measures 0.065 s).
4. Fifth live re-collection: the 11 window commits re-collected
   pagination-aware at the post-reset verification HEAD (b54339af)
   match the 121st kit 3's embedded RECOL4 exactly (11/11: page
   sizes, stats.additions, complete file lists); raw-null set
   identical (1 markdown entry). Embedded as RECOL5.
5. Generated the 124th host kit 3 script (21 pins, layers [0]-[4],
   x2 embedded re-execution) and ran it twice: both rc=0,
   FAILURES: 0, byte-identical outputs (md5 247be4a8... / 46
   lines), ~2 s each.
6. Published the kit's five files to main after re-checking HEAD.

## Incidents (disclosed)

- One generator bug caught by its own assertion before any run:
  the first generation attempt computed the published output md5
  from the 120th kit 2's output path instead of the 121st kit 3's
  own output; the assert fired and the path was fixed. No FAILURES
  were observed at any point for this kit.
- This kit was built entirely after the session's fourth
  documented workspace reset (see the kit 2 session log for the
  incident record); no pre-reset evidence is claimed.

## Results

FAILURES: 0 across all layers, both kit runs byte-identical. The
121st kit 3 chain (and through it the 120th k2 -> 119th k2 ->
118th k2 chain) is now fifth-host verified with its full mirror
closure published as a pin list.

## Next steps

The 121st kits 1, 2 and 4 remain the outstanding unre-executed
kit scripts of the 121st session (kit 4 is the heaviest: the
closeout chain audit window (6ea5319d, b77e442a] with its
cascade). The measurement rows (13758 gate battery 50, 14103 WIN
11, 14103 LOSS+fresh 648/650, 16513 651-703) still await a
measurement host. The next closeout window is (e8b07790, new
HEAD]. The 11x11 empty board remains UNKNOWN.
