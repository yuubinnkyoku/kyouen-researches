# 2027-01-02 0856z: n11-12166 battery env-death recovery (0800z long-term lane, takeover9): r19 killed mid-flight, r20 relaunched

The takeover9 drive's runner r19 (launched 08:20:45Z, stake
274638d6) was killed by a sandbox environment reset mid-flight,
the same failure mode as the takeover8 drive's r17 (0ed32273:
env reset kills the detached runner; files survive, processes do
not).

## Observed facts

- r19 processed and published two keys before the death:
  411788 LOSS(2) KEY_DONE 08:36:01Z (ck36, 7b604fbe) and 404408
  LOSS(2) KEY_DONE 08:46:46Z (ck37, 8627894b). Fixed audit 53/53
  PASS at ck37.
- Death window: 08:49Z-08:55Z. Last confirmed-alive artifact:
  405566's legal probe (done 08:46:46Z) and its empty gate file
  created 08:49. At 08:55Z the sandbox showed loadavg 0.00 and no
  node/measure_one processes; all kit files and raws intact
  (current-chat volume survives env resets, processes do not).
- In-flight state at death: 410665 with pp1-pp4 @15M (res15=0 4/4
  INDET) + b1-b3 @30M complete (7 gate rows), b4 not started;
  405566 with legal probe only (0 gate rows).

## Recovery

- Runner r20 relaunched 08:55:07Z (parallel_slice_12166.sh,
  maxpar 2, budget 100000s, STOP_AT_WIN, done-marker skip, setsid
  detached; log output/raw/runner-r20-0855z.log). The per-key
  skip-grep resume design held: 410665's relaunched worker went
  straight to BATTERY30M (skipped pp1-pp4 and b1-b3, only b4 +
  third A/B @30M remain), 405566 resumed from its published-side
  legal probe with fresh-cold gates. No partial-line artifacts:
  gate-410665.txt has exactly 7 complete replay rows, all
  newline-terminated.
- 53/63 done, 53 LOSS(2), 0 WIN candidates, 0 stop-first-win
  markers. 10 keys remain: 410665 405566 406631 407609 408501
  403033 333061 10320 233377 125089.

## Label erratum (cosmetic)

The ck36 and ck37 log/audit filename labels drift from the actual
commit times because this session's wall-clock tracking ran fast:
ck36 log labeled 0843z, actual commit 08:37Z; ck37 log labeled
0905z, actual commit 08:49Z. The authoritative times are the
KEY_DONE markers inside the published raws (08:36:01Z, 08:46:46Z)
and the commit timestamps. No file content is affected; the
labels are kept as-is to avoid churn.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
