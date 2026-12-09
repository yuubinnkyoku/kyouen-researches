# 1016-lane dup-partner predictions ADDENDUM, pinned 2026-12-09 ~16:0xZ
# BEFORE the driver reaches r2198 (driver position at pin time: r2181
# gate in flight; r2198-r2220 unmeasured; r2166-r2180 closed).
# Pinned by the ~14:00Z long-lane session (5746 closeout owner 575aa542;
# 1016 reclaim claim b22b3613; this session relaunched the 1016 driver
# 15:51:47Z after the 14:16:32Z generation died at 14:27:30Z).
#
# The base predictions file dup-partner-predictions-1016.txt (sha256-pinned
# 315ff084edd29a979c011172395c03b55728208ee2019df20cf2348ac09f4b59, pinned
# by the 14:0xZ session BEFORE its relaunch) remains UNMODIFIED and operative;
# this addendum supplements it. It was triggered by running the pinned
# second-implementation cross-check verify_closeout_1016.sh (published
# pre-completion 40de04d3, git blob a91f22b118dc538e8008054a816c7365b5c904f1,
# transcription blob-verified before any run) MID-LANE on the real raws:
# CLOSEOUT1016_OK=144 BAD=3, x2 byte-identical. The S3 block did exactly its
# documented job ("never trust the comment: recompute every same-key partner
# of rows 2166..2220") and found the base map incomplete.
#
# FINDING 1 (13th forward-dup pair; the base comment map lists 12):
#   key 1297071877054791808:8 (legal 94) is shared by THREE worklist rows:
#     r2198  (class 1016, this lane's row - UNMEASURED at pin time)
#     r32524 (class 1088 - UNMEASURED; no 1088-class lane dir on the mount)
#     r44971 (class 1054 - UNMEASURED; already pinned in the base map)
#   The base map listed only r2198=r44971(1054) and missed r2198=r32524(1088).
#   Machine-derivation: awk string-key re-derivation over the pinned worklist
#   (202992f5...), S3.forward-pairs expected 12 got 13; the extra derived
#   line is "2198 32524 1088"; direct key readback confirms all three rows
#   carry lo=1297071877054791808 hi=8 legal=94.
#   OBLIGATION (pinned BEFORE r2198 is measured): when this lane measures
#   r2198, it creates node-exact reproduction obligations toward BOTH
#   r32524 (class 1088) and r44971 (class 1054). Whichever partner lane
#   measures second must reproduce the r2198 raws node-exactly (gate 4/4
#   node-exact at the same budget + third pair-identical), per the standing
#   dup-obligation convention. No verdict expectation is pinned (partners
#   unmeasured; verdict-only obligations).
#
# FINDING 2 (cross-check script bug, NOT a data problem; closeout-edition fix
# pinned here): P7.k18cal-third-fleet-identical-5746 FAILs because it diffs
# the WHOLE k18cal.third.txt files, which include the nondeterministic wall
# field (field 9: 23.71 on the 1016 lane vs 36.52 on the 5746 lane). All
# deterministic fields agree byte-exactly (verdict 2, nodes 3206199/1825665,
# key 1152921504606848033:268435456, status clean, quads=95670,
# ttOverwrites=66792, memoPower=22); the P7 exact pin (cut -d, -f1-8) PASSES.
# The 14:0xZ session's own resume note anticipated this ("P7が実レーンFAIL時は
# k18cal rawから再pin"). Closeout editions of the cross-check should compare
# wall-excluded (cut -d, -f1-8,10-) or drop the fleet-identity check; the
# deterministic-fields agreement recorded here serves as the cross-lane
# calibration identity evidence.
#
# Epistemic state: 11x11 empty board UNKNOWN. Class 1016 UNKNOWN. Verdicts
# NOT consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
# chain-owner only. check.py / build.py not run (no repo checkout; standing
# disclosure). User's computer unreachable (scheduled task run).
