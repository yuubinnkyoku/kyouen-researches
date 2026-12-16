# n11 185th class-14102 lane mid-flight integrity audit (0610z, 2026-12-16)

Independent read-only audit of the in-flight `_n11-185th-class14102-lane`
(worklist rows 3284..3339, full class 14102, the last pin-horizon
forward-side discharge path via far row r3338). The lane is owned by the
0521z resume claim `e32d0067` (fresh 3h deadline, harvest later); this
kit OBSERVES only — no lane file was created, modified, or deleted by
this session. All checks re-derive from the lane output raws, the driver
log, the facts file, and the pinned inputs; nothing is taken from the
driver's own accounting.

## Why

The lane survived TWO driver deaths before this audit (log shows three
LANE14102_START lines). After a mid-third death (r3295) and an earlier
mid-gate death (r3285, first run), the resumed output needed an
independent integrity pass BEFORE harvest: partial writes, silent
re-measurement drift, or a broken resume guard would otherwise surface
only at assembly time. This audit closes that gap early and pre-verifies
the r3338 backward-pin discharge reference.

## Method

- `scripts/audit_midflight.sh` — per-row re-derivation over the
  completed rows r3284..r3309 (26 rows at audit time): gate 4/4
  node-exactness (replay fields 4-8) at 15M and, where escalated, 30M;
  done-file consistency vs re-derived result/nodes; third A/B pair
  identity (fields 1-8,10-, wallS excluded); two-impl verdict agreement;
  key/legal/stones agreement with the facts file; replay_done markers;
  empty .err; protocol-shape file inventory (no unexpected caps/passes);
  indef-third shape; k18cal pin re-check; queue/worklist/facts global
  checks (class uniformity, boundary rows 3283/3340).
- `scripts/logvout.sh` — driver-log-vs-output consistency: every
  "node-exact result/nodes" and "third pair node-identical" log line
  must match the corresponding .done/.third.done file verbatim; abnormal
  marker sweep (NOT_NODE_EXACT / PAIR_MISMATCH / GATE_PARSE_FAIL /
  FACTS_READ_FAIL / stale-corrupt re-run lines); launch/SKIP accounting.
- `scripts/check_r3338_pin.sh` — the r3338 backward-pin discharge
  checker for the harvest session (see Finding 5). Run it after the lane
  completes; it is PENDING-safe while the lane is in flight.
- All three scripts were run 3x each: byte-identical (md5 pinned in
  MANIFEST; run1==run2==run3).

## Results (audit window 06:05-06:12Z, rows r3284..r3309 complete)

- AUDIT: PASS=60 BAD=0 (queue 56 rows in order; facts 56; class 14102
  uniform; boundaries 26776/1924; k18cal gate pin
  `88,0,15000000,2,2794769` exact; k18cal third prefix
  `third,k18cal,5,88,88,2,3206199,1825665` exact; 26/26 rows: gate 4/4
  node-exact, done consistent, third pair node-identical, two-impl
  agree, key/legal/stones match, no partial writes, no stray files).
- LOGVOUT: PASS=52 BAD=0; NO_ABNORMAL_MARKERS; launches=3 skips=12.
- Per-row gate results (adoption-pending scratch, NOT board verdicts):
  win(result=1)=6 rows, loss(result=2)=20 rows, indef-third=1 (r3294).
- hi=0 keys: 22 of the 26 audited rows (facts total: 26 of 56).
- third/gate node ratio over 25 resolved rows: 1.146..1.206
  (observation only; b36-b41 band ~1.19).

## Findings

1. **Death history correction (evidence: lane log snapshot).** The lane
   had TWO driver deaths, not one: death #1 between 04:11:30 (START
   r3285, first launch) and 04:23:40 (second LANE14102_START), i.e.
   mid-gate on r3285; death #2 between 04:45:38 (r3295 gate done +
   third.A written) and 05:20:15 (third LANE14102_START), i.e.
   mid-third-B on r3295. Earlier session records (x1mount addendum A5)
   captured only death #2. The 0521z claim wording "two observed driver
   deaths" matches the log.
2. **Resume-safety verified end-to-end.** 12 SKIP lines cover exactly
   the pre-death completed rows (r3284 at launch 2; r3284..r3294 at
   launch 3); r3285 and r3295 are the only re-STARTed rows; r3295's
   pre-death third.A@15M was retained by the stale-guard (valid prefix,
   field6 in {0,1,2}) and the post-resume third.B@15M completed the
   pair node-identically (nodes 7,407,726 both sides, wallS differs as
   designed); zero stale/corrupt re-runs; zero partial-write files in
   the completed set (all .done/.third.done well-formed, all .err
   empty, all .out carry replay_done).
3. **r3294 indef-third flag (harvest must handle).** Gate resolved
   LOSS(2) 4/4 node-exact @30M (26,587,382), but the third battery is
   INDET at both caps (A@15M runlimit:cap, A@30M runlimit:cap,
   third.done `0 30000001 30000000 indef`, no B pass — protocol-
   conformant per the driver's INDET-at-30M branch). Two-impl coverage
   for r3294 is therefore incomplete at lane caps. Escalation (b41
   40M-precedent) or gate-only acceptance is the chain-owner's call;
   the harvest/assembly report must carry this row explicitly.
4. **r3310 gate-indef-30m observed at snapshot time** (first gate-INDET
   row of the lane; done `0 30000000 30000000 indef`; third battery was
   still running at 06:12Z). Not part of the audited set; recorded as
   in-flight observation.
5. **assemble_lane14102.py does NOT machine-check the r3338 backward
   pin.** The pin (gate 15M result=2 @7,230,832, 143rd class-14103
   gate lane row 634) appears only in the docstring and in the report
   prose; no code compares r3338's measured gate against it. The lane
   README makes this check a MUST at assembly ("checked node-exactly
   ... any mismatch flagged immediately"). This kit provides
   `scripts/check_r3338_pin.sh` (bash, mount-path-based, PENDING-safe):
   the harvest session MUST run it (or an equivalent check) and record
   the result before claiming the r634-group discharge. At publication
   time it reports PENDING with the reference and facts pre-checks
   passing (2 OK, 0 BAD).
6. **r3338 discharge reference pre-verified.** 143rd lane
   `asm/results-gate-14103.csv` row 634 reads
   `634,1190357676509364256:0,94,15000000,2,7230832,4,C` (readable on
   the mount, re-read this session) and the lane facts row 3338 is
   `3338,1190357676509364256:0,94` — key and legal match exactly. The
   discharge comparison will be `r3338.done == "2 7230832 15000000"`
   plus third-pair agreement (verdict 2). Note the 143rd pin is
   gate-only: the lane's r3338 third pair is the FIRST third
   measurement of this key (no third pin exists).
7. **r26286 forward-dup: still unmeasured.** Full-depth mount search
   for `r26286*` at audit time returned nothing, so no forward pin
   obligation has arisen for r3293 (r1717 mechanism: obligation is
   created only if the other side is measured first). Re-check at
   harvest time.
8. **host_bin not verifiable from this sandbox replica this turn.**
   The mount exposes the dirent (14,559,624 bytes) but open() fails
   with ENOENT across ALL lane copies tried (185th, 143rd, 160th,
   230th) — a mount-sync limitation this turn, not a lane defect (the
   driver's own sandbox clearly has a working binary: all rows
   produced valid output). The sha256 pin 36542394... could not be
   re-hashed from here; the k18cal functional calibration (exact pin
   match `88,0,15000000,2,2794769`, plus third prefix match) stands as
   the available evidence. Disclosed per the no-unverifiable-claims
   rule.
9. **ETA correction (observation).** Third-launch pace over 14 rows
   (r3296 START 05:20:39 -> r3310 START 06:02:51) is ~181 s/row
   (range 72..449 s; escalation rows cost more). 30 rows remain at
   snapshot: r3339 ETA ~07:35Z, r3338 ETA ~07:30Z — INSIDE the launch-3
   deadline 08:20:05Z (=1797409205) with ~45 min margin, unless the
   remaining rows skew heavy (r3310 already went gate-indef, its third
   still running). The earlier 6-min/row estimate (based on two
   adjacent escalation rows) was too pessimistic; a 4th resume is NOT
   yet indicated, but the deadline arithmetic should be re-checked at
   the next observation.

## Epistemic state

Standard 11x11 empty board UNKNOWN (unchanged). All lane rows are
adoption-pending scratch; verdicts NOT consumed; WIN/LOSS adjudication
is chain-owner only; result=1/2 here are per-row df-pn gate results,
NOT board verdicts. check.py/build.py not run (no repo checkout in
sandbox; n11-lane convention). PC unreachable (scheduled task run);
the knowledge mount was reachable this turn (read-only use).

## Files

- evidence/: lane-log-snapshot-0612z.txt (driver log, 101 lines),
  lane-state-0612z.txt (audit-time state), pinref-143rd-row634.txt
  (r634 reference row).
- output/: audit-run{1,2,3}.txt, logvout-run{1,2,3}.txt,
  pincheck-run{1,2,3}.txt (3x byte-identical each).
- scripts/: audit_midflight.sh, logvout.sh, check_r3338_pin.sh.
- MANIFEST-sha256 pins every file in this kit.
