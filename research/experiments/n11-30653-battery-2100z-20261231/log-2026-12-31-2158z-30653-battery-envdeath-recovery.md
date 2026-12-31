# 2026-12-31 2158z n11-30653 battery env-death recovery note (2100z long-term lane)

~21:55Z execution-environment reset killed runner r1 mid-flight
(the same ~15-minute host reset cadence as the 18:41Z and 20:35Z
events on other lanes). The local kit tree and both in-flight
workers died with it.

## Published-evidence loss: ZERO

Everything completed before the reset is on main and verified:
- stake 8682d20a (kit, claim, prep_30653.py full 15-battery
  re-verification, k18cal START PASS, fetch-back 8/8 byte-exact at
  push time)
- ck1 4d4e5996 (901496 LOSS(2) 30M-battery complete raw set;
  fetch-back 8/8 present post-reset, structural invariants
  re-parsed directly from main: gate 8 rows pp1-4 INDET
  budget-exact 15,000,000 + b1-b4 node-exact 15,823,047 result=2,
  third A/B pair-identical result=2 nodes 19,012,731)
- ck2 36b47e4a (556436 WIN(1) candidate complete raw set +
  stop-first-win.txt; fetch-back 6/6 byte-exact at 21:50Z)
- session cross-lane notes 0cb369c9 (30645 re-audit), 91ce7ff5
  (30625 WIN candidates), 593e4283 (30635/28405 WIN candidates),
  8152e51b (14711/15540/16081 WIN candidates, sweep complete).

## Lost unpublished in-flight only (both discarded, no verdict rows)

- 897083 {30653,34919} p173: gate pp1-pp4 @15M completed
  fresh-cold, all result=2 node-exact 13,183,351 (observed
  in-session before the reset; transcript-record disclosure, the
  raw file is lost with the sandbox); third A was in flight with
  no output. No done marker, no verdict -> discarded per protocol;
  requeue fresh-cold.
- 887293 {30653,34942} p176: gate pp1 done 21:50:52Z only. No
  verdict -> discarded; requeue fresh-cold.

Both keys are requeued as never-measured; the next 30653-owner
session re-measures them fresh-cold (the 897083 in-session gate
observation is NOT a measurement and is not citable as one).

## Battery state after the reset

2/63 closed: 901496 LOSS(2) (ck1), 556436 WIN(1) candidate (ck2,
STOP_FIRST_WIN 21:48:00Z, adjudication-pending). 61 unmeasured
(897083 and 887293 back in the pool). stop-first-win.txt exists on
main.

## Runner restart FORBIDDEN

The battery is on STOP_AT_WIN hold: no runner restart while
adjudication is pending (28405/561681 and 30635/556400
precedents). The next 30653-owner session must first check main
for the chain owner's 556436 adjudication and follow it; only
after adjudication does measurement resume (fresh-cold for the 61
unmeasured keys, done-marker skip for the 2 closed).

Kit restoration path (if needed): scripts + input/k18.csv +
keys-30653.txt from the stake 8682d20a; done/gate/third/legal raws
for 901496 and 556436 from ck1/ck2; engines sha-verified
(jsreplay 845856175d / third_impl 08ea958ff5); k18cal REPRO
before any restart.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
