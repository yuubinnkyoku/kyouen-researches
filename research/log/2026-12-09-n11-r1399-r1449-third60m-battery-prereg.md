# n11 r1399+r1449 third-60M battery prereg (BEFORE launch)

- Rows: r1399 and r1449 (class-5160 segment, 167th lane). These are the class's
  only two two-impl-open rows recorded by the 5160 closeout preverify kit
  (fb0eed93, 174 OK / 0 BAD, LANE5160_DONE 10:10:31Z): both are gate-decided
  at the 30M cap with third INDET at 30M.
  - r1399: key 1153485622791372804:0, legal 94. Gate LOSS(2) @25,884,778 @30M
    (4/4 node-exact). Third A @30M runlimit:cap, 30,000,001 marker,
    field8=15,382,505, wall 518.67s, ttOverwrites=25,805,687.
    r1399.third.done = "0 30000001 30000000 indef".
  - r1449: key 1747396724139229184:65536, legal 102. Gate WIN(1) @26,964,405
    @30M (4/4 node-exact). Third A @30M runlimit:cap, 30,000,001 marker,
    field8=15,310,523, wall 85.55s, ttOverwrites=25,805,688.
    r1449.third.done = "0 30000001 30000000 indef".
- Battery: pinned third_impl.js pair (A/B independent runs) at the 60M cap,
  following the r1016 (236th kit fa8e3e81) / r5919 (237th kit 59b7128c) /
  r5931 (89859915) / r5952 (616fb772) precedents, all of which resolved at 60M.
  Resume-safe, reset-safe (outputs on the knowledge mount). nice -n 19.
- Pins (sha256, staged kit _n11-r1399-r1449-third60m-battery-20261209):
  - third/third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  - input/r1399.input.csv 6df8b41eb2e67c517d70064d3d075e849d448a600578ae572a17bf3b34979fbd
  - input/r1449.input.csv ed7e3a83bcfb955f955dc81f5a4276e6b57b37cf246632750b467d1b68fa4dc5
- Predictions (from the pinned family precedent, all 4 prior third-60M
  batteries matched their gate verdict): r1399 third expected LOSS(2), r1449
  third expected WIN(1) at 60M. Any disagreement with the gate verdict is a
  two-impl conflict and will be reported as such (no silent merge).
- Ownership disclosure: the 5160 lane chain owner session is dead since
  ~10:20Z (env reset between hourly sessions); this ~10:50Z long-lane session
  takes the battery as the acting owner, per the same reclaim protocol used
  for the lanes (reclaim claim b9642804 covers 14165/14170; this prereg is the
  equivalent claim for the 5160 battery work).
- Launch plan: immediately after this push, setsid + absolute path, deadline
  epoch 1796823900 (2026-12-09 13:45Z wallcap). One compute process at a time;
  fleet concurrency after launch = 4 (14165 driver, 14170 driver, r5961
  indef-100M battery, this battery), at the ~4-process courtesy ceiling.
- Verdicts are NOT consumed here; both rows remain adoption-pending scratch;
  WIN/LOSS adjudication is chain-owner only; nodes are df-pn bookkeeping.
  11x11 empty board remains UNKNOWN.
