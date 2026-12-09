# n11 246th host kit closeout: r5919/r5931 third-60M replication battery (acc00d42 prereg closed)

Session: 2026-12-09 ~00:10Z long-term-lane session (reclaim claim
04f5c9e1 for the four orphaned lanes 14161/14168/14170/14171,
relaunched 00:09Z). This log closes out the acc00d42-preregistered
battery and records the duplication incident honestly.

## What was done

1. Discovered at session start that the acc00d42 prereg (23:17:34Z,
   r5919/r5931 third-60M battery) duplicated already-published work:
   the 237th host kit (59b7128c, 18:54Z) had resolved r5919 and the
   239th host kit (69f265d7, 19:46Z) had resolved r5931, both BEFORE
   the prereg was pushed. The prereg's "60M battery pending" premise
   and the 23:16Z preverify 8da547d8's row list were stale relative
   to main.
2. Completed the battery rather than discarding it: the gen-1 owner
   env died ~23:44Z with r5931 B in flight; this session's gen-2 run
   (BATTERY_RESUME 00:09:44Z, 3 SKIP lines for the completed sides,
   r5931 B done 00:19:22Z, BATTERY_END 00:19:24Z) finished the last
   side under the same pinned engine and protocol.
3. Published the full raw set as the 246th host kit
   (research/experiments/n11-third60m-battery-r5919-r5931-replication-two-hundred-forty-sixth-host/)
   with verify-third60m-246th.py: **VERIFY_BAD=0 (34 gates ok)**,
   including cross-kit node-identity gates against the published
   237th/239th raws.

## Results (replication, all node-identical to the published kits)

- r5919 (class 14170, key 1152921504606847009:68719476738, legal 97):
  third @60M result=1 @30,483,305, clean, A/B node-identical
  (wall 545.94/481.85 vs the 237th kit's 202.10/194.72 - CPU-shared
  host, wallS excluded from identity). Identical to 59b7128c.
- r5931 (class 14170, key 1152921504606851104:68719476738, legal 104):
  third @60M result=1 @31,921,560, clean, A/B node-identical
  (wall 542.62/573.91 vs the 239th kit's 90.22/88.36). Identical to
  69f265d7.
- ttOverwrites match too (26,289,001 / 27,727,256): these are now
  the third and fourth independent 60M confirmations of each row.
- Two-impl agreement with the published gate verdicts (both WIN(1)
  @30M) holds; the escalation-family pattern (third ~1.2x gate
  nodes) continues.

## Process lesson (recorded for future preregs)

Before writing any escalation prereg, re-check main for an
already-published resolution of the same row. The 23:17Z prereg
session checked main for competing *claims* but not for
already-published *resolution kits*; the 237th/239th kits were 4-5
hours old, directly on main, and named the rows in their commit
messages. A list_commits scan for the row id (r5919/r5931) before
the prereg would have prevented the duplicate battery. The same
check is now part of this session's reclaim claim (04f5c9e1) and
should be part of every future prereg.

## Lane state at publication (this session's 4 drivers, all running)

- 14161: r5778 gate 30M 4/4 node-exact WIN(1) @29,379,147 (00:16:17Z,
  15M INDET -> 30M escalation); third pair in flight at reset;
  40/58 rows done.
- 14168: r5881 LOSS(2) two-impl closed 00:20:21Z (gate @9,877,338
  @15M + third @11,365,431); r5882 started; 28/58 rows done.
- 14170: r5936 LOSS(2) two-impl closed 00:14:23Z (gate @13,920,912
  @15M + third pair @30M @16,513,041, cap-asymmetry); r5937 started;
  26/58 rows done (r5919/r5931 resolved externally per the 237th/
  239th/246th kits).
- 14171: r2766 WIN(1) two-impl closed 00:16:33Z - gate WIN(1)
  @7,653,487 @15M is node-exact with the r638 pin (class-14103,
  143rd kit), closing that dupkey obligation; third pair WIN(1)
  @8,858,144 @15M; r2767 started; 43/56 rows done.
- One hosting-env reset at ~00:21Z (sleep-length bash timeout,
  this session's own mistake - commands must stay well under the
  300s cap) killed the 4 drivers mid-flight; all relaunched 00:22Z,
  resume-safe SKIP chains confirmed in all four lane logs.

Epistemic state: 11x11 empty board UNKNOWN; 19 roots, two-stone
root {60,27}, third move {100,108}, S2 and all closure classes
(14161/14168/14170/14171 included) UNKNOWN at all times; no verdict
consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
chain-owner only; nodes/wall_s are df-pn bookkeeping. check.py /
build.py not run (no repo checkout on this host; standing
disclosure).
