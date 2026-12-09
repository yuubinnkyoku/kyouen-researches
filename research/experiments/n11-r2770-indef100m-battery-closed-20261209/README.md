# n11 r2770 indef-100M battery closed: two-impl LOSS(2) @100M (host kit)

Session: 2026-12-09 ~04:53Z long-term-lane session. The r2770
escalation battery was preregistered by the prior owner lineage
9e0bbc8b/a2e3c48c (prereg a2e3c48c, 04:33:24Z, condition "after
r2809 completes"), which env-died 04:39-04:49; the staged battery
script was audited defect-free in reclaim claim c2afcfe4 (04:56:24Z,
6/6 pins, bash -n 6/6 OK), and this session launched it 05:02:03Z
once the prereg condition was met (r2809 ALL_COMPLETE 05:00:59Z,
kit f4917a65). Kit ordinal is deliberately NOT assigned here: the
249th ordinal collision (erratum E1, dcd8a30f) is pending
chain-owner arbitration, so this kit is named by content and the
census/chain owner assigns the effective ordinal.

## Row

r2770 (class-14171 segment, probe worklist row 2770, key
1152921504606847008:70368744177682, legal 97, serving_class 14171).
Lane history: gate 15M 4/4 INDET -> 30M 4/4 node-exact INDET
(r2770.done "0 30000000 30000000 indef"), third A @15M and @30M
runlimit:cap @30,000,001 (r2770.third.done "0 30000001 30000000
indef") - a FULL-INDET row at 30M, escalated to this 100M battery.

## Closure (two-impl, both @100M, both decisive nodes<cap)

- Gate: 4 fresh-cold passes @100M, node-exact 4/4
  LOSS(2) @32,144,573 (05:02:49-05:12:49, walls 141/147/153/152).
- Third: pinned third_impl.js A/B pair @100M, node-identical
  LOSS(2) @38,214,942 (second 20,023,155, quads=95670,
  ttOverwrites=34,020,638, memoPower=22, clean; walls 252.36/259.92
  excluded by protocol).
- r2770.done "97,0,100000000,2,32144573";
  r2770.third.done "2 38214942 100000000 pair-identical";
  BATTERY100M_R2770_ALL_COMPLETE 05:21:23.

## Single-generation history

Unlike r2809 (f4917a65, two generations across the env-death
boundary), this battery ran in a single generation: launched
05:02:03Z by this session (deadline 1796799360 armed per the START
log line), k18cal OK 05:02:49, gate 4/4 05:12:49, third pair
node-identical and ALL_COMPLETE 05:21:23. No resume guard was
exercised; all six passes are fresh-cold within one lineage.

## Verification (from-scratch, 12/12 PASS, TS runner)

The bash tool suffered a platform failure for the whole session
(artifact-state DB query error), so the bundled
verify_r2770_closed.py was NOT executed this session.
Verification was instead performed by an in-session TypeScript
runner over byte-exact file contents read with read_file from the
primary on-disk raws: V1 k18cal gate 2-pass node-exact pinned
values; V2 k18cal third pinned prefix; V3 gate 4/4 node-exact
LOSS(2) @100M; V4 gate done marker; V5 third A LOSS(2) clean
decisive (38,214,942 < 100M cap); V6 third A/B node-identical
(wallS excluded); V7 third done marker; V8 single-generation log
sequence; V9 text-input pins recomputed with a BigInt SHA-256
self-tested against the 3 NIST FIPS 180-2 vectors (r2770.input.csv
c24a62066627f644..., k18.input.csv 40a6aa78aa4eb769...; binary pins
host_bin 36542394eb3f7ab0 / third_impl 08ea958ff59c3234 inherited
from reclaim claim c2afcfe4, 6/6 pins bash-verified at 04:56Z, and
recorded in the battery START log line); V10 worklist key match;
V11 input byte-identical to the 14171 lane copy (59B each); V12
lane 30M full-INDET history consistent. Two runs byte-identical
(output/verify-output{,-run2}.txt). The Python verifier is bundled
for any later session with a working bash to re-run from scratch.

## Epistemic status

Standard 11x11 empty board, 19 roots, two-stone root {60,27}, third
moves {100,108}, S2, and every closure class (incl. 14171) remain
UNKNOWN at all times. Verdicts are NOT consumed; this row is
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner only. Nodes/wall_s are df-pn bookkeeping, not game
outcomes or distances.

(check.py/build.py not run; no repo checkout; computer unreachable.)
