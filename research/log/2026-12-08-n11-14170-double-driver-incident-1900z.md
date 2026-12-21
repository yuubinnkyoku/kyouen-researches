# 2026-12-08 n11 14170 double-driver incident (P stream) + shared-log incoherence

Session: 2026-12-08 ~18:35Z long-term-lane session (owner of the
14170 lane, claim 22706145; gen-4 relaunch record b63f9856).
Read-only diagnosis; no lane files were modified by this record.

## Discovery (machine-checked)

Gen-4 (this session, pid 408, banner 18:37:03Z, log line 44) is
verified alive and working. From 18:39:18Z a second writer stream
("P") appears in the lane log with a pattern the standard
lane14170.sh cannot produce:

- P's first lines (log lines 56-60, 18:39:18-18:40:28Z): r5920
  third pair node-identical (result=2 nodes=18,350,368), START
  r5921, r5921 15M 4/4 (result=2 nodes=4,455,478), r5921 third pair
  (result=2 nodes=5,197,633), START r5922.
- No banner, no SKIP block, no START r5920 from P. The standard
  script logs a banner at start, SKIPs every done row, and logs
  START before any stage line of a row. A writer that begins at
  r5920's third stage without those lines is not a standard fresh
  start, and P's entry lines are absent from the log entirely
  (lines 1-75 checked; the only banners are gen-1 17:56:03,
  gen-2 18:09:45, gen-3 18:23:08, gen-4 18:37:03).
- P is invisible to this environment's /proc (checked at diagnosis
  time): P runs in another session's execution environment on the
  same host, sharing the knowledge mount (virtiofs). The hourly
  parallel-session structure makes such a co-tenant possible; its
  exact identity and launch command are undetermined from here.

## P's work independently verified (all legitimate)

Every P measurement that overlaps this session's gen-4 stream is
node-exact identical:

- r5920 third pair: two independent completions (P 18:39:18, gen-4
  18:41:13), both result=2 nodes=18,350,368 pair-identical.
- r5921: P's gate LOSS(2) @4,455,478 + third pair LOSS(2)
  @5,197,633; gen-4 SKIP-corroborated (line 62).
- r5922: gate 30M LOSS(2) @19,812,874; a second identical
  derivation line (18:47:33Z) was observed in a transient read
  (see below); third pair LOSS(2) @23,806,516.
- r5923: gate LOSS(2) @10,845,146 logged twice (18:50:08,
  18:52:10), identical; third pair LOSS(2) @12,831,060.
- r5924/r5925: completed with full gate+third agreement (raw-level
  preverify BAD=0, this session, 18:56Z snapshot, published
  alongside this record).

No WIN/LOSS conflict anywhere; no NOT_NODE_EXACT anywhere.

## Shared-log incoherence (new observation)

At ~18:48:3xZ a tail read of lane14170.log showed as its last line
"18:47:33 r5922 30M 4/4 node-exact result=2 nodes=19812874" (a
duplicate of the 18:45:29 line, i.e. the second stream's own
derivation). At 18:55Z the same file (75 lines) does NOT contain
that line (grep for the timestamp empty, grep for "r5922 30M"
returns only 18:45:29). An append-only file cannot lose a line: the
two reads saw different file states. Mechanism undetermined;
consistent with a cross-client append race or stale writeback on
the shared mount (two environments appending at the same EOF
offset, one write overwriting the other). Practical consequence:
the lane log is advisory only; it can gain, duplicate or lose
lines across environments.

## Decision (unchanged, now with more evidence)

1. Gen-4 stays alive. P's outputs are deterministic-identical and
   corroborating; killing gen-4 would risk a driver-less lane if P
   is ephemeral (P's liveness is unverifiable from this
   environment).
2. Closeout assembly MUST re-derive all verdicts from the raw
   per-pass .out and third.A/B files (as the assembler already
   does), never from the log; the log's line counts and duplicates
   are not evidence.
3. Raw-file clobber risk: the same incoherence could in principle
   overwrite a completed raw with a stale or torn version after the
   lane finishes. The closeout preverify must therefore re-scan
   ALL raws (BAD=0 gate) immediately before assembly, and the
   assembled kit pins every raw by sha256 (standing convention).
4. Both streams write identical deterministic content to the same
   raw paths (last-writer-wins = same bytes); the .done markers are
   likewise content-identical. The lane's stale-guards
   (verdict-prefix checks + re-run) self-heal torn files during the
   run.

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class (14170 included) are
UNKNOWN at all times. No verdict consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is chain-owner only. check.py/build.py
not run (no repo checkout; n11-lane convention). Computer unreachable
(scheduled task).
