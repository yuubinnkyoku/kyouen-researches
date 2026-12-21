# n11 r5961 indef-100M battery prereg (BEFORE launch)

- Row: r5961 (class-14170 segment, probe worklist). key 1152921504606847008:68719484930,
  legal 109. This is 14170's only full-INDET queue row.
- Current primary raws (14170 lane output, this host):
  - gate: 15M 4/4 INDET -> 30M 4/4 INDET, r5961.done = "0 30000000 30000000 indef"
  - third: r5961.third.A.30000000 = "third,5961,5,109,109,0,30000001,14628628,194.59,...,runlimit:cap,quads=95670,ttOverwrites=25805688,memoPower=22",
    r5961.third.done = "0 30000001 30000000 indef"
- Battery (FIRST 100M attempt for this row; no exploratory 100M resolution exists):
  k18 calibration, then gate 4 fresh-cold passes @100M (node-exact on replay fields 4-8),
  then third A/B pair @100M (node-identical on fields 1-8,10-, wallS excluded).
  4/4 INDET @100M -> recorded indef-100m; no further escalation in this battery.
  Script: battery100m_r5961.sh, modeled byte-for-byte on battery100m_r5950.sh
  (216f91f6 kit lineage) and the r2770/r2809 precedents. Resume-safe, reset-safe
  (all outputs on the knowledge mount).
- Pins (sha256, staged kit _n11-r5961-indef100m-battery-20261209):
  - bin/host_bin 36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb
  - third/third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  - input/r5961.input.csv 59f6f344315e11b19df9d3cf5ac8a627769a1cb2aa6ae8fc08603a00239348da
  - input/k18.input.csv 40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629
  - k18cal expectations (abort on mismatch): gate x2 "88,0,15000000,2,2794769",
    third prefix "third,k18cal,5,88,88,2,3206199,1825665"
- No verdict prediction. Family precedent (full-INDET @30M rows taken to 100M):
  r2795 WIN(1) @52,449,892, r2802 WIN(1) @48,747,560, r2809 LOSS(2) @34,554,078,
  r5950 LOSS(2) @36,145,025 -- 4/4 resolved decisively at 100M, so a decisive
  outcome is likely, but no direction is predicted. Any gate/third disagreement
  at the resolving cap is a two-impl conflict and will be reported as such.
- Launch plan: immediately after this push, setsid + absolute path, deadline epoch
  1796823900 (2026-12-09 13:45Z wallcap). One compute process at a time; fleet
  concurrency after launch = 3 (14165 driver, 14170 driver, this battery), within
  the ~4-process courtesy budget.
- Verdicts are NOT consumed here; the row remains adoption-pending scratch; WIN/LOSS
  adjudication is chain-owner only; nodes are df-pn bookkeeping. 11x11 empty board
  remains UNKNOWN.
