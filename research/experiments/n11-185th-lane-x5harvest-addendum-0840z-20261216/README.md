# n11 185th class-14102 lane: post-harvest X5 open-set re-derivation addendum (0840z long-lane session, 2026-12-16)

Independent X5-style re-derivation of the post-b33 pin-horizon
forward-side obligation set, run at 09:17-09:19Z immediately after the
185th class-14102 lane completed (LANE14102_DONE 09:09:52Z, 56/56
rows) and BEFORE the 0910z harvest session's kit publication. Kit:
`research/experiments/n11-185th-lane-x5harvest-addendum-0840z-20261216/`
(scripts/x5_closeout_harvest.py + evidence/walk-index-harvest.txt +
output/x5harvest-run{1,2,3}.log).

**X5HARVEST_OK checks=28 BAD=0, 3x byte-identical**
(sha256 3358c7660ae7280b6c1126ae8faf6b20b9af342ed9f81eb2c34066ce3241ddf3).

## 1. Corrected structural picture (supersedes two stale expectations)

This addendum CORRECTS the handoff note in this session's own log
(`research/log/2026-12-16-n11-185th-lane-preharvest-audit-0840z.md`,
commit a5bad9b2), which expected "open groups == 1 (r2026 group, far
r30015) ... post-b33 forward-side obligation set fully discharged"
after r3338. That expectation was wrong on both counts (both errors
were mine, in the 0840z session; the evidence was never wrong):

- **The r2026 group was already CLOSED before this lane**: b41
  measured far r30015 (gate @30M result=1 @29,074,428; escalated
  third @40M result=1 @34,311,625), and the 0419z session's X5CURRENT
  already showed open set == r634 group only. My draft script pinned
  the 0329z kit's pre-b41 expectations instead of the 0419z state.
- **The lane's own completion of r3293 BIRTHS a NEW forward
  obligation** (r1717 mechanism, documented at lane staging): the
  r3293 = r26286 forward dup (exact string key
  `1154328879490400289:0`, s5 417539, legal 88) had no done member
  before this lane, so it was not an open group; with r3293 measured
  (gate 15M result=2 @3,694,271, third pair node-identical result=2
  @4,296,829, verdicts agree), far r26286 (class 12301, unmeasured)
  now carries a **same-cap qualifying node-exact reproduction
  obligation at 15M**.

## 2. Certified post-harvest state (all checks BAD=0, primary sources only)

- Pinned worklist sha256 202992f5... (63,759 lines), 3,597 dup groups
  re-derived; whole-mount walk 09:17-09:19Z: 6,688 marker lines
  (std 3,436 + third 3,233 + esc 13 + variant 6), internally
  consistent; the +10 lines vs the 08:54Z walk (6,678) are exactly
  r3335..r3339 .done + .third.done.
- **r634 group CLOSED**: r3338 measured by the lane; backward pin
  discharged cleanly (check_r3338_pin.sh PIN_CHECK PASS=7 BAD=0,
  recorded independently at 09:07:27Z: gate node-exact vs the 143rd
  pin `2 7230832 15000000`, third pair node-identical result=2,
  two-impl agree).
- **r2026 group CLOSED** (r30015 and r2026 both in std_done; since
  b41).
- **Open set == 1 group / 1 far row: the NEW r3293 group** —
  qualifying (same-cap) == 1: far r26286, partner r3293, cap
  15,000,000. Exclusions == 0. Cross-cap 8 partners + 11 far rows
  all marked (unchanged).
- **Post-b33 forward-side PRE-EXISTING obligations: ALL DISCHARGED.**
  The only live forward-side obligation is the one born with this
  lane: **far r26286 (class 12301)**. The next class-12301 lane must
  reproduce r3293's gate node count exactly at 15M (result=2,
  3,694,271) and, on third measurement, the pair-identical
  4,296,829 (r1717 mechanism, 213th-kit precedent).

## 3. Checker disclosure

- x5_closeout_harvest.py is a successor of the 0329z X5 closeout kit
  script (4449cb42): same criterion, same primary-source rule, walk
  totals re-derived at run time (0419z lesson), structural
  expectations pinned to the post-harvest state.
- **Bug disclosure (fixed before any recorded run)**: the first
  draft resolved the partner third A/B existence checks against the
  process CWD (relative walk paths), which misclassified the r3293
  partner as gate-only when run outside the mount root. All paths
  are now resolved absolutely against the mount root
  (abs_mount); the recorded runs are the fixed version only. The
  misclassification was checker-side; no evidence was affected.
- The 0910z harvest session's own X5 re-derivation (if included in
  its kit) supersedes nothing here: different vantage, different walk
  timestamp, same criterion — cross-checkable line by line.

## 4. Epistemic status

- **11x11 empty board: UNKNOWN (unchanged).** Verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS determination is the
  chain-owner's alone; result=1/2 are per-row df-pn gate results,
  NOT board verdicts.
- check.py/build.py not run (no repo checkout; n11-lane convention).
- PC unreachable (scheduled task); mount used read-only.
