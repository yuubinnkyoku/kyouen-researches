# n11-33003 LOSS-key third-party xcheck (0600z, 2027-01-01) - cross-lane re-measurement of 944702 + 547219

Third-party (cross-lane) REMEASURE-type xcheck of two LOSS keys from
the n11-33003 battery (both published in ck1 616de34b, 0245z long-term
lane): 944702 (key 1152921505680589824:274877923328, legal 108) and
547219 (key 1152925902653620224:67108928, legal 106). Companion to
this session's 943172 WIN-candidate xcheck
(n11-33003-943172-xcheck-0545z-20270101): the 33003 battery - the
youngest battery, halted 9/63 pending the 943172 adjudication - now
has 3/9 published keys cross-lane verified (the WIN candidate + the
two ck1 LOSS keys), following the 12016 xcheck pattern (0430z lane,
2 closure keys + the 408915 deep-trap extension).

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), byte-copied from this session's 943172 xcheck kit,
  sha_pin-gated inside scripts/xcheck_one_33003b.sh (generalized
  multi-key version) before every stage.
- k18cal START bracket (05:53:13Z) and END bracket (06:03:14Z): all
  pins reproduced (gate 2,794,769 result=2; third 3,206,199/1,825,665
  ttOv=66,792 clean). Engine calibration PASS.
- Per key: legal probe (cap=1); gate x1-x4 @15M fresh-cold (4
  independent node processes); third X/Y @15M (2 independent node
  processes). Both keys resolve at the 15M tier (res15=2, no battery
  stage), as published.
- Comparison: node-exact vs the published canonical rows fetched
  from main this session.

## Result - ALL GATES PASS (scripts/xcheck_verify_33003loss.py, exit 0, deterministic byte-identical rerun)

- 944702: legal 108; gate 4/4 node-exact 6,344,178 result=2 ==
  published pp1-pp4; third X/Y pair-identical LOSS(2) 7,487,443/
  3,860,117 clean ttOv=3,293,798 == published A/B. 6/6 node-exact
  IDENTICAL.
- 547219: legal 106; gate 4/4 node-exact 10,210,603 result=2 ==
  published pp1-pp4; third X/Y pair-identical LOSS(2) 12,077,409/
  6,205,825 clean ttOv=7,883,105 == published A/B. 6/6 node-exact
  IDENTICAL.
- 14 fresh-cold independent node processes (7 per key) reproduce the
  published 33003 ck1 LOSS rows node-for-node, in a third lane, on a
  third sandbox instance, k18cal-bracketed.
- N1-N6 negative self-tests: tamper-detection evidence (fail-closed).

## Epistemic state

- 11x11 empty board: UNKNOWN. Nothing here changes that.
- Verdicts NOT consumed. This xcheck strengthens the battery's
  LOSS-row evidential standing but does NOT adjudicate anything:
  WIN/LOSS adjudication remains the chain owner's exclusive right.
- The 33003 battery remains halted (STOP_FIRST_WIN, 943172
  adjudication pending); no runner restart while stop-first-win.txt
  stands. 54 keys remain unmeasured.
- All rows are adoption-pending scratch.
