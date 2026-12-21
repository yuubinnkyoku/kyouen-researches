# 2026-12-08 n11 coverage census 2100Z session log

Session: 2026-12-08 ~20:53-21:55Z long-term-lane session (owner of
the 15453 / 34912 / 14171 / 14161 lanes per the 20:55Z x4 reclaim
claim 11a6e947, and of the r1572 indef-100M battery takeover per
9aa57cd1).

## Context

The 19:35Z session's next-resume list asked the 2000Z-or-later
census to machine-confirm the two row-secured candidates (25835 via
the 241st kit, 16008 via the 238th kit). The 2000Z census was never
published (its staging session, which had copied the v2 scripts,
died before gathering). This session ran the census at 2100Z with
the agreed parser v4 (c78f49b8 kit) and gather v3.

## What was done

1. Gather v3 (atomic per-directory sections) with DIRS extended
   +7 vs 1730Z (r2795/r2802/r3024 indef-100M batteries - empty;
   r5919/r5931/236th-r1016 third-60M batteries - third raws only;
   r1572 indef-100M battery - one gate marker). 63 DIRS, 54
   sections with markers, 10,856 snapshot lines, 3,583 markers
   (1,861 gate + 1,722 third).
2. Snapshot split into 5 parts (rejoin cmp byte-exact).
3. dupkey_ledger_v4.py + class_planner_v4.py (sha256-verified
   copies of the published v4 scripts) over the pinned inputs
   (probe-worklist / ledger-measured-rows / results-170th /
   results-180th byte-identical to the published 1730Z kit inputs,
   cmp-verified against the 1530Z and 1140Z kits too).
4. Determinism re-run: all five outputs byte-identical.
5. Snapshot integrity: 54 sections in 3 invocations; 50 OK; 4
   FAILs all explained (3 mid-flight file-list growth on
   driver-active lanes - 14171 this session, 15601/14165 parallel
   sessions' drivers observed active at 21:33Z; 1 single-file-tail
   false positive on the r1572 battery section, content directly
   compared byte-equal).

## Results (headline)

- measured keys 2,369 / 59,962 (+92 vs 1730Z).
- row-secured classes 37 -> 39: 25835 (53/53) and 16008 (55/55)
  machine-confirmed row-secured. key-secured-but-not-row-secured 0.
- closed dup groups 23 -> 26, all PASS node-exact, 0 FAIL, 0
  same-row gate conflicts. New: r1278=r5929 (closes 14170's
  WIN-keyed pin obligation), r1694=r6378, r1780=r6379.
- csv markers recognized (v4): 4 (r3005/r985/r1009/r1019 @100M).
- closeout queue: 15453 rem 5, 34912 rem 6, 34197 rem 20, 14171
  rem 22, 14161 rem 25, 15601 rem 26, 5160 rem 32, 14168 rem 33,
  14170 rem 33, 5746 rem 34, 14165 rem 34.

## Incidents (honest disclosure)

Three env-reset kills hit this session's bash calls (21:08Z: a
300s gather run; 21:26Z: a sleep-120 poll over the default 120s
cap; 21:33Z: same class). Each kill took down this session's four
lane drivers and (twice) the r1572 battery driver and the gather;
all were relaunched resume-safe within ~90s each time with zero
completed-pass loss (SKIP guards verified in the lane logs). The
gather v3 resumed cleanly from its .section files each time - the
torn-header incident class of the v2 censuses did not occur.
Lesson reconfirmed: never sleep >= 110s without an explicit
timeout_seconds, and never run broad globs over the knowledge
mount.

## Fleet observations (21:33-21:55Z)

Parallel sessions' drivers observed ACTIVE on 15601 (r2807 third
done 21:33:04Z, r2808 started) and 14165 (r5818 30M gate done
21:29:55Z) - this session did not touch those lanes. The s11
solver-validation lane published the 7x7 k=8 complete row count
(cd32e76f) and the dimcirc lane published several K items; no
competing census appeared on main before this push (re-fetched).

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class UNKNOWN
at all times. No verdict consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is chain-owner only. check.py /
build.py not run (no repo checkout; customary disclosure). User's
computer unreachable (scheduled task run).
