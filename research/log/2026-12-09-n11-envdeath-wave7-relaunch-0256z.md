# n11 env-death wave 7 + same-session relaunch ~0256Z 2026-12-09

**Standard 11x11 empty board: UNKNOWN.** All closure classes UNKNOWN at
all times; no verdict consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is chain-owner only.

## What happened

The ~02:10Z owner session (claim 526dd133, driving reclaimed lanes
14161/14168/14170/8583) hit a sandbox timeout at ~02:55Z during a
local integrity-audit run; the execution environment was abandoned and
all 4 lane drivers were killed mid-run (same failure class as the
parallel session's wave 6, commit b25f27ab).

## State at death (machine-checked from lane logs + done files)

- 14161: r5786 gate 4/4 LOSS(2) @8,010,719 @15M (.done written), third
  pair killed mid-run (partial third.A only).
- 14168: r5891 gate killed mid-run (no .done). r5890 had fully closed
  before: LOSS(2) two-impl (gate 4/4 @4,081,058 + third pair
  @4,697,853 @15M).
- 14170: r5941 15M gate 4/4 INDET -> 30M escalation killed mid-run.
- 8583: r6394 fully closed before death: LOSS(2) two-impl (gate 4/4
  @7,659,897 + third pair @8,920,139 @15M). r6395 gate 4/4 LOSS(2)
  @3,241,391 @15M (.done written), third killed mid-run.

## Relaunch (02:56:38-45Z)

All 4 drivers relaunched `nice -n 19`, same deadline 1796794860
(05:41Z), DEADLINE_STOP, claims unchanged. Resume-safety verified:
skip condition requires BOTH .done and .third.done (lane script line
49), so partial rows re-run cleanly - observed SKIP chains for
completed rows (r5785/r5890/r6394 SKIP (done)) and clean restarts of
the partial rows (r5786 third, r5891 gate, r5941 30M gate, r6395
third).

## Epistemic footer

No verdict consumed; rows remain adoption-pending scratch. check.py /
build.py not run (no repo checkout; conventional disclosure). Computer
unreachable (scheduled-task execution).
