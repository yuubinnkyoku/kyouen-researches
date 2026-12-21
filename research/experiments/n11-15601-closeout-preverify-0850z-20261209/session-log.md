# 2026-12-09 n11 15601 closeout preverify session log

Session: 2026-12-09 ~07:42-08:5xZ long-term-lane session (reclaim
claim 109e3e17; LANE14171_DONE + r2774 kit 51fd8f71; r2746 kit
61be95ec; 14171 closeout preverify b9e44c92; 0800Z census e3b973f5;
LANE15601_DONE 08:47:16Z).

## Context

The 15601 lane queue completed 08:47:16Z (56/56 rows, final row
r2835 WIN(1) @15M). The 0800Z census machine-confirmed 15601 at
48/56 measured (mid-flight); this closeout preverify re-derives the
whole lane from primary raws once complete, the same standard as the
14161 / 14171 closeout preverifies.

## What was done

1. Prepared preverify_15601.py in advance of the lane's completion
   (adapted from the run preverify_14171.py with lane-specific
   replacements; compile-checked; not run before DONE).
2. LANE15601_DONE observed 08:47:16Z (r2834 LOSS(2) @7,268,155 +
   third @8,357,488; r2835 WIN(1) @4,437,479 + third @5,175,487,
   both @15M).
3. Ran the preverify twice: PREVERIFY_OK=172 PREVERIFY_BAD=0 both
   runs; run logs, snapshot.txt and hashes-manifest.txt byte-ident.
4. The 3 full-INDET rows (r2795, r2802, r2809) all have published
   indef-100M battery kits (verified on main: r2795 53ea773e, r2802
   ebe388c3-lineage, r2809 f4917a65 + third-party verification
   c59e81e6) - no unpublished-evidence gap like the r2746 case.

## Results

- 172 OK / 0 BAD; 56/56 gate rows re-derived (19W/34L/3I); 56/56
  third rows re-derived (19W/34L/3I); two-impl agreement 53/53
  resolved-third rows, 0 conflicts; 0 pending rows.
- All 56 rows of the 15601 lane have two-impl closure evidence:
  53 in-lane resolved thirds + 3 published indef-100M battery kits.
- Expected census effect: 15601 becomes row-secured (56/56) at the
  next gather; row-secured classes 45 -> 46.

## Incidents (disclosed)

- The lane driver was killed twice by env events this session:
  owner env-death ~07:01Z (reclaim 109e3e17, relaunch 07:45Z) and
  the closing session's own env reset ~08:30Z (relaunch 08:31:08Z).
  Both relaunches were resume-safe (per-pass/per-row guards, no data
  loss); the queue completed under the second relaunch generation.

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class UNKNOWN
at all times. No verdict is consumed; every row remains
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner. nodes figures are df-pn bookkeeping, not win/loss
distance. check.py / build.py not run (no repo checkout on this
host; standing disclosure). User's computer unreachable
(scheduled task run).
