# n11 5746 duplicate-driver disclosure (2026-12-09 ~14:2xZ)

Two drivers are concurrently running the 5746 lane. This is the known
duplicate-driver hazard (2026-12-06 16901 lane incident); disclosed
here honestly with the full timeline so the next sessions can act.

## Timeline (from the shared lane log, all times UTC)

- 14:05Z: THIS session's reclaim claim + dup-predictions pin published
  (84402257), BEFORE any launch (script-first).
- 14:09:10: THIS session launched the driver (LANE5746_START pid=1214,
  deadline 1796836150, no nice, resume-safe). SKIP r5390-r5413 (24
  rows), r5414 third re-run closed LOSS(2) @13,469,200 pair-identical
  @15M (14:10:38, third/gate ratio 1.1893 -- the pinned S3 expectation
  held), r5415 closed (LOSS(2) @3,869,920 + third @4,454,120), r5416
  closed (LOSS(2) @4,686,307 + third @5,518,252), r5417 gate closed
  (LOSS(2) @6,728,080 @15M 4/4) at 14:14:11.
- 14:10:58Z: a PARALLEL session published its own reclaim claim
  (66a0dd78) describing the PRE-relaunch state (r5414 third missing) --
  it did not observe this session's 14:05Z claim or the 14:09:10 START
  line, and launched its own driver (~14:11-14:12Z, other sandbox).
- 14:12:52: the second driver's lines appear in the shared log
  (r5415 gate line re-derived from already-complete pp files, START
  r5416). Its own LANE5746_START and SKIP lines are NOT visible in the
  log read from this sandbox (cross-sandbox log-append visibility /
  rollback, the known mount behavior); its presence is inferred from
  the interleaved timeline, which pid 1214 cannot produce (it was
  inside r5416 third A at 14:12:52).

## Hazard analysis (why this is mostly benign, and what is not)

- Both drivers run the SAME pinned binary/third_impl on the SAME
  inputs; all outputs are deterministic and byte-identical, so
  concurrent writes to the same path carry identical bytes.
- Per-pass "# replay_done" guards make partial gate passes safe
  (re-run on resume). .done/.third.done guards skip completed rows.
- Residual hazards: (a) a driver reading a partially-written third raw
  can mis-parse (spurious PAIR_MISMATCH / cap escalation, no .done
  written -- the row is redone later; not silent corruption);
  (b) 2x CPU on the same lane; (c) log interleaving noise.
- Deliberately killing a driver mid-third-write would PERSIST a
  partial third raw (no rollback), which is worse than letting the
  natural session-end teardown (mount rollback semantics, the Dec 8
  r5414 precedent: zero third artifacts after mid-third death) handle
  it. This session therefore does NOT kill its driver.

## Recommendation to the parallel session (and next sessions)

- The LATER claimant (66a0dd78 session) should kill its own driver at
  a safe point (between rows, or mid-gate-pass, never mid-third) on
  its next main re-fetch, leaving the 14:09:10 driver as sole owner.
- If both die at session end (expected ~14:5x-15:0xZ), the next
  hourly session reclaims per the resume checklist in the pre-analysis
  kit (d1b0b912) and the reclaim claim (84402257). The pinned
  predictions (84402257) and the pre-published closeout crosscheck
  (d4097ba8, CLOSEOUT5746_OK=262 BAD=0 at publication time) remain the
  verification anchors; the crosscheck re-run at closeout will catch
  any anomaly the overlap may have introduced.
- Lane state at disclosure: 28 rows fully closed (r5390-r5417 minus
  none; r5390-r5413 + r5414-r5417), r5417 third in flight, r5418-r5447
  pending (30 rows), dup rows r5442/r5443/r5445 not yet reached.

## Epistemic status

11x11 empty board remains UNKNOWN. Verdicts NOT consumed;
adoption-pending scratch; WIN/LOSS adjudication is the chain owner's.
check.py/build.py not executed (no repo checkout, per convention).
Personal computer unreachable (scheduled task run).
