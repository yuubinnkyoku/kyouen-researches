# n11 r5853 third-60M battery prereg (published BEFORE launch)

- Row: r5853 (class 14165, 176th lane, probe worklist row 5853), key
  1152921504606847008:68719542274, legal 104, stones 5. This is the
  r5964==r5853 DUP key (the key's only two worklist rows: r5853
  14165 + r5964 14170; pinned worklist sha 202992f5...); the input
  CSV is byte-identical to r5964's (sha256
  c2e9784c12b1445c76afb4d07146a5a3ce430276e529e2c2364f7d012a7f2473).
- Battery: pinned third_impl.js pair (A/B independent fresh runs) at
  the 60M cap, node-identical required on fields 1-8,10- (wall
  excluded). Engine sha256 prefix 08ea958ff59c3234 (fleet pin).
- Measured gate fact (primary raw, 2026-12-09 13:33:15Z): LOSS(2)
  @28,217,209 @30M, 4/4 passes node-exact (r5853.done
  "2 28217209 30000000"; byte-exact reproduction of r5964's gate,
  machine-confirmed this session CHECK_R5853_OK=6/BAD=0 and by the
  third-party VERIFY_DUPCLOSURE5_OK=33/BAD=0). Third A exhausted both
  the 15M and 30M caps (runlimit:cap; A @15M field8=7,536,424 wall
  45.03s ttOverwrites=10,805,688; A @30M field8=14,942,236 wall 90.01s
  ttOverwrites=25,805,688), recorded "0 30000001 30000000 indef"; no
  B runs, A never decisive. All in-lane third values byte-match the
  14170 r5964 primary (dup key).
- PREDICTION (pinned here before launch): decisive at 60M with
  LOSS(2) @33,381,208, A/B node-identical, matching BOTH the r5853
  gate per the two-impl rule AND the r5964 third-60M battery raws
  (5228ca2f: LOSS(2) @33,381,208 @60M A/B node-identical on this
  same key; fields 1,3-8,10- expected equal, row label field 2 and
  wall field 9 excluded). This gives DIRECT (non-dup-transfer)
  two-impl closure for r5853, superseding the dup-transfer argument.
  WIN(1), A/B mismatch, different node count from r5964's battery, or
  runlimit at 60M = two-impl conflict / anomaly: report immediately,
  do not consume.
- Provenance: staged by the ~13:50Z 2026-12-09 session (the same
  session that staged the r5849 battery and confirmed the
  r5850/r5851/r5853 dup closures). This kit (README +
  scripts/third60m_r5853.sh + input/r5853.input.csv) is the FIRST
  publication, BEFORE any launch; the battery is launched strictly
  after this publication lands on main. Script and input are
  byte-identical to the on-disk mount copies (script sha256 recorded
  in the kit MANIFEST at CLOSED-kit time; input sha256
  c2e9784c12b1445c76afb4d07146a5a3ce430276e529e2c2364f7d012a7f2473).
  Expected history: exactly ONE START generation (clean single
  generation, r5840 precedent 4737b735/3471b4b1). Third-party bash
  verifiers for BOTH r5849 and r5853 batteries were published at
  341c9174 (13:40:33Z), BEFORE this prereg and launch.
- Verdicts are NOT consumed; the row remains adoption-pending
  scratch. 11x11 empty board UNKNOWN.
