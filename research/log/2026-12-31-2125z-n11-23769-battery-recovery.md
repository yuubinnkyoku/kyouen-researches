# 2026-12-31 2125z n11-23769 battery r5 takeover + kit restore (2115z long-term lane)

- Context: r4 (launched 18:49:37Z by the 1800z lane) died at that
  session's end (~19:40Z class); no restoration since (the 2100z
  run staked 30653 instead). This lane takes over per the 1800z
  handover ("restore from published raws, k18cal REPRO, r5").
- Kit restore from main (byte-exact): 9 scripts + k18.csv +
  keys-23769.txt + 20 done markers + 20x (gate/third/legal)
  per-key raws + 2 k18cal raws. Engine sha pins verified
  locally: jsreplay 845856175d / third_impl 08ea958ff5.
- audit_23769.py on the restored raws: done-keys=20 PASS=20
  FAIL=0 (all LOSS(2); 693727 the one 30M-battery key).
  REMAINING 43.
- k18cal REPRO PASS 21:23:20Z: gate pp1/pp2 node-exact
  2,794,769 result=2, third 3,206,199 / 1,825,665 ttOv 66,792
  clean - all lane pins matched.
- runner r5 launched 21:23:27Z (setsid detached, pid 7655,
  maxpar 2, budget 100000s, STOP_AT_WIN, done-marker skip):
  first wave 747913 + 757344 fresh-cold (the two r4 in-flight
  keys lost unpublished at session end; discarded, re-measured).
- No overlap with in-flight lanes: 30645 (1950z r2, ck7 21:23Z),
  30653 (2100z r1), 30625/28405/30635 STOP_FIRST_WIN
  adjudication-pending (runners not restarted, per protocol).

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
