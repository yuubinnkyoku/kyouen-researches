# env-reset addendum (1725z takeover, class-29892 battery)

- Host env reset occurred at ~18:24-18:26Z (between the ck4 push at 18:17:31Z
  and the recovery bracket below; "Failed to execute Koyeb remote command"
  precursor observed at ~18:23Z, then the workspace was gone).
- Lost with the workspace (never published): the local raws and done markers
  of 891350 and 891349, which completed in-flight after the slice3 budget
  stop (launched 17:17:31Z / 18:18:51Z, slice3 SLICE_END unpublished).
  Their results are therefore re-measured from scratch in slice4
  (deterministic engines; cross-reset determinism was already demonstrated
  in the 0815z/1120z/1550z recoveries and by the k18cal brackets below).
  No other key was in flight at the reset: slice3 stopped launching at the
  3000s budget (18:21:32Z) with exactly those two keys in flight.
- Published and safe: ck1-ck4 (27 + 5 + 6 + 5 = 43/59 done markers with
  per-key raws), the takeover claim (8750ef86), audit-first re-parse 24/24,
  k18cal rr1/rr2 rows.
- Recovery (established procedure): kit re-staged from published blobs
  (engines sha-pinned byte-exact: jsreplay.js 845856175d3c...,
  third_impl.js 08ea958ff59c...), 43 published done markers re-staged,
  k18cal reset-recovery bracket rr3 PASS at 18:26:21Z (gate pp1/pp2
  node-exact 2794769 res=2 @15M; third 3206199/1825665 ttOverwrites=66792
  clean - identical to the START/rr1/rr2 rows, cross-reset determinism),
  slice4 resume launched 18:26:24Z (budget=3000s, maxpar=2, skip-grep on the
  43 published done markers; re-measures 891350/891349 then the remaining
  14 unmeasured keys: 891344 891352 891345 881970 833375 765005 673595
  505780 516921 134444 489041 409618 318903 218616).
- Verdicts are NOT consumed. WIN/LOSS adjudication is the chain owner's
  only. 11x11 empty board: UNKNOWN (unchanged).
