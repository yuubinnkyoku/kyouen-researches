# 2026-12-12 n11 noderatio gate operationalization (1245z long-lane session)

Kit: `research/experiments/n11-noderatio-gate-operational-1245z-20261212/`

1155z session (5th publication of the session, after 2c053d1f / a2994df4 /
b287816e / 96065009). The all-lanes census law (b287816e) existed as
analysis output; this kit turns it into an operational one-command
screening gate (`noderatio_gate.py`) for future lane rows (20417
r6891+, 20423 r6921 completion, r6927/r6936/r6942, MUTUAL
r6896==r6951).

Results:

- **S1 law reproduction**: the gate classifies all 2474 census rows
  against the full-census calibration and reproduces the census law
  exactly: PASS=2297 NEARCAP-EXCL=152 INDET-EXCL=25 FLAG=0.
- **S2 leave-one-out boundary (new finding)**: screening in the honest
  form (each row's z against its lane calibration excluding the row)
  exposes a 3-row boundary set the census form hides, because each
  lane-max row inflates its own lane sd:
  181st-class19299 r6796 (ratio 1.2060, LOO z=4.02),
  212th-class23960 r2086 (1.1815, z=4.14),
  216th-class5746 r5426 (1.2427, z=4.56; census-form z=3.87).
  The boundary is pinned in the script; FLAG-Z means "needs scrutiny"
  (expected rate 3/2297 = 0.13%), not "defect".
- **screen mode**: arbitrary rows CSV against the census calibration
  (no circularity); unknown lanes fall back to the pooled [1.09, 1.25]
  guard; exit 1 on FLAG. 4-row demo: PASS/PASS/FLAG-POOLED/FLAG-POOLED.
- selftest and demo each run twice, byte-identical pairs.
- Input CSV transported from main byte-exact (sha256 matches the
  census kit MANIFEST pin 613f27a9...).

Epistemic state: 11x11 empty board UNKNOWN; no verdict consumed;
r6921 30M second pair still in flight. Owner's pending publications
(20417 completion kit, 19299 completion kit, 11th census edition,
20423 completion) not on main as of 12:40Z; third-party verification
of those remains the top priority when they appear.
