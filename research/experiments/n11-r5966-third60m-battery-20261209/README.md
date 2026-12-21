# n11 r5966 third-60M battery prereg (published BEFORE this session's relaunch)

- Row: r5966 (class 14170, 178th lane, probe worklist row 5966), key
  1152921504606847008:68753031170, legal 97, stones 5.
- Battery: pinned third_impl.js pair (A/B independent fresh runs) at
  the 60M cap, node-identical required on fields 1-8,10- (wall
  excluded). Engine sha256 prefix 08ea958ff59c3234 (fleet pin).
- Measured gate fact (primary raw, 2026-12-09 12:04:41Z): LOSS(2)
  @27,783,895 @30M, 4/4 passes node-exact (r5966.done
  "2 27783895 30000000"). Third A exhausted both the 15M and 30M caps
  (runlimit:cap; A @30M field8=15,147,662, wall 192.70s), recorded
  "0 30000001 30000000 indef"; no B runs, A never decisive.
- PREDICTION (pinned here before relaunch): decisive at 60M with
  LOSS(2), A/B node-identical, matching the gate per the two-impl
  rule. Family precedent (r1016/r5919/r5931/r5952/r5796/r1399/
  r1449/r5964): every 30M-signature row resolved at 60M; third/gate
  node ratio ~1.18-1.21 -> expected decisive point ~32-33M nodes.
  WIN(1), A/B mismatch, or runlimit at 60M = two-impl conflict /
  anomaly: report immediately, do not consume.
- Provenance disclosure: the staging session created the battery dir
  and launched it at 12:22:41Z (START line in the on-disk
  output/third60m.log, pid 3428) but died in the ~12:22-12:24Z env
  teardown before publishing any prereg; zero raws were produced.
  This kit (README + scripts/third60m_r5966.sh + input/
  r5966.input.csv) is the FIRST publication; the script and input are
  byte-identical to the on-disk mount copies (script sha256
  c6d268a762d2fc7bd2d2c7f3735cd41d48280e2ab2e3648e978a92fab43c8c17).
  The relaunch by the ~12:45Z reclaim session happens strictly after
  this publication (reclaim log:
  research/log/2026-12-09-n11-lane-reclaim-14165-14170-r5966battery-1245z.md).
- Verdicts are NOT consumed; the row remains adoption-pending
  scratch. 11x11 empty board UNKNOWN.
