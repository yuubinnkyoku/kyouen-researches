# n11 124th host kit 4 session log: fifth-host verification of the 121st kit 2

Date: 2026-12-05. Long-term lane, 124th host execution, fourth kit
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

1. Continued closing the 121st session's re-execution debt after
   the 124th host's kit 3 (121st kit 3): this kit targets the
   121st kit 2 (dad6fe2a, the second-host verification of the
   120th kit 1, the connector get_commit pagination audit chain),
   whose script had never been re-executed on a second host.
2. Built the 23-file mirror closure by loading each script as a
   module and reading its PINS (121st k2 -> 120th k1 -> 119th k1;
   the 118th k1 has no pins and is pure embedded arithmetic):
   fetched all files byte-exact via get_file_contents, verified
   23/23 pins git-blob-sha1-exact; the recomputed closure matched
   the saved pin list exactly.
3. Standalone re-executions of the 121st kit 2 script, two runs:
   both rc=0, FAILURES: 0, byte-identical to its published output
   (md5 91c635af... / 37 lines), ~1 s each.
4. Fifth live re-collection: the six audited commits (multi-page
   70f5d345 [30,30,30,30,30,30,2], 0bb735da [30,6], d297d74d
   [30,3] and single-page controls 4a3ae64b / e76848be /
   c158558e; 14 get_commit pages, 255 paths) re-collected
   pagination-aware at the post-reset verification HEAD (656c2e3b)
   match the 121st kit 2's embedded RECOL4 exactly (6/6: page
   sizes, stats.additions, complete file lists); raw-null set
   identical (3 binary .npy entries of 0bb735da, normalized to the
   chain's 12-char sha-prefix convention). Embedded as RECOL5.
5. Generated the 124th host kit 4 script (23 pins, layers [0]-[4],
   x2 embedded re-execution) and ran it twice: both rc=0,
   FAILURES: 0, byte-identical outputs (md5 12939827... / 48
   lines), ~2 s each.
6. Published the kit's five files to main after re-checking HEAD.

## Incidents (disclosed)

- No generator bugs for this kit; the generation assert set
  passed on the first attempt. One scratch-side false alarm is
  disclosed: an early ad-hoc comparison snippet used the wrong
  session-log filename for the 121st kit 2 (without the "kit2-"
  segment), producing a spurious pin-closure mismatch that
  vanished once corrected; no published artifact was affected.
- This kit was built entirely after the session's fourth
  documented workspace reset (see the kit 2 session log for the
  incident record); no pre-reset evidence is claimed.

## Results

FAILURES: 0 across all layers, both kit runs byte-identical. The
121st kit 2 chain (and through it the 120th k1 -> 119th k1 ->
118th k1 chain) is now fifth-host verified with its full mirror
closure published as a pin list.

## Next steps

The 121st kits 1 and 4 remain the outstanding unre-executed kit
scripts of the 121st session (kit 1 is the heaviest: the 120th k4
RNG robustness chain 7ce6afc6; kit 4 is the closeout chain audit
window kit 50ffc1d8). The measurement rows (13758 gate battery 50,
14103 WIN 11, 14103 LOSS+fresh 648/650, 16513 651-703) still await
a measurement host. The next closeout window is (334b38aa, new
HEAD] (covering 71bbb84e, b54339af, 656c2e3b and this kit's
commit). The 11x11 empty board remains UNKNOWN.
