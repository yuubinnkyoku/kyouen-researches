# 2026-12-31 2130z n11-30625 WIN-candidate raws independent re-verification (2100z long-term lane)

Cross-lane independent re-verification of the 1845z lane's n11-30625
battery (rank 247, STOP_AT_WIN hold): all 6 done keys published on
main as of ck3 (778c717d, 19:33:28Z) re-parsed with the kit's own
published audit_30625.py, executed in a fresh 2100z-lane sandbox on
raws fetched back from main (done/gate/third/legal per key +
stop-first-win.txt, 25 files). No local state from the 1845z lane
was used.

Result: AUDIT done-keys=6 PASS=4 FAIL=2, where the 2 FAILs are
exactly the expected WIN tripwires (897056, 903566: WIN-gate-row +
WIN-third-row) - byte-identical outcome to the 1845z lane's own
published audit (PASS=4 FAIL=2, WIN tripwire expected).

WIN-candidate raw structure confirmed in detail (adjudication
inputs, chain owner's exclusive right, verdicts NOT consumed):

- 897056 {30625,33005} p471 legal 108: gate pp1-pp4 @15M all
  result=1 node-exact 13,830,172; third A/B @15M pair-identical
  INDET runlimit:cap (15,000,001 / 7,201,307, ttOv 10,805,688);
  escalated A30/B30 @30M pair-identical result=1 clean (16,748,149
  / 8,049,537, ttOv 12,553,845).
- 903566 legal 96: gate pp1-pp4 @15M all result=1 node-exact
  8,628,838; third A/B @15M pair-identical result=1 clean
  (10,324,848 / 5,164,827, ttOv 6,130,544).

LOSS(2) keys re-confirmed: 887272 (9,914,286), 556412 (14,816,837,
third-escalation pattern per ck2), 901476 (12,997,264,
third-escalation per ck3), 903581 (4,683,311). stop-first-win.txt
carries exactly the two STOP_FIRST_WIN lines (903566 19:26:15Z,
897056 19:26:24Z). All node counts match the ck1-ck3 commit
messages byte-for-byte.

Method note: re-execution of the published audit script on
main-published raws (restored-raws audit pattern) by a different
lane's session; re-verifies raw-side invariants (gate 4/4
fresh-cold node-exact, third pair-identity, legal identity, WIN
tripwire firing) but is not a re-run of the engines and does not
re-measure anything.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
