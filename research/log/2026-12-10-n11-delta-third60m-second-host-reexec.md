# 2026-12-10 n11 second-host re-execution: 9001 delta census + third-60M battery verify (0110z)

Long-term-lane repo-side scheduled session (00:56Z-01:10Z), sandbox second
host, mount unreachable. Companion log for the kit
research/experiments/n11-delta-third60m-second-host-reexec-0110z-20261210/
(commit ef9477e3; session-log typo fixup 4044a356: frozen-scope count
311/331 -> 311/311, MANIFEST pin refreshed, no other file touched).

Two already-published verification instruments that had only same-host
runs were re-executed from published blobs plus the pin-verified synced
knowledge root:

- 9001 closeout delta census (2110z kit, commit 8f4b487d):
  delta_9001.py on 16 sha-pinned public inputs + 7 pinned lane blobs +
  the mount worklist copy (pin 202992f5..., 63758 rows).
  DELTA9001_OK=102 BAD=0 x2; run1 == run2 == published verify/run1.log
  (sha256 7da5ea6c...); constructed post-9001 planner CSV byte-identical
  (sha256 24aabe7b...).
- r2182+r7695 third-60M battery third-party verify (2055z kit, commit
  51ebcc4d): verify_third60m.py on the synced-root battery lane dirs.
  THIRD60M_VERIFY_OK=55 BAD=0 x2; run1 == run2 == published run1.txt ==
  published run2.txt (sha256 f5f61b11...).

Staging was zero-transcription (batch fetch, pad-forced tool-result save,
byte-extract) with every file sha256-verified against its kit MANIFEST
before use (6/6 for the 2055z kit; the delta kit inputs are verified
in-run by its S0 gate, 16/16 + 7 lane pins + worklist pin, all MATCH).

Fresh observation at 0054Z and again at 0108Z: the synced-root 11426
lane is still stalled at r7805 pp1 @21:31:10Z (frozen scope 311/311
unchanged, no pp2+, no DONE marker), i.e. the mount driver never resumed
for >= 3h37m, consistent with the b3532c44 reclaim claim. This session
made no 11426 lane interaction (double-start prohibition).

Epistemic status: 11x11 empty board UNKNOWN. Verdicts NOT consumed; all
rows adoption-pending scratch; WIN/LOSS adjudication chain-owner only;
nodes are df-pn ledger values, not distances. check.py/build.py not run
(no repo checkout; convention disclosure). Mount unreachable (scheduled
task without the desktop app).
