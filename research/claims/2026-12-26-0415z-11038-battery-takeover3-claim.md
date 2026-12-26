# claim (0415z): class-11038 battery takeover #3 (orphan resume) — STAKED

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone.
- Orphan basis: the 0155z lineage's last 11038 activity is ck21
  (773b797c, 02:48:03Z, 24/62, runner r13 log extended with
  351961+355625 in flight). At stake time (04:19Z, 2026-12-26) that is
  ~91 min of silence: no per-key publish, no recovery note, no
  runner-log update. The two in-flight keys are standard-type
  expectations on a kit whose recent keys (336599/341275/348996)
  each resolved in ~10 min windows; 91 min is 9x the class norm even
  for a 30M-battery pair. The 04:01-04:02Z env-reset death wave
  (14791/14767 recoveries 0e25a739/2bcd26cb) makes host death the
  best explanation; the lane's demonstrated reset-recovery time is
  ~10-20 min and none appeared. The lane's orphan guideline is
  75-110 min; 91 min qualifies.
- Pre-stake re-check (04:19Z): list_commits since ck21 (02:48Z) shows
  no foreign 11038 stake, takeover, or publish — only addendum-36
  (37740a51, audit reference) and unrelated lane commits, HEAD
  94a411cf (addendum-39, 0300z audit lane). In-flight batteries
  6126 (0210z r18) / 12741 (0225z r16) / 14788 (0210z r2) / 14791
  (0300z r1) / 14767 (0300z r3) are not touched.
- Plan (x3 convention): kit re-bridge from main (git blob sha1
  verified against the fresh directory listing), k18cal START,
  fixed audit on the 24 done keys, runner r14 (maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid). 351961/355625 resume as cold
  re-measures (no done markers, resume-safe); 38 keys remain
  (23 LOSS(2) + 388543 INDET-at-30M battery-exhausted terminal,
  60M lane candidate, NOT a resolution).
- Ownership: 11038 measurement moves to this host (0415z lineage)
  per the first-claim takeover precedent; a foreign publish on this
  kit triggers yield.
- Epistemic state: 24/62 done (23 LOSS(2) + 1 INDET-at-30M), 38
  remaining; 11x11 empty board **UNKNOWN** (unchanged); verdicts NOT
  consumed; all rows adoption-pending scratch.
