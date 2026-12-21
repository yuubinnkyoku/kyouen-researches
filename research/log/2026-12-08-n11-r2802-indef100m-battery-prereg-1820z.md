# 2026-12-08 n11 r2802 indef-100M battery pre-registration (BEFORE launch)

Session: 2026-12-08 ~17:40Z long-term-lane session (owner of the 15601
lane, re-reclaim 7dc465af; preverify 67b9dcf6; r2795 battery
pre-registration 2f58e051).

## Row

r2802 (class-15601, probe worklist row within segment 2780-2835):
gate 15M 4/4 INDET -> 30M 4/4 node-exact INDET (r2802.done
"0 30000000 30000000 indef"), third A INDET at 30M (runlimit:cap; lane
log 18:14:16Z "r2802 third INDET at 30M"). Second indef row of the
segment found in-flight (after r2795, pre-registered 2f58e051). No
exploratory 100M resolution exists for r2802; this battery is the
FIRST 100M attempt for the row, same protocol as the r2795/r3005
batteries.

## Pins (staged on the mount, sha256 prefix)

- bin/host_bin 36542394eb3f7ab0 (fleet pin, cmp-copied from the 15601 lane)
- third/third_impl.js 08ea958ff59c3234 (fleet pin)
- input/k18.input.csv 40a6aa78aa4eb769 (fleet pin)
- input/r2802.input.csv (cmp-verified byte-identical to the 15601
  lane input; key 1154047404513689603:64, legal 96)
- scripts/battery100m_r2802.sh (bash -n OK; derived from the r2795
  battery script published at 2f58e051 via sed, ROW/LO/HI/LEGAL/paths
  substituted, zero unintended r2795 references)

## Launch plan (disclosed BEFORE launch)

Launches when a core frees on this session's 2-core box. Deadline +3h
from launch. Resume-safe per-pass raws on the knowledge mount;
DEADLINE_STOP resumable. Verdicts NOT consumed; row remains
adoption-pending scratch. Standard 11x11 empty board and all closure
classes remain UNKNOWN.
