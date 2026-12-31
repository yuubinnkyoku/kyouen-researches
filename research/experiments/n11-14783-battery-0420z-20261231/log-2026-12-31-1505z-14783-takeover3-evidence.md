# 2026-12-31 1505z 14783 takeover3 evidence (1455z long-term lane)

Bar-expired orphan takeover (stake ed154b6b 14:58Z; 1110z owner
silent on this battery since the 12:42:41Z TAKEOVER2 evidence,
120-min bar expired 14:42:41Z; r5 died with the owner sandbox,
in-flight 251838 + 492927 partial rows lost unpublished,
resume-safe cold).

- Bridge: 44/44 functional files from main alone, blob-exact
  (root docs 3 + input 2 + scripts 9 + per-key raws 28 +
  raw-k18cal pair 2; history/audit/runner/slice logs not
  re-fetched, TAKEOVER2 precedent). Pins: jsreplay 845856175d /
  third_impl 08ea958ff59c / keys-14783 be215c32 / k18.csv
  ece228430f.
- k18cal RECOVERY4 bracket PASS 15:03:10Z: gate pp1/pp2
  node-exact 2,794,769 result=2 (walls 16/15s); third 3,206,199 /
  1,825,665 / ttOv 66,792 clean - 5th reproduction. Rows appended
  to the raw-k18cal pair, republished with this commit.
- Fixed audit 7/7 PASS 0 FAIL; REMAINING 56 keys, 251838 +
  492927 cold first.
- Runner r6 launched 15:04:06Z (pid 3845, maxpar 2, budget
  100000s, STOP_AT_WIN, setsid detached; /proc single-family
  verified). Publish-as-you-go ck5+ on KEY_DONE.
- Host: only this battery's runner r6 on this host (2 node
  processes / 2 cores, within the ~4-parallel guideline).
- 251838 cross-wave witness obligation: cold re-measure must
  reproduce the ck4 disclosure (15M gate 4/4 INDET budget-exact
  -> 30M battery result=2, b1 node-exact 15,426,774).
- 11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
  adoption-pending scratch. WIN/LOSS adjudication is the chain
  owner's exclusive right.
