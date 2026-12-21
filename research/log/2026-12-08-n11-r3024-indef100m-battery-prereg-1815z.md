# 2026-12-08 n11 r3024 indef-100M battery pre-registration (BEFORE launch)

Session: 2026-12-08 ~17:40Z long-term-lane session (owner of the 34197
lane, 15:25Z claim 21872379 via the 15:07Z session; 17:40Z continuation
re-reclaim 7dc465af; preverify publication 67b9dcf6).

## Row

r3024 (class-34197, probe worklist row within segment 3004-3059):
gate 15M 4/4 INDET -> 30M 4/4 node-exact INDET (r3024.done
"0 30000000 30000000 indef"), third A INDET at 30M (runlimit:cap; lane
log 17:51:22Z "r3024 third INDET at 30M"). This is the segment's
second indef row after r3005, which was resolved LOSS(2) @100M
two-impl by the 232nd kit (75a72f6c). No exploratory 100M resolution
exists for r3024, so this battery is the FIRST 100M attempt for the
row - same protocol: gate 4 fresh-cold passes @100M, then third A/B
pair @100M. 4/4 INDET at 100M -> recorded indef-100m, no further
escalation here.

## Pins (staged on the mount, sha256 prefix)

- bin/host_bin 36542394eb3f7ab0 (fleet pin, cmp-copied from the 34197 lane)
- third/third_impl.js 08ea958ff59c3234 (fleet pin)
- input/k18.input.csv 40a6aa78aa4eb769 (fleet pin)
- input/r3024.input.csv 60500f21029333b7 (cmp-verified byte-identical
  to the 34197 lane input; key 1152921505680719873:67108864, legal 98)
- scripts/battery100m_r3024.sh (bash -n OK; derived from the r2795
  battery script published at 2f58e051, itself adapted from the
  232nd-kit battery100m_r3005.sh corrected blob 36bd3ce8)

## Launch plan (disclosed BEFORE launch)

Launches when a core frees on this session's 2-core box (both cores
currently serve the 15601/34197 lane drivers). Deadline +3h from
launch. Resume-safe per-pass raws on the knowledge mount;
DEADLINE_STOP leaves partial passes resumable. Verdicts are NOT
consumed; the row remains adoption-pending scratch. Standard 11x11
empty board and all closure classes remain UNKNOWN.
