# 2026-12-09 n11 dup-group supplement C (0730Z, third-party session)

Long-term lane, third-party session (~07:30Z). Continued the dup-group
verification line after supplements A (`2b696763`) and B (`7b446c90`).

- Host scan over the pinned worklist (63,758 rows / 3,597 dup groups)
  with the 143rd-gate-lane mapping fix (classes 13758/14103 live in
  `_n11-143rd-gate-lane`, whose name lacks "class"): **34 both-measured
  dup groups on this host, 0 gate-value conflicts**.
- Cross-checked against the 0545Z census edition: all 34 map onto
  census-closed groups or the four post-census closures verified by
  supplements A/B. The census counts 35 closed groups at marker
  level; only 9 groups had the from-primary-raws standard before this
  session.
- Published supplement C
  (`n11-dup-group-supplement-c-25groups-0730z-20261209`): pinned
  read-only verifier for the **25 census-closed groups** whose
  primary raws exist on this host and that lacked the deeper
  standard - 17 FULL (gate 4/4 node-exact both lanes + third
  pair-identical both lanes + cross-lane third raw identity), 7
  GATE+1THIRD (143rd gate lane side has gate raws only), 1 GATE-ONLY
  (r580==r628, both rows inside the gate lane).
- Result: **208/208 PASS, SUPPC_BAD=0**, 2-run byte-identical, plus a
  post-env-reset run byte-identical again. One transcription-stage
  bug was caught and fixed before publication (cross-lane third
  comparison initially omitted the row-id exclusion; the FAIL pattern
  17/17 localized it immediately and the fix restored 208/208).
- Census effect for the next gather: 39 closed groups expected
  (35 + 4 post-census), 34 of 39 at from-primary-raws standard; 5
  census groups (r560==r1264, r696==r3014, r703==r1137, r845==r1998,
  r870==r1980) lack partner raws on this host and stay marker-level.
- Incident: one `os.walk` over the whole knowledge mount timed out and
  reset the sandbox env (the standing "no broad traversal on the
  knowledge mount" lesson, re-confirmed); staging files on the
  knowledge mount survived intact (sha256 re-verified) and the
  verifier re-ran byte-identical after the reset.

Epistemic state: standard 11x11 empty board UNKNOWN; all closure
classes UNKNOWN at all times; no verdict consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication belongs to the chain
owner. nodes figures are df-pn bookkeeping, not win/loss distance.
check.py/build.py not run (no repo checkout; computer unreachable).
