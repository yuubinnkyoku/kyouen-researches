# claim (1310z): class-13547 battery takeover-resume (5/61 banked by 1050z, first undone key = 218829)

- The 1050z session staked class-13547@61 (u61 band viable_rank 111) as a
  from-scratch STOP_AT_WIN battery and banked 5/61 keys (ck2 11:53:47Z,
  last activity), then went silent past the takeover threshold (~80 min
  with no checkpoint). This session takes over the resume per the lane
  convention (6475/6419 takeover lineage): **claim pushed before any
  re-measurement.**
- Banked state (published, verified by fetch-back this session): 466821 /
  466829 / 466820 / 466823 / 466814 all LOSS(2) two-impl @15M
  (gate 4/4 fresh-cold node-exact: 14331158 / 12470179 / 8428268 / 8443578 /
  8643957; third A/B pair-identical at the same counts). 466821 is the
  third-INDET-at-cap escalation case (A/B runlimit:cap @15M -> A30/B30 @30M
  pair-identical LOSS(2) 17392550/8693360), the same expected audit
  signature as 916578 (31157) and 199224 (9450). 0 WIN so far.
- Kit re-staged from the published GitHub kit files (no repo checkout):
  engines sha-pinned byte-exact (jsreplay 845856175d3c..., third_impl
  08ea958ff59c...), measure/audit/merge/slice/k18cal scripts and
  keys-13547.txt / k18.csv all sha-verified against the published
  MANIFEST-sha256. build_verdict_13547.py staged as a cleaned LF variant
  (the published 4161-byte file contains a 2-byte non-ASCII artifact in
  the unreachable 60M-escalation note string; every reachable code path
  is byte-identical; the published file itself is NOT modified).
- Audit-first re-parse of the restored raws reproduces the published
  state exactly: 4 PASS + 1 expected escalation signature (466821
  third-result-vs-gate), 56 keys remaining, first undone = 218829.
- Protocol unchanged: k18cal RR bracket before resuming, then
  parallel_slice (budget-limited, maxpar 2) in published priority order,
  STOP_AT_WIN honored; checkpoints published as keys complete.
- Read-only planning context: verdicts NOT consumed, all rows
  adoption-pending scratch, WIN/LOSS adjudication is the chain owner's.
- **11x11 empty board: UNKNOWN (unchanged).**
- status: OPEN (takeover-resume in flight)
