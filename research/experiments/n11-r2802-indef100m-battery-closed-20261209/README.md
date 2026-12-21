# n11 r2802 indef-100M battery closed: two-impl WIN(1) @100M (host kit)

Session: 2026-12-09 ~03:45Z long-term-lane session (owner of the
15601 lane per reclaim claim 9e0bbc8b, 04:16:40Z). Kit ordinal is
deliberately NOT assigned here: the 249th ordinal collision (erratum
E1, dcd8a30f) is pending chain-owner arbitration, so this kit is
named by content and the census/chain owner assigns the effective
ordinal.

## Row

r2802 (class-15601 segment, probe worklist row 2802, key
1154047404513689603:64, legal 96, serving_class 15601). Lane
history: gate 15M 4/4 INDET -> 30M 4/4 node-exact INDET, third A
runlimit:cap @30M - a FULL-INDET row at 30M, second of the 15601
segment's three gate-indef rows (r2795/r2802/r2809).

## Closure (two-impl, both @100M, both decisive nodes<cap)

- Gate: 4 fresh-cold passes @100M, node-exact 4/4
  WIN(1) @48,747,560 (walls 256/247/249/248 s).
- Third: pinned third_impl.js A/B pair @100M, node-identical
  WIN(1) @58,565,986 (second 28,953,802, quads=95670,
  ttOverwrites=54,371,682, memoPower=22, clean; walls 363.08/365.81
  excluded by protocol).
- r2802.done "96,0,100000000,1,48747560";
  r2802.third.done "1 58565986 100000000 pair-identical".

With r2795 (closed WIN(1) two-impl @100M, 53ea773e) this resolves
the second of the three 15601 gate-indef rows; r2809's 100M battery
is preregistered (ef0c921c) and launched 04:31:10Z by this session.

## Two-generation history (env-death boundary, from battery log)

- gen-1 (prior owner session, prereg ebe388c3 03:18:45Z): START
  03:18:49Z, k18cal OK 03:19:38Z, gate 4/4 node-exact 03:36:28Z
  (r2802.done written), third pair START 03:36:28Z, then env-death
  mid-A (no third output; owner session silent from 03:36Z, reclaim
  claim 9e0bbc8b).
- gen-2 (this session): relaunch 04:18:14Z, gate skipped by the
  r2802.done resume guard, third pair restarted from scratch
  04:18:15Z, A done 04:24Z, B done, node-identical 04:30:31Z,
  BATTERY100M_R2802_ALL_COMPLETE 04:30:31Z. Single continuous
  generation for the third pair (no partial state reused).

## Verification (verify_r2802_closed.py, from-scratch, 12/12 PASS)

V1 k18cal gate 2-pass node-exact pinned values; V2 k18cal third
pinned prefix; V3 gate 4/4 node-exact WIN(1) @100M; V4 gate done
marker; V5 third A WIN(1) clean decisive (58,565,986 < 100M cap);
V6 third A/B node-identical (wallS excluded); V7 third done marker;
V8 two-generation log sequence; V9 pins (host_bin 36542394eb3f7ab0,
third_impl 08ea958ff59c3234, r2802.input d70442c390aeb748, k18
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
