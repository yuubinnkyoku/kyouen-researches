# 2026-12-30 n11-14593 double-driver incident (r1 thaw) + shared-file incoherence

Session: 2026-12-30 1659z long-term-lane session (owner of the
14593 battery, stake f36240ed by the 1619z session; this
session's ck1 d333f79f). Diagnosis is machine-checked from this
environment; the incident record follows the 14170 double-driver
precedent (_incident-14170-double-driver-20261208.md, 2026-12-08).

## Discovery (machine-checked)

Runner r2 (this session, pid 671, banner 16:59:58Z, runner log
runner-r2-1659z.log) is verified alive and progressing. From
~17:03Z a second writer stream ("r1", the PREVIOUS session's
runner, pid 6918, banner 16:56:22Z in runner-r1-1657z.log, the
runner disclosed in the stake publish) reappears:

- r1's log (mtime 17:06:05 in this environment's view) gained the
  line "P14593_LAUNCH 369389 17:06:05Z elapsed=583 running=2":
  r1's container, believed dead at this session's start (its
  processes were absent from this environment's /proc at
  ~16:59-17:00 and its log/slice files were absent from the raw
  dir), thawed at ~17:03Z and its runner continued.
- r1's 274934 worker wrote a duplicate pp1 row (wall 203,
  observed 17:03:32, later lost to a cross-environment append
  race) and a duplicate pp3 row (wall 203, present in
  gate-274934.txt between this session's pp3(209) and pp4(199),
  observed 17:26:56).
- r1 is invisible to this environment's /proc (checked 17:10,
  17:26, 17:30): it runs in the previous session's execution
  environment on the same host, sharing the knowledge mount.
  Its exact liveness beyond 17:06:05Z is unverifiable from here.

## r1's work independently verified (all legitimate)

Every r1 measurement that overlaps this session's r2 stream is
node-exact identical (deterministic engine, fresh-cold):

- 274934 pp1/pp3 (r1, walls 203/203) vs r2 pp1/pp3 (walls 190/209):
  both result=0 nodes=15,000,000, byte-identical on every replay
  field except wall_s.
- 169238: r1's worker died after pp1 (nodes 7,168,298, wall 102,
  written 16:58Z, inherited by this session's kit state); r2
  completed the key (done 17:07:19Z) with pp2-pp4 + third all
  node-exact vs the 4508-kit prior. No conflict.
- No WIN/LOSS conflict anywhere; no node mismatch anywhere.

## Shared-file incoherence (matches the 14170 observation)

gate-274934.txt exhibited the same cross-client append anomalies
the 14170 incident recorded: a row present at one read
(pp1 wall 203, 17:03:32) absent at a later read (17:07:44 count
implied 2 replay rows), and a row (pp3 wall 203) appearing at a
position between previously-written rows (first seen 17:26:56).
An append-only file cannot do either; the mechanism is the
shared-mount cross-environment writeback race described in the
14170 record. Practical consequence: per-key raw files are
advisory during the run; the closeout must re-scan ALL raws
(BAD=0 gate) immediately before assembly and pin every raw by
sha256, and the audit must be run against the final re-scanned
state, with duplicate rows (identical on all replay fields,
different wall_s only) disclosed and deduplicated by (kid, cap,
tag) at verdict derivation if needed.

## Decision (14170 precedent, unchanged)

1. r2 stays alive. r1's outputs are deterministic-identical and
   corroborating; killing r2 would risk a driver-less battery if
   r1 is ephemeral (r1's liveness is unverifiable from this
   environment, and r1's container has already frozen once).
2. The runner logs are advisory only; verdicts derive from the
   per-key raw files only.
3. Closeout preverify must re-scan ALL raws before assembly;
   every raw pinned by sha256 (standing convention).
4. Both streams write identical deterministic content to the
   same raw paths; done markers are content-identical up to the
   KEY_DONE timestamp line (duplicate KEY_DONE lines with
   different timestamps are possible and disclosed).
5. The done-marker skip makes each runner resume-safe; the
   double-driver overlap wastes CPU but cannot produce a
   conflicting verdict (deterministic engine, same caps, same
   protocol scripts, engine sha pinned at every invocation).

## Epistemic state

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right. check.py/build.py not run (no repo
checkout; n11-lane convention). Computer unreachable (scheduled
task).
