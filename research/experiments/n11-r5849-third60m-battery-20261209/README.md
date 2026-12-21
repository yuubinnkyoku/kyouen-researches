# n11 r5849 third-60M battery prereg (published BEFORE launch)

- Row: r5849 (class 14165, 176th lane, probe worklist row 5849), key
  1152921504606847008:33619970, legal 99, stones 5. Key is UNIQUE in
  the pinned worklist (sha 202992f5...): no dup partner, so no dup
  closure path exists for this row; the battery is the only route to
  two-impl closure.
- Battery: pinned third_impl.js pair (A/B independent fresh runs) at
  the 60M cap, node-identical required on fields 1-8,10- (wall
  excluded). Engine sha256 prefix 08ea958ff59c3234 (fleet pin).
- Measured gate fact (primary raw, 2026-12-09 13:15:10Z): LOSS(2)
  @24,957,756 @30M, 4/4 passes node-exact (r5849.done
  "2 24957756 30000000"). Third A exhausted both the 15M and 30M caps
  (runlimit:cap; A @15M field8=7,660,634 wall 45.71s
  ttOverwrites=10,805,688; A @30M field8=15,082,506 wall 91.91s
  ttOverwrites=25,805,687), recorded "0 30000001 30000000 indef"; no
  B runs, A never decisive.
- PREDICTION (pinned here before launch): decisive at 60M with
  LOSS(2), A/B node-identical, matching the gate per the two-impl
  rule. Family precedent (r1016/r5919/r5931/r5952/r5796/r1399/
  r1449/r5964/r5966): every 30M-signature row resolved at 60M;
  third/gate node ratio ~1.18-1.21 -> expected decisive point
  ~29.5-30.3M nodes. WIN(1), A/B mismatch, or runlimit at 60M =
  two-impl conflict / anomaly: report immediately, do not consume.
- Provenance: staged by the ~13:45Z 2026-12-09 session (the same
  session that independently confirmed the r5850/r5851/r5853 dup
  closures and the 14165 full-class closeout CLOSEOUT14165_OK=567).
  This kit (README + scripts/third60m_r5849.sh + input/
  r5849.input.csv + verify-r5849-60m.py) is the FIRST publication,
  BEFORE any launch; the battery is launched strictly after this
  publication lands on main. Script and input are byte-identical to
  the on-disk mount copies (script sha256
  369afdbe50739c5cd5d26c5432e1812c66810a7f60f9afada01fcf9cbfb6dc57,
  input sha256
  592fb16eeb842f33fe95296d39360b483a8ff6d52b6233638f88073ad46b7bb0).
  Expected history: exactly ONE START generation (clean single
  generation, r5840 precedent 4737b735/3471b4b1).
- Verify: verify-r5849-60m.py (V1-V7) published in the same commit
  (script-first, before completion). Pre-completion run must FAIL V2
  and V7 with correct not-yet signals.
- Verdicts are NOT consumed; the row remains adoption-pending
  scratch. 11x11 empty board UNKNOWN.
