# claim (0155z): class-11038 battery takeover #2 (orphan resume) — STAKED

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone.
- Orphan basis: the 2010z lineage's last 11038 activity is the
  env-reset recovery c9b0aeb9 (runner r12 up 21:12:26Z on the
  388543 resume, maxpar 1). At stake time (01:56Z, 2026-12-26)
  that is ~4h44m of silence: no per-key publish, no recovery
  note, no runner-log update. The same 2010z lineage's 12741
  lane was taken over at 00:29Z (0035z stake cb6eaa4e) with no
  counter-publish from 2010z, confirming host death. The lane's
  orphan guideline is 75-110 min; this lineage's demonstrated
  reset-recovery time is ~10 min.
- Pre-stake re-check (01:56Z): list_commits since 01:52:30Z shows
  only the 14767 stake evidence (7238a7c1, 0200z session); no
  foreign 11038 stake, takeover, or publish exists after the
  2010z recovery c9b0aeb9. In-flight batteries 6126 (2315z
  lineage r16) / 12741 (0035z lineage r14) / 14767 (0200z
  lineage) are not touched.
- Plan (x3 convention): kit re-bridge from main (git blob sha1
  verified against the fresh directory listing), k18cal START,
  fixed audit on the 19 done keys, runner r13 (maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid). 388543 resumes from the
  published snapshot raws (pp1-pp4 + b1 rows grep-skipped;
  pre-reset host-A rows kept as cross-host consistency rows per
  the 2010z disclosure); 43 keys remain.
- Ownership: 11038 measurement moves to this host (0155z lineage)
  per the first-claim takeover precedent; a foreign publish on
  this kit triggers yield.
- Epistemic state: 19/62 done (all LOSS(2) @15M), 43 remaining;
  11x11 empty board **UNKNOWN** (unchanged); verdicts NOT
  consumed; all rows adoption-pending scratch.
