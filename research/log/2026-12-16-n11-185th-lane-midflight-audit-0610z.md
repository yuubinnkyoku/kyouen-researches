# 2026-12-16 n11 185th class-14102 lane mid-flight integrity audit (0610z session)

Long-term lane session (0610z). The 185th class-14102 lane (the last
pin-horizon forward-side discharge path, far row r3338) was in flight
under the 0521z resume claim `e32d0067` (launch 3 at 05:20:15Z, deadline
1797409205 = 08:20:05Z). This session observed it read-only and ran an
independent mid-flight integrity audit of the completed rows plus a
pre-verification of the r3338 discharge reference. Kit:
`research/experiments/n11-185th-lane-midflight-audit-0610z-20261216/`
(16 files, MANIFEST-sha256 pinned).

## What was checked (all re-derived from raws; driver accounting not trusted)

- audit_midflight.sh over completed rows r3284..r3309 (26 rows at audit
  time): PASS=60 BAD=0, 3x byte-identical. Gate 4/4 node-exact
  (fields 4-8) at 15M / 30M, done-file consistency, third A/B pair
  identity (fields 1-8,10-), two-impl verdict agreement, key/legal/
  stones vs facts, replay_done markers, empty .err, protocol-shape
  inventory, k18cal pins exact (`88,0,15000000,2,2794769`,
  `third,k18cal,5,88,88,2,3206199,1825665`), queue/worklist/facts
  globals (class 14102 uniform, boundaries 26776/1924).
- logvout.sh: every driver-log result line matches the corresponding
  .done/.third.done verbatim (PASS=52 BAD=0, 3x byte-identical); no
  NOT_NODE_EXACT / PAIR_MISMATCH / GATE_PARSE_FAIL / FACTS_READ_FAIL /
  stale-corrupt markers; launches=3 skips=12.
- Per-row gate results (adoption-pending scratch, NOT board verdicts):
  win=6, loss=20, indef-third=1 (r3294). hi=0 keys: 22/26 audited
  (26/56 total). third/gate ratio 1.146..1.206 over 25 resolved rows.

## Findings

1. Death history correction: TWO deaths, three launches (death #1
   04:11:30->04:23:40 mid-gate on r3285; death #2 04:45:38->05:20:15
   mid-third-B on r3295). Earlier records captured only death #2.
2. Resume-safety verified end-to-end: 12 SKIPs cover exactly the
   pre-death completed rows; r3295's pre-death third.A@15M retained by
   the stale-guard, post-resume third.B@15M completed the pair
   node-identically; zero partial writes in the completed set.
3. r3294 indef-third flag: gate LOSS(2) 4/4 @30M (26,587,382) but third
   INDET at both caps (`0 30000001 30000000 indef`, no B pass,
   protocol-conformant). Two-impl coverage incomplete at lane caps;
   escalation (b41 40M precedent) vs gate-only is chain-owner's call.
   Harvest/assembly must carry this row explicitly.
4. r3310 gate-indef-30m observed at snapshot (first gate-INDET row of
   the lane; third still running at 06:12Z).
5. GAP: assemble_lane14102.py does NOT machine-check the r3338 backward
   pin (prose only), despite the lane README making it a MUST. Kit
   provides scripts/check_r3338_pin.sh (bash, PENDING-safe, 3x
   byte-identical, currently PENDING with reference+facts pre-checks
   2 OK / 0 BAD). The harvest session MUST run it (or equivalent) and
   record the result before claiming the r634-group discharge.
6. r3338 discharge reference pre-verified: 143rd lane row 634
   `634,1190357676509364256:0,94,15000000,2,7230832,4,C` readable and
   exactly matches lane facts `3338,1190357676509364256:0,94`.
   Discharge comparison: r3338.done == "2 7230832 15000000" + third pair
   agreement (verdict 2; the r3338 third pair is the FIRST third
   measurement of this key — the 143rd pin is gate-only).
7. r26286 forward-dup (r3293): unmeasured on the mount at audit time
   (full-depth search) -> no forward pin obligation yet. Re-check at
   harvest.
8. host_bin not verifiable from this sandbox replica this turn: dirent
   visible (14,559,624 B) but open() ENOENT across all lane copies
   tried (185th/143rd/160th/230th) — mount-sync limitation this turn,
   not a lane defect. k18cal functional pin match stands as evidence.
   Disclosed.
9. ETA correction: third-launch pace ~181 s/row over 14 rows; r3338
   ETA ~07:30Z, r3339 ETA ~07:35Z — inside the 08:20:05Z deadline with
   ~45 min margin (earlier 6-min/row estimate was pessimistic). A 4th
   resume is not yet indicated; re-check deadline arithmetic at the
   next observation.

## Epistemic state

Standard 11x11 empty board UNKNOWN (unchanged). All rows
adoption-pending scratch; verdicts NOT consumed; WIN/LOSS adjudication
is chain-owner only; result=1/2 are per-row df-pn gate results, NOT
board verdicts. check.py/build.py not run (no repo checkout; n11-lane
convention). PC unreachable (scheduled task run); knowledge mount
reachable this turn (read-only use). Lane left untouched (owned by the
0521z resume claim; harvest belongs to that session or its successor).
