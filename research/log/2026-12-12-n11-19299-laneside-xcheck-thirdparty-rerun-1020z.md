# 2026-12-12 n11 19299 laneside xcheck thirdparty rerun (1020z)

Session: 2026-12-12 ~10:20Z repo-side long-term-lane session. Repo-only
session: NO lane dir, NO user-computer access (scheduled task). The
19299 lane completed 08:26:49Z (LANE19299_DONE, owner claim Addendum 2);
the 20417/20423 lanes are in flight under the owner (relaunch 3 at
10:01:45/46Z per claim Addenda 2, commits a531ce17). This session made
no lane observation and no mortality call; it re-verified published
bytes only.

## What was done

Third-party re-verification of the published 0810z kit
`n11-19299-laneside-xcheck-0810z-20261212` (commit bc091a00), which
discharged the 19299 lane's four backward dup obligations (OB1
r6791==r1973, OB2 r6793==r862, OB3 r6810==r6701, OB4 r6822==r894)
node-exactly against the pre-registered pins. The 0810z kit had not
been independently re-run by another session before this (its rows'
pin values are cross-covered by the 0545z/0630z/0730z kits, but the
kit-level byte reproduction was single-source).

Method: all 41 files re-fetched from main and re-hashed (X1: sha256 ==
the 0810z MANIFEST, 41/41; X2: git blob SHA-1 == origin pins, 41/41),
then the 0810z verifier re-run twice from the byte-copy in
self-contained mode (LANE_OUTPUT_DIR=input): run1==run2,
`FINAL19299LANESIDE_OK=12 BAD=0 PENDING=0` reproduced exactly, and both
runs byte-identical to the 0810z kit's own published transcripts
(output/run-sc1.log, run-sc2.log) modulo the path-bearing `# mode:`
line. Kit verifier `verify_xcheck_1020z.py` (embedded sha256+blob pin
tables) run twice: `XCHECK1020Z_OK=47 BAD=0`, byte-identical, exit 0.

Kit: `research/experiments/n11-19299-laneside-xcheck-thirdparty-rerun-1020z-20261212/`
(self-contained: the whole 0810z kit is carried byte-exact under
input/kit0810z/).

## Facts

- The four 19299 backward obligation discharges re-derive exactly in a
  fresh container from published bytes alone: gate done == pin, gate
  battery 4/4 node-exact + key-exact + legal-exact, third A/B
  pair-identical == third.done == pin (r6791: 2 4408264 / 5058506,
  r6793: 2 3531578 / 4022698, r6810: 2 4223674 / 4901213, r6822:
  2 3240501 / 3679363, all @15M). Zero WIN/LOSS or node conflicts.
- The 0810z kit is byte-reproducible end-to-end (transport + verifier
  determinism + transcript identity), closing its single-source status.

## Not done / left to others

- 19299 completion kit and the census edition: owner session's duty,
  not published at session start (10:03Z main 50f55227) nor at kit
  publication time; third-party verification of those remains the top
  next-step for a repo-side session when they land.
- Live-mount re-run of the 0810z verifier (mount-only facts/worklist
  checks): not possible from this session (no lane dir); covered by the
  0810z publication run.
- 20417/20423 laneside addenda for newly landed rows: the 1015z
  continuing session (lane-observing) owns that; not duplicated here.

## Epistemic status

Verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication chain-owner only; nodes are df-pn ledger counts, not
distances. 11x11 empty board UNKNOWN. check.py/build.py not run (no
repo checkout; n11-lane convention).
