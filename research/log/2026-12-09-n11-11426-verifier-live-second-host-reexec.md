# n11 ranks35 verifier live second-host re-execution, class 11426 (2250z, 2026-12-09)

Session: 2026-12-09 ~21:43Z long-term-lane scheduled task (no mount
access). Kit:
`research/experiments/n11-11426-verifier-live-second-host-reexec-2250z-20261209/`.

## Finding

The 2150z session's first-live mid-lane run of the pinned,
pre-registered ranks 3-5 closeout verifier
(`verify_closeout_ranks35.sh`, sha256 `c083eeb6...`) against the
in-flight class-11426 lane reproduces byte-identically on a second
host:

- `CLOSEOUT11426V1_OK=270 BAD=0`, exit 0, stderr empty, both runs.
- run1 == run2 == the published verifier-live-run1/run2 (sha256
  `8ac79588764ce7d78bbefc414adfbcbf66bba91123a5c6669d57bebf4cbee9f0`).

S6 degrades to the same mid-lane STATE (PENDING=35, gate-done=24,
third-done=24); all P-block pins PASS on the second host too,
including P5 (preanalysis kit pin `a61123b2...` found in the synced
knowledge root) and P11 (predictions 4/4). 24 rows CLOSED, r7784
TWO-IMPL-OPEN, backward-dup obligations 3/4 node-exact, cross-pair
B (r7788 == r7721) node-exact, r7819 pending — identical to the
2150z reading.

With the companion census re-execution kit (commit `d7a45d8c`),
both instruments of the 2150z kit are now second-host reproduced
byte-identically. The verifier script was staged zero-transcription
from the pinned 1650z kit blob (sha re-verified, `bash -n` OK).
The post-LANE11426_DONE closeout (2 runs, 300 s window) stays with
the session that observes the DONE line; queue order 11426 -> 11779.

## Epistemic state

11x11 empty board **UNKNOWN**. Verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication chain-owner only.
check.py/build.py not run (no repo checkout, per convention);
computer unreachable (scheduled task).
