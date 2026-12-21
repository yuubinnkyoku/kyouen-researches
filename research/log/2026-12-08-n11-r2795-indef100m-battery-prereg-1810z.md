# 2026-12-08 n11 r2795 indef-100M battery pre-registration (BEFORE launch)

Session: 2026-12-08 ~17:40Z long-term-lane session (owner of the 15601
lane, re-reclaim 7dc465af; preverify publication 67b9dcf6).

## Row

r2795 (class-15601, probe worklist row within segment 2780-2835):
gate 15M 4/4 INDET -> 30M 4/4 node-exact INDET (r2795.done
"0 30000000 30000000 indef"), third A INDET at 30M (runlimit:cap; lane
log 16:56:49Z). Independent preverify re-derived both sides from raws
(67b9dcf6). No exploratory 100M resolution exists for r2795 anywhere
(checked against the lane dir and the ledger), so this battery is the
FIRST 100M attempt - same protocol as the r3005 battery (232nd kit
75a72f6c): gate 4 fresh-cold passes @100M, then third A/B pair @100M.
4/4 INDET at 100M -> recorded indef-100m, no further escalation here.

## Pins (staged on the mount, sha256 prefix)

- bin/host_bin 36542394eb3f7ab0 (fleet pin, cmp-copied from the 15601 lane)
- third/third_impl.js 08ea958ff59c3234 (fleet pin)
- input/k18.input.csv 40a6aa78aa4eb769 (fleet pin; k18cal expects gate
  "88,0,15000000,2,2794769" x2 and third prefix
  "third,k18cal,5,88,88,2,3206199,1825665")
- input/r2795.input.csv 74fa01bef44b5809 (cmp-verified byte-identical
  to the 15601 lane input; key 1154056200606711809:64, legal 98)
- scripts/battery100m_r2795.sh (bash -n OK; adapted from the 232nd-kit
  battery100m_r3005.sh, corrected blob 36bd3ce8)

## Launch plan (disclosed BEFORE launch)

The battery launches when a core frees up on this session's 2-core box
(the two lane drivers 15601/34197 currently occupy both cores; the
15601 lane is expected to complete first, ~19:30-20:00Z). Deadline
+3h from launch. Resume-safe per-pass raws on the knowledge mount;
DEADLINE_STOP leaves partial passes resumable. Verdicts are NOT
consumed; the row remains adoption-pending scratch. Standard 11x11
empty board and all closure classes remain UNKNOWN.
