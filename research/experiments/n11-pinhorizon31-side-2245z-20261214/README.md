# n11 pin-horizon forward side kit, batch 31 (2245z claim, 2345z reclaim, 2026-12-14/15)

Thirty-first batch of the 1530z pin-horizon series (kits 2aa7bc5a
through batch 13 orphan-reclaim 31c54de6 + 1ee1bc095, batches 14-17
by the 1915z session, batch 18 + 20 by the 1930z session, batch 19 +
21 + 24 + 26 by the 2010z session, batch 22 + 23 + 25 by the 2050z
session, batch 27 by the 2115z session, batch 28 by the 2139z
session, batches 29 + 30 by the 2245z session). Early discharge of
six more cheap future pin obligations. Claimed by the 2245z
long-lane session (2026-12-14), orphaned mid-batch by container
death, and completed + published by the 2345z reclaim session
(2026-12-15) under the b13/b17/b25/b26 orphan-reclaim precedent
(the 0105z xcheck session recorded the orphan state and prescribed
mount-valid reclaim).

SELECTION BASIS (disclosed in the claim): same-session continuation
of the 22:44-22:50Z whole-mount re-derivation documented in the
batch-29 claim 593d2bd6 (3,244 r<N>.done + 3,099 r<N>.third.done +
13 r<N>.esc.done, 3,156 distinct rows, 3,048 both markers; 3,597
dup groups of the pinned probe worklist sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
exact string key comparison per the 1731z awk-precision erratum
83cf1608; 43 qualifying groups / 47 open far rows at crossing
time), minus the batch-29 six and the batch-30 six. These six rows
are the next cheapest by partner gate node count: partner gate
nodes 8,206,532 / 8,305,922 / 8,386,423 (x2) / 8,522,015 /
8,879,574, continuing directly above batch 30's maximum
(8,172,594).

ACCOUNTING DISCLOSURE (strict same-cap partner criterion): after
the batch-30 discharge the open obligation set was 33 qualifying
groups / 35 open far unmeasured rows (batch-30 session snapshot);
this batch discharges six rows in five distinct groups (the r2244
group is exactly-3-member and both far members are discharged
here), after which the set is 28 qualifying groups / 29 open far
rows (before any later batch; to be re-derived by the next
selecting session per protocol).

| row | partner | key | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|----------|-------|----------------------|----------------------|
| r39372 | r1735 | 1153484454560276480:544 | 157682 | 83 | 4227 | 6040 (173rd) |
| r47880 | r1519 | 1152921508910202880:33554434 | 427031 | 87 | 12545 | 14743 (169th) |
| r28963 | r2244 | 1152923737989840896:131200 | 197383 | 83 | 5291 | 6203 (173rd) |
| r39868 | r2244 | 1152923737989840896:131200 | 197383 | 83 | 5258 | 6203 (173rd) |
| r23550 | r1452 | 3531103582835245056:0 | 210875 | 81 | 6062 | 11490 (168th) |
| r7249 | r1347 | 1152921504607899648:68719476737 | 414090 | 96 | 12184 | 34912 (166th) |

GROUP STRUCTURE (disclosed, enforced by the verifier S1): four
groups are EXACTLY-2-MEMBER (r1735, r1519, r1452, r1347 partners)
and one group is EXACTLY-3-MEMBER (r2244 + r28963 + r39868; both
far members discharged in this one batch, closing the group
completely, b15 r718 / b19 r2260 / b29 r2224+r739 precedent).
All six row classes (4227/12545/5291/5258/6062/12184) verified
UNSTAGED at claim time (no mount directory of any kind;
re-checked fresh by the reclaim session). Host-era rows (<= 544)
excluded per the 1515z map convention (all six rows > 544).

CLAIM-BEFORE-MEASURE (disclosed): original claim commit published
23:43:24Z (research/log/2026-12-14-n11-pinhorizon31-side-claim-2245z.md),
strictly before PINHZ31_START 23:44:22Z (the driver logs the START;
58-second margin). The expected partner ledgers were re-read from
the lane outputs on the knowledge mount and pinned verbatim in the
claim. RECLAIM CLAIM (also before the resumed measurement):
research/log/2026-12-15-n11-pinhorizon31-reclaim-claim-2345z.md,
commit 9885d92b, published 23:49Z 2026-12-15, strictly before the
reclaim measurement lines 23:50:16Z.

## Result (PINHZ31_OK, 0 conflicts)

All six rows measured (2026-12-14 23:44:22Z through 2026-12-15
23:53:20Z across the two sessions) and every value reproduced the
partner ledger node-exactly (gate 4/4 node-exact @15M on replay
fields 4-8 + third A/B pair-identical @15M on fields 1-8,10-,
wallS excluded):

- r39372 == r1735  WIN-form (1)  gate @8,206,532 / third @9,609,723
- r47880 == r1519  LOSS-form (2) gate @8,305,922 / third @9,733,406
- r28963 == r2244  LOSS-form (2) gate @8,386,423 / third @9,664,757
- r39868 == r2244  LOSS-form (2) gate @8,386,423 / third @9,664,757
- r23550 == r1452  WIN-form (1)  gate @8,522,015 / third @9,934,975
- r7249  == r1347  WIN-form (1)  gate @8,879,574 / third @10,491,093

GATE_PARTNER_MATCH 6/6, THIRD_PARTNER_MATCH 6/6, PINHZ31_CONFLICT 0.
r39372/r23550/r7249 are WIN-form matching their WIN-form partners;
r47880/r28963/r39868 are LOSS-form matching their LOSS-form
partners; no WIN/LOSS disagreement anywhere. All five groups are
now fully closed: every far member has a complete measured ledger
matching its partner. A final resume re-run SKIPped all six rows
(resume-safe, zero loss, 23:54:38Z, rc=0). After this batch the
open obligation set is 28 qualifying groups / 29 open far
unmeasured rows (snapshot: 33 groups / 35 rows after batch 30,
minus the 6 discharged rows in 5 distinct groups, before any later
batch).

## Reclaim provenance and execution shape (disclosed)

The 2245z session launched PINHZ31_START 23:44:22Z and its
container died mid-batch: rows r39372/r47880/r28963/r39868
completed fully (gate 4/4 + third pair, GATE/THIRD_PARTNER_MATCH
each), r23550's four gate passes completed on disk (each
`81,0,15000000,1,8522015`, 4/4 node-exact, all stderr empty) but
the container died before the aggregation step, and r7249 never
started. The log ends at "23:54:50 START r23550" (original
session). No kit, no further batch-31 commits; the 45-min orphan
threshold passed at ~00:44Z and the 0105z xcheck session recorded
the orphan state at 01:07Z with the mount-valid reclaim
prescription.

The 2345z reclaim session (2026-12-15, this kit) re-verified the
bank state, re-read all five partner ledgers from the lane raws on
the knowledge mount (all identical to the claim pins), re-checked
freshness (no new done/third/esc markers anywhere under _n11*
since 2026-12-15 00:00Z), published the reclaim claim (9885d92b),
and resumed the same bank with a reconstructed resume-safe driver:
the four done rows SKIPped, r23550's existing gate passes
aggregated (no re-run; replay_done guards), r23550's third pair
run fresh, r7249 measured fully fresh, first PINHZ31_DONE
23:53:20Z, final all-SKIP resume re-run 23:54:38Z rc=0. The
reclaim measurement ran as one single-threaded nice-19 foreground
invocation (~3 minutes) in this container; no other lane driver
was running.

The published driver scripts/measure_pinhz31.sh is a disclosed
reclaim-side reconstruction from the published batch-30 driver
(measure_pinhz30.sh) with the batch-31 row table, BANK/WORK
constants and PINHZ31 log-tag (b25/b26 reclaim precedent); the
original 2245z driver script was lost with its container. It is
byte-identical to the script that executed the reclaim-side work
(r23550 aggregation + third, r7249 full, final re-run); the four
done rows and r23550's gate passes were produced by the original
session's driver under the same pinned protocol. All raws in
output/ are byte-copies of the append-only bank originals
(_n11-pinhorizon31-side-2245z-20261214-bank on the knowledge
mount; cmp-verified at staging). No log line was edited or
removed; the two sessions' lines interleave across the day
boundary (only the START banner carries a date).

## Verifier

`python3 scripts/verify_pinhz31.py <kit-dir>` -- self-contained
(no lane mount, no network): re-derives every pinned value from
the kit's own files (dup-key identity from the shipped worklist
lines, per-row disclosed group sizes 2/2/3/3/2/2, gate 4-pass
node-exactness, third pair identity, partner witness cross-row
agreement modulo row id, done markers, log hygiene including the
disclosed two-session resume shape and SKIP tail, driver
disclosure pins).
PINHZ31_OK checks=456 BAD=0, verified twice byte-identically
(stdout and stderr, stderr empty).

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all six rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only. result=1/2 are per-row df-pn gate results, not board
verdicts. Standard 11x11 empty board remains UNKNOWN. check.py /
build.py not run (no repo checkout; standing disclosure).
