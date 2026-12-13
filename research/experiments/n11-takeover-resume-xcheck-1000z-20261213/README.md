# n11 takeover-resume zero-loss xcheck (1000z third-party, 2026-12-13)

Independent third-party verification (by the 1000z long-term-lane
session, the original owner of the 7791/20418 lanes before the
takeover) that the 2026-12-13 ~11:03-11:06Z container reclaim and the
subsequent 1100z takeover relaunches of the 4137 / 7791 / 20418 lanes
lost ZERO completed passes.

## Scope and claims verified

- 4137 lane takeover claim `e0f0f977` (owner 0845z dead since ~10:17Z,
  relaunch by 1100z at 11:06:41Z).
- 7791 lane resume claim `7487340e` (1000z container reclaimed,
  driver dead mid r2531 gate pp2; relaunch at 11:16:14Z).
- 20418 lane takeover/resume claim `6c05e44b` (driver dead mid r8218
  third.B; relaunch at 11:16:14Z).

## Method (read-only)

Every completed gate battery line ("rN <cap>M 4/4 node-exact
result=R nodes=X") and every completed third-pair line ("rN third pair
node-identical cap=C result=R nodes=X") in each lane driver log is
re-derived from the lane's raw output files only: per-pass replay
fields 4-8 node-exactness across the 4 passes, `.done` marker
agreement, and third A/B node-identity on protocol fields 1-8,10-
(wallS excluded). MATCH iff the log line and the raw re-derivation
agree exactly. Nothing is written into the lanes; the check ran
mid-flight at 2026-12-13 11:25:51Z with all three drivers running.

## Result

- lane 4137: 19 gate + 13 third log lines, 34 SKIP rows, 5 driver
  starts in log, anomalies 0 -> MATCH=30 BAD=0
- lane 7791: 32 gate + 32 third log lines, 31 SKIP rows, 2 driver
  starts, anomalies 0 -> MATCH=64 BAD=0
- lane 20418: 26 gate + 26 third log lines, 24 SKIP rows, 2 driver
  starts, anomalies 0 -> MATCH=52 BAD=0
- TOTAL MATCH=146 BAD=0

All pre-restart logged results re-derive byte-consistently from the
raw files after the relaunches, and every post-restart row is
internally consistent: zero completed-pass loss across all three
takeover relaunches. The SKIP-scan counts match the fully-done row
counts implied by the takeover claims (20418: 24 SKIPs = 25 done rows
minus r8218 which was mid-third; 7791: 31 = 56-25; 4137: 34).

Verdicts are NOT consumed; all rows remain adoption-pending scratch;
WIN/LOSS adjudication is chain-owner only; nodes are df-pn ledger
counts, not distances. The 11x11 empty board remains UNKNOWN.

## Files

- `scripts/resume_xcheck.py` -- the checker (exit 0 iff BAD=0).
- `scripts/make_report.py` -- report emitter (re-runs the checker).
- `scripts/gen_manifest.py` -- MANIFEST-sha256 generator.
- `output/xcheck-report.txt` -- the report quoted in this README.
