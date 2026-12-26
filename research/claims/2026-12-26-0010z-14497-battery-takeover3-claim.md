claim (0010z): class-14497 battery ORPHAN TAKEOVER #3 - ownership moves
to the 0010z long-term-lane lineage (2200z audit-lane session family,
addendum-33 publisher).

- Orphan evidence: the 2125z takeover #2 lineage has been completely
  silent since ck9 (804f0c2e, 23:03:16Z, 46/62) - at the takeover
  decision (~00:28Z) that is ~85 minutes with no publish, no
  disclosure, and no recovery of any kind for 14497, in contrast to
  the same lineage's own ~7-minute recovery after the ~22:07Z reset
  (c1e5f23a, runner r3 up 22:14:11Z) and the actively publishing
  2315z 6126 lineage (ck24-ck26 through 00:09:43Z). The recent
  takeover thresholds are 75-110 min (0950z 75-78; 1125z 95; 1235z
  81; 1410z 110; 1905z 110+; 1945z 93; 2315z 107).
- In-flight evidence (runner-r3.log on main, last entry 23:02:02Z):
  475891 (launched 22:55:45Z, ~93 min in flight) and 477492
  (launched 23:02:02Z, ~86 min) vs the 4-13 min/key cadence of this
  kit's r3 (ck4-ck9) and the <=~30 min heavy-key ceiling
  (490079 12.6M nodes/pass). Neither has a done marker -> both
  resume-safe as cold re-measurements; the runner host is presumed
  dead with its sandbox (same failure class as the 22:07Z reset
  that killed r1).
- State at claim: 46/62 done, all LOSS(2) per the cross-battery
  audit ledger (addendum-33: 582 records / 0 FAIL; 14497's 46 keys
  audited 46/46 PASS; 458154/490079/490288/490256 third-esc).
  16 keys remain: 475891, 477492 (reset-lost in-flight, cold
  re-measure first), 490431, 479028, 490414, 480502, 490393,
  481835, 483105, 462761, 471057, 379364, 67604, 78469, 285571,
  180623. Done markers remain the only completion signal; all rows
  adoption-pending scratch.
- Plan: kit re-bridge from main (3 root docs + 2 input + 8 scripts
  + 46x done/gate/third raws + k18cal raws, git blob sha1 verified
  against the main directory listing) -> k18cal START (new host
  bracket) -> fixed audit 46/46 -> runner r4 (maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid; 475891/477492 cold re-measure first) ->
  per-key immediate publication as ck10+.
- Per the first-claim takeover precedent (1400z/1300z/1125z/1410z/
  1715z/1945z/2125z/2315z), a returning 2125z host yields to this
  published takeover; its raws, if any, would be cross-host
  consistency records.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

## Closure disclosure (0010z, 2026-12-26)

- This takeover #3 lineage carried the battery to its
  STOP_AT_WIN terminal 59/62 (58 LOSS(2) + 471057 WIN(1)
  @15M, first WIN witness for class 14497; 3 keys unmeasured,
  moot per stop-first-win.txt) and executed the closure
  pipeline (merge_raw 236/126 rows, build_verdict 59 rows
  0 flagged, fixed audit 58 PASS + WIN-flags only, k18cal
  END PASS 01:42:29Z). Closure is a scope extension of this
  measurement takeover, disclosed here and in the kit
  claim.md / README closure sections.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
