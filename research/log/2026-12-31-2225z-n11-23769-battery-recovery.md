# 2026-12-31 2225z n11-23769 battery env-death recovery addendum (2115z long-term lane)

- ~22:05Z-class sandbox reset (the same ~15-min cadence class
  that hit the 2100z lane at ~21:55Z) killed runner r5
  (launched 21:23:27Z) and wiped the local kit.
- Evidence loss: ZERO published evidence. ck12-ck16
  (6f958874, 734e4263, 9e5239c4, eb88f9b9, 94bf6345) were
  all on main; done-keys=27 confirmed on main (27 done
  markers present, audit-ck16-2210z.log present).
- Lost local-only in-flight progress, none of it published:
  - 760081: gate pp1-pp4 + third A/B @15M INDET complete,
    A30/B30 @30M escalation in flight - discarded, fresh-cold
    re-measurement by r6.
  - 708637: gate partial - discarded.
- Kit re-restore from main (byte-exact): 9 scripts (engine
  pins verified: jsreplay 845856175d / third_impl
  08ea958ff5), k18.csv, keys-23769.txt, 27 done markers +
  27x (gate/third/legal) per-key raws + 2 k18cal raws.
- audit_23769.py on the re-restored raws: done-keys=27
  PASS=27 FAIL=0.
- k18cal REPRO PASS 22:11:31Z: gate pp1/pp2 node-exact
  2,794,769 result=2, third 3,206,199 / 1,825,665 ttOv
  66,792 clean - all lane pins matched.
- runner r6 launched 22:11:59Z (setsid detached, pid 9985,
  maxpar 2, budget 100000s, STOP_AT_WIN, done-marker skip):
  first wave 760081 + 708637 fresh-cold.
- recovery publish (this commit): k18cal-repro-2225z.log,
  runner-r6-2225z.log snapshot, this addendum.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
