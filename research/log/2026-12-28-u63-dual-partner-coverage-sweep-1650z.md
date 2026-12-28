# 2026-12-28 u63 dual-partner coverage sweep (1650z long-term lane, 1450z continuation)

Session: the 1450z lane's continuation after the 1530z third-party xcheck
kit publication. First: the deferred group-4 push (dual-partner CSV) was
completed (commit 0ebc9898) and the fetch-back verification of all 13 kit
files found 5 files corrupted in transit by the earlier pushes
(README.md 10293->10302B with a widened table separator, audit-log.txt
same-length single-byte substitution, two input CSVs and build_xcheck.py
length-drifted); the local files matched MANIFEST-sha256 10/10, so the
corruption was on the publish path; all 5 were re-pushed via the
file_system.read_file -> push_files transfer-zero method (commit
b660f382) and the final fetch-back is 13/13 byte-exact.

Main work this session: the per-key coverage sweep deferred by the 1530z
kit ("~115 kit fetches"). All 35 partner battery kits with a battery-era
publish were resolved to exact paths from their closure/stake commits,
their output/raw listings enumerated, and every dual key checked for a
done-{kid}.txt; all 25 measured keys' verdicts were read from the done
files with INDET escalations resolved against the closure commit
messages; the 15 pending keys of the in-flight/stale batteries were
verified IN-WORKLIST against their 62-key worklists; and the 12-18
public verdict ledger (3,015 unique keys) was re-verified to contain 0 of
the 345 dual keys.

Result (kit n11-u63-dual-partner-coverage-sweep-1650z-20261228, audit
7/7 PASS): 25/345 measured at the partner battery = 21 LOSS-resolved
(20 @15M + 436472 @30M battery) covering 18 distinct new63 classes with
at least one inheritable LOSS measurement (6526, 9399, 9486, 10897,
12124, 12166, 12243, 14593, 14672, 14711, 14783, 23768, 23769, 30635,
33006, 33877, 33880, 34598), 1 WIN (954144, the already-published 33879
witness; no new citation-closable candidate), 3 INDET unresolved (323428,
274934, 369389). 15 pending in in-flight/stale worklists (the five
new63 classes 17121/30653/34321/34919/34942 each have two in-flight dual
partners), 70 not measured by closed/stalled batteries, 12 no battery
(u62 citation skips), 223 pre-window (no battery-era kit, 0/345 ledger
overlap).

Notable for the queue: 6526 (viable_rank 212, next unclaimed fail-close
item) has one inheritable LOSS (223864 via the 9609 FULL-LOSS battery);
a future 6526@63 battery would start from 62 unmeasured keys instead of
63 if the chain owner adopts measurement inheritance. Inheritance and
adjudication remain the chain owner's exclusive right.

11x11 empty board UNKNOWN; verdicts not consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
exclusive right; check.py/build.py not run (PC unreachable, scheduled
task).
