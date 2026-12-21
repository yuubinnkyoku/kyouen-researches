# n11 r2809 indef-100M battery closed: two-impl LOSS(2) @100M (host kit)

Session: 2026-12-09 ~04:53Z long-term-lane session (owner of the
15601 lane per reclaim claim c2afcfe4, 04:56:24Z, after the prior
owner lineage 9e0bbc8b/a2e3c48c env-death). Kit ordinal is
deliberately NOT assigned here: the 249th ordinal collision (erratum
E1, dcd8a30f) is pending chain-owner arbitration, so this kit is
named by content and the census/chain owner assigns the effective
ordinal.

## Row

r2809 (class-15601 segment, probe worklist row 2809, key
1154047404513697793:64, legal 98, serving_class 15601). Lane
history: gate 15M 4/4 INDET -> 30M 4/4 node-exact INDET
(r2809.done "0 30000000 30000000 indef"), third A runlimit:cap @30M
@30,000,001 (second 14,934,956, wall 499.49) - a FULL-INDET row at
30M, third of the 15601 segment's three gate-indef rows
(r2795/r2802/r2809).

## Closure (two-impl, both @100M, both decisive nodes<cap)

- Gate: 4 fresh-cold passes @100M, node-exact 4/4
  LOSS(2) @34,554,078 (04:31:59-04:42:49).
- Third: pinned third_impl.js A/B pair @100M, node-identical
  LOSS(2) @41,673,622 (second 20,676,192, quads=95670,
  ttOverwrites=37,479,318, memoPower=22, clean; walls 263.09/268.57
  excluded by protocol).
- r2809.done "98,0,100000000,2,34554078";
  r2809.third.done "2 41673622 100000000 pair-identical".

With r2795 (closed WIN(1) two-impl @100M, 53ea773e) and r2802
(closed WIN(1) two-impl @100M, 2868abed) this resolves the third and
last of the three 15601 gate-indef rows: the 15601 segment now has
no unresolved full-INDET row from its own worklist.

## Two-generation history (env-death boundary, from battery log)

- gen-1 (prior owner session, prereg ef0c921c 04:22:16Z, launch
  04:31:10Z after 4 pre-launch script fixes disclosed in the
  prereg): k18cal OK 04:31:59, gate 4/4 node-exact 04:42:49
  (r2809.done written), third pair START 04:42:49, third A complete
  04:47 (LOSS(2) @41,673,622 clean), then env-death before third B
  started (no B file; staggered teardown wave 04:39-04:49 also hit
  the 4 lanes, reclaim claim c2afcfe4).
- gen-2 (this session): relaunch 04:56:28, gate skipped by the
  r2809.done resume guard, third A preserved by the -s guard (not
  re-run), third B fresh-cold 04:56:28-05:00:59, node-identical,
  BATTERY100M_R2809_ALL_COMPLETE 05:00:59. A is a gen-1 single
  fresh-cold run, B is a gen-2 single fresh-cold run; the pair is
  node-identical on all fields except wallS, per the documented
  resume-safety design.

## Verification (verify_r2809_closed.py, from-scratch, 12/12 PASS)

V1 k18cal gate 2-pass node-exact pinned values; V2 k18cal third
pinned prefix; V3 gate 4/4 node-exact LOSS(2) @100M; V4 gate done
marker; V5 third A LOSS(2) clean decisive (41,673,622 < 100M cap);
V6 third A/B node-identical (wallS excluded); V7 third done marker;
V8 two-generation log sequence; V9 pins (host_bin 36542394eb3f7ab0,
third_impl 08ea958ff59c3234, r2809.input d0daae7e3d24ae79, k18
40a6aa78aa4eb769); V10 worklist key match; V11 input byte-identical
to the 15601 lane copy; V12 lane 30M full-INDET history consistent.
Determinism re-run byte-identical (output/verify-output-run2.txt).

## Epistemic status

Standard 11x11 empty board, 19 roots, two-stone root {60,27}, third
moves {100,108}, S2, and every closure class (incl. 15601) remain
UNKNOWN at all times. Verdicts are NOT consumed; this row is
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner only. Nodes/wall_s are df-pn bookkeeping, not game
outcomes or distances.

(check.py/build.py not run; no repo checkout; computer unreachable.)
