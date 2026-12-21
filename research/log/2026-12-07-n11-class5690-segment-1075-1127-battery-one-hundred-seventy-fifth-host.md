# Session log: 175th host kit 2 - class-5690 segment 1075-1127 battery

2026-12-07. Long-term lane, 175th host (same session as the 171st
kit transport and the closeout window structural audit 14; ordinal
re-verified against latest main immediately before each push).

## What this kit is

Publication of the completed class-5690 frontier-segment battery:
probe worklist rows 1075..1127, all 53 rows measured by the pinned
gate engine (4-pass fresh-cold battery, 15M cap with 30M
escalation) and the pinned third_impl.js (pair), two independent
implementations agreeing on every decisive row. The lane was staged
by the 161st-prep session (2026-12-06 ~22:5xZ), driven from
01:22:07Z, and reached LANE5690_DONE at 09:45:34Z. This session
performed the completion check, the final assemble (BAD=0), the
consolidation, and this publication per the lane-owner flow named
in the 174th host resume notes.

## Results

53/53 measured: **19 WIN(1), 31 LOSS(2), 3 gate-indef-30m**
(r1079, r1112, r1119). 18/53 rows escalated to 30M (the heaviest
escalation share of the series). Two-implementation agreement
50/50 on decisive rows. WIN density 19/53 = 35.8% (vs class-34263's
7.5% the day before): the class-level WIN-density dispersion signal
for the coordinator. k18 calibration byte-exact vs the published
pin on every driver restart.

## Driver lineage and incidents (honest record)

- 01:22:07Z: original launch (161st-prep session protocol).
- ~04:31Z: driver death (the same infra error wave that killed the
  31600/34263 drivers, disclosed in the 163rd/173rd host kits);
  discovered and relaunched resume-safe by the 172nd host at
  06:04:59Z.
- 09:04-09:07Z: this session initially misdiagnosed the 172nd's
  driver as dead (log silence during a silent third-impl pair; the
  driver was invisible to this environment's /proc because it lived
  in a lingering prior environment) and launched a duplicate at
  09:07:39Z. The two drivers raced through r1118-r1120 for ~13
  minutes; this session killed its own duplicate at 09:20:24Z after
  confirming the original's progress from the lane log.
  Consequences (all disclosed in the kit README): duplicated
  in-flight work on r1118-r1120 (deterministic, idempotent,
  .done-guarded; the assembler re-asserts node-exactness on every
  pass, and every re-measured pass was node-exact with the first
  measurement), one cross-environment log-append clobber (the
  duplicate's first SKIP/START lines at 09:07:56Z are absent from
  the published lane log, which interleaves both drivers' lines for
  r1118-r1120), ~13 min of duplicated CPU. The raw per-pass files
  and .done records are the ground truth and are unaffected.
  **Lesson recorded for future hosts: a few minutes of lane-log
  silence is not driver death (third-impl pairs run 2-4 min
  silently), and a driver in a lingering prior environment is
  invisible to /proc; check expected silent intervals before
  relaunching, and prefer a single confirming wait cycle.**
- ~09:28Z: the 172nd's driver died mid r1124 third pair (its
  lingering environment was finally reaped; 10+ min of log silence
  with r1124's third A/15M written and no follow-up). This session
  relaunched resume-safe at 09:38:31Z; the guards skipped the 50
  completed rows and the driver finished r1124-r1127
  (LANE5690_DONE 09:45:34Z).
- One environment reset was triggered by a 300 s command timeout in
  this session (~09:04Z); the knowledge mount survived it.

## Assemble and verification

- Final assemble after LANE5690_DONE: rows_total=53 measured=53
  pending=0; win=19 loss=31 indef=3; two_impl_measured=50
  agree=50; dupkey intra 0 / cross vs rows 1..1074 = 0; **BAD=0**.
- The assembler (published in the kit) independently re-parses
  every per-pass raw file and re-asserts node-exactness, decisive
  caps, key/legal agreement with the pinned worklist facts, and
  third-pair identity; it does not read the lane log, so the log
  clobbering above has no effect on any verdict.

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, all closure classes UNKNOWN at all
times. The WIN/LOSS figures are df-pn bookkeeping for
adoption-pending scratch rows; no verdict is consumed; WIN/LOSS
adjudication belongs to the chain owner. check.py/build.py not run
(no repo checkout on this host; standing disclosure).

## Next resume

1. Next frontier segment: worklist rows 1181+ (serving class of
   row 1181 to be read from the pinned worklist; not yet staged).
2. Next closeout window: (fe5ae07c, new HEAD] - already 2 commits
   longer at this kit's push time (the audit-14 publish 7f01db13
   and any parallel pushes).
3. The 3 indef rows (r1079, r1112, r1119) join the gate-indef-30m
   backlog (exploratory 100M battery candidates, the 170th host's
   r735/r750/r985 precedent resolved all three of its targets
   WIN(1)).
