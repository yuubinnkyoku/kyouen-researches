# 2026-12-31 2044z n11-30645 battery env-death recovery (hourly long-term lane)

Env reset note (experimental fact): at ~20:33-20:37Z this
session's container was reset (work dirs wiped, processes
killed; the 23769/30635 env-death pattern). Runner r1 (pid 2139)
died with 903653 mid-30M-battery (gate pp1..pp4 + b1..b4 +
third A complete, third B in flight) and 529365 mid-gate.
No published evidence was lost: all 7 done keys were already
published (ck1 b750663a, ck2 7a6286d7, ck3 95e2367a, ck4
e973a694, fetch-back verified at publish time). The two
in-flight keys are discarded for fresh-cold re-measurement
(no partial raw survives a reset; nothing half-measured is
published).

Kit restored from main this session, byte-exact:
- 9 scripts + input/k18.csv + input/keys-30645.txt (keys sha256
  9af41da1 verified), engines jsreplay 845856175d / third_impl
  08ea958ff5 (sha-verified on the restored bytes).
- 7 done-key raw sets (gate/third/legal/done/slice + gate csv
  inputs) re-fetched; restored-raws audit 7/7 PASS (every
  published done key re-parses: gate 4/4 node-exact, third A/B
  pair-identical, legal match, 0 WIN rows).
- k18cal REPRO PASS 20:43:06Z on the restored kit (gate pp1/pp2
  node-exact 2,794,769 result=2, walls 14/14s; third 3,206,199 /
  1,825,665 / ttOverwrites 66,792 clean - all lane pins
  reproduced on a fresh host).

Runner r2 relaunched 20:43:10Z (pid 3872, maxpar 2, budget
100000s, STOP_AT_WIN, done-marker skip, setsid detached),
first wave 903653 + 529365 cold. Publish-as-you-go ck5+ on
KEY_DONE.

At 2044Z: 7/63 done (all LOSS(2) standard clean,
adoption-pending), REMAINING 56 unmeasured. No WIN candidate so
far (STOP_AT_WIN not tripped).

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
