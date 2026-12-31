# 2026-12-31 1856z n11-14711 battery r11 recovery (1750z long-term lane, TAKEOVER7)

Env reset recovery for the n11-14711 battery. At ~18:40Z this
session's container was reset (work dirs wiped, runner processes
killed). Experimental facts:

- Runner r10 (pid 15516, launched 18:00:02Z) died with 492464 +
  492702 in flight (gate phase, no done markers). No evidence was
  lost: all 20 done keys at reset time were already published
  (ck14 58ac54f5: 491474 + 491850; ck15 af6548f8: 492187; earlier
  keys via ck1-ck13), fetch-back verified at each ck.
- Kit restored from main (scripts byte-identical lineage, engine
  pins unchanged: jsreplay 845856175d / third_impl 08ea958ff5):
  done/gate/third raws for all 20 published keys re-fetched from
  main (60 files) and the audit re-run on the restored state:
  AUDIT done-keys=20 PASS=19 FAIL=1 (the single FAIL is the
  144692 WIN(1)-candidate tripwire, expected per the
  STOP_AT_WIN protocol; xcheck 09a0d2a8) - byte-identical to
  the pre-reset audit state. REMAINING 43.
- Runner r11 relaunched 18:58:33Z (pid 7772, maxpar 2, budget
  100000s, STOP_AT_WIN, done-marker skip, setsid detached),
  first wave 492464 + 492702 cold (the reset-lost in-flight
  keys re-measure from scratch).
- The 30635 stake (03ea67bd, this session, 1846z) was fully
  re-verified post-reset before its push; its runner r1
  (18:47:00Z, 556400 + 901467 first wave) was launched after
  the reset and is unaffected.

This lane's footprint: 14711 r11 (maxpar 2) + 30635 r1
(maxpar 2) = 4 node processes, within the ~4-parallel per-lane
guideline.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
