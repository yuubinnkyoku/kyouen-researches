# n11 185th class-14102 lane: third mid-flight integrity audit + launch-5 resume (0855z, 2026-12-16)

Third read-only mid-flight integrity audit of the in-flight 185th
class-14102 lane, performed by the 0855z long-lane session
immediately after it resumed the lane (launch-5, claim 203dead0,
claim-before-launch). Extends the 0735z audit2 coverage (43 completed
rows) to all rows completed at audit time, and records the launch-5
resume evidence. The lane is NOT touched by the audit (read-only);
the driver was launched by this session per the lane README protocol.

## Launch-5 resume (this session)

- Stall evidence at claim time (08:55Z): last log line 08:38:48Z
  (START r3335, by the 0735z session's launch-4 driver), 16+ min
  silence, ZERO r3335 partial files (normal pp1 latency in this lane
  is ~1-2 min; longest row ~10 min but with continuous partial
  writes). Signature matches deaths #1-#4. Disclosed as probable,
  not certain, in the claim (mount sync lag cannot be fully excluded
  from a single vantage).
- Retroactive confirmation: the launch-5 driver re-ran r3335 from
  scratch (no partial files to skip) and its gate battery completed
  in ~90 s (START 08:55:39 -> 15M 4/4 node-exact 08:57:09). The
  16-minute zero-partial-file silence is therefore not explained by
  row weight; death #5 at/after 08:38:48Z is the consistent
  explanation.
- Claim: research/log/2026-12-16-n11-lane14102-resume-claim-0855z.md
  (commit 203dead0, pushed before launch).
- Driver UNMODIFIED: scripts/lane14102.sh sha256
  f7c15532cad5991e81d46f4033a71336bafd36866a5188351a46c58a2cf456d0
  (same pin as the 0735z claim). All five sha256 pins re-verified
  this session before launch (host_bin, third_impl.js, k18.input.csv,
  probe-worklist.csv, lane14102.sh; all readable this turn).
- Launch command: the lane README's own (setsid nohup nice -n 19,
  fresh 3h deadline). Launch-5 START logged 08:55:38Z
  (LANE14102_START #6 in the log; launches=6 in logvout).

## Audit results (all completed rows at audit time, dynamic detection)

- Canonical triple: audit-run4/5/6 (byte-identical, all BAD=0):
  PASS=113 BAD=0, contiguous completed prefix r3284..r3336 (53 rows),
  hi0=25, indefthird=4 (r3294, r3310, r3326, r3333), win=14, loss=37,
  inflight=1 (r3336 third in flight at capture). Gate 4-pass
  node-exactness, done/third.done consistency, third A/B pair
  node-identity, key/legal/stones==facts, cross-impl verdict
  agreement, .err emptiness, protocol shape (no unexpected 30M
  files on 15M-resolved rows, no B files on indef thirds), k18cal
  pins, queue/worklist/facts globals, boundary rows: all clean.
- Live-progression runs kept as evidence: audit-run1 captured r3335
  with gate done + third in flight (PASS=111 BAD=0, done=52);
  audit-run2==audit-run3 (byte-identical) captured r3335 fully
  complete (PASS=112 BAD=0, done=52, third=2@13,443,592 pair-identical,
  ratio 1.188). The run1->run2 diff is exactly the r3335 third
  completion (2 OBS/summary lines); no checker-side nondeterminism.
- logvout (log lines <-> done/third.done cross-check):
  LOGVOUT PASS=102 BAD=0, NO_ABNORMAL_MARKERS, launches=6, skips=133.
- r3338 pin pre-check (check_r3338_pin.sh, PENDING-safe):
  143rd-lane reference row 634 re-read exact
  [634,1190357676509364256:0,94,15000000,2,7230832,4,C]; r3338
  facts key/legal match the pin; r3338.done PENDING (lane in
  flight). PIN_CHECK PASS=2 BAD=0. The full gate+third discharge
  check MUST be re-run at harvest before any r634 group discharge
  claim (0610z kit README obligation).

## Row results (adoption-pending scratch, NOT board verdicts)

win=14 / loss=37 / gate-indef-30m=2 (r3310, r3326) over 53 completed
rows; indef-third=4 (r3294, r3310, r3326, r3333). hi0=25 of 53.
third/gate node ratios observed 1.137..1.207 (25+ resolved rows).
r3294 indef-third flag (0610z) still requires explicit handling in
the harvest/assembly report. r3293=r26286 forward dup: no r26286
measurement observed on the mount at capture time (pin obligation
not yet triggered).

## Harvest prep (assemble dry-run, mid-flight snapshot)

output/assemble-dryrun-out-0906z.txt: the 0735z kit's
assemble_dryrun.py (sha256-pinned, unmodified) run against the live
lane at ~09:06Z: rows_total=56 measured=54 pending=2 (r3338, r3339),
win=14 loss=37 indef=2, two_impl_measured=49 agree=49, dupkey
cross-check prose intact. BAD=1 is a MID-FLIGHT artifact: r3337's
gate battery was being written during the run ("15M passes
incomplete"); the script assembles mid-progress by design and
reports unmeasured rows as PENDING. The harvest-time assemble must
be re-run on the completed lane and must show BAD=0.

## Scripts

Reused UNMODIFIED from the 0735z audit2 kit (sha256 match against
its published MANIFEST verified this session):
audit_midflight_0735z.sh 6e01f09802eb8523ec697dfebc99f7f6ea980866c9c88facfc600020c46a1188,
logvout.sh e3e547c72cc84ac420361f17d724db895c9f80c55fa88d980d8893a350355ee6,
check_r3338_pin.sh a596821a7d1f21e806541e66e10f7e58814188e176530c4d156d51d81fe25341.
All scripts are read-only with respect to the lane.

## Epistemic state

Standard 11x11 empty board UNKNOWN. All rows adoption-pending
scratch; verdicts NOT consumed; WIN/LOSS adjudication is
chain-owner only; result=1/2 are per-row df-pn gate results, not
board verdicts. check.py/build.py not run (no repo checkout in
sandbox; n11-lane convention). PC unreachable (scheduled task);
mount used read-only except for the documented launch-5 driver
start, which writes only to the lane's own output/ per the staged
protocol.
