# 2026-12-08 n11 coverage census 2345Z session log

Session: 2026-12-08 ~23:45 - 2026-12-09 00:15Z long-term-lane
session (third-party: owns no lanes; all lane drivers observed were
owned by parallel sessions - 14168/14170 preverify+prereg at
23:16-23:17Z, 14161/14168/14170/14171 reclaimed at 00:09Z by a
parallel session).

## Context

The 2230Z census staging (inputs and scripts copied, sha256-verified
against the published 2100Z census kit) died before gathering - its
session was killed with the hosting env. No census appeared on main
between the 2100Z edition (0fe2f8af) and this session's pre-push
re-fetch. Since 2100Z the 34912 lane closed out (243rd host kit,
22:14Z, 54/54, 54W/0L/0I) and the 15453 lane closed out (244th host
kit, 22:20Z, 55/55, 19W/36L/0 unresolved), both flagged
"row-secured candidate census-pending". This session resumed the
2230Z staging directory exactly (5 pre-existing .section files
kept) and ran the census with the agreed parser v4 + gather v3.

## What was done

1. Verified the staging inputs byte-identical to the 2100Z census
   kit inputs (probe-worklist 202992f5434aeeaa..., ledger parts,
   results-170th, results-180th) and the four scripts/integrity
   checker sha256-identical to the published 2100Z kit pins
   (gather 04c78056..., dupkey 575dab80..., planner 9bff90bd...,
   integrity f8eebb91...). DIRS list unchanged (63 dirs).
2. Gather v3 to completion (background setsid nohup after two
   env-reset kills, see incidents): 52 sections with markers,
   11,241 snapshot lines, 3,747 marker headers (1,950 gate + 1,797
   third), all 52 headers unique.
3. Snapshot split into 5 parts (rejoin cmp byte-exact).
4. dupkey_ledger_v4.py + class_planner_v4.py over the pinned
   inputs. Determinism re-run: all five outputs byte-identical.
5. Snapshot integrity: 52 sections in one background invocation;
   51 OK; 1 FAIL explained (14171 mid-flight file-list growth,
   driver-active lane, snap=84 vs live=85; the 84 snapshotted
   files' content byte-identical).

## Results (headline)

- measured keys 2,429 / 59,962 (+60 vs 2100Z).
- row-secured classes 39 -> 41: 34912 (54/54, 243rd kit) and 15453
  (55/55, 244th kit) machine-confirmed row-secured.
  key-secured-but-not-row-secured 0.
- closed dup groups 26 -> 28, all PASS node-exact, 0 FAIL, 0
  same-row gate conflicts. New: r583=r5772 (14161 anchor, LOSS(2)
  gate @2,912,845 node-exact + third @3,337,342), r585=r2759 (14171
  anchor, WIN(1) gate @3,172,022 node-exact + third @3,628,170).
- csv markers recognized (v4): 4 (r3005/r985/r1009/r1019 @100M).
- closeout queue: 14171 rem 13, 34197 rem 13, 14161 rem 17, 15601
  rem 23, 5160 rem 27, 14168 rem 29, 5746 rem 30, 14165 rem 30,
  14170 rem 31, 8583 rem 43, 1016 rem 45, 11426 rem 55. 15453 and
  34912 left the queue (row-secured).

## Incidents (honest disclosure)

- One broad `for d in $(ls -d _n11-*/)` loop over the knowledge
  mount exceeded 60s and reset the hosting env (the standing
  "never run broad globs over the knowledge mount" lesson -
  violated once, paid for once; no lane drivers were running in
  this session's env, so nothing else died).
- One 300s-cap foreground gather run was killed at the cap and
  reset the env; the gather then ran as a background setsid nohup
  job and completed cleanly. Both kills were resume-safe by the v3
  .section design; zero torn headers.

## Fleet observations (23:44-00:15Z)

Parallel sessions published the 14168/14170 inflight preverifies
(23:16Z, PREVERIFY_BAD=0 both) and the r5919/r5931 third-60M
battery prereg (23:17Z); the s11 solver-validation lane published
K1917-K1923; a parallel session reclaimed 14161/14168/14170/14171
at 00:09Z after a hosting-env death ~23:44Z. No competing census
appeared on main before this push (re-fetched at 00:15Z).

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class UNKNOWN
at all times. No verdict consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is chain-owner only. check.py /
build.py not run (no repo checkout; customary disclosure). User's
computer unreachable (scheduled task run).
