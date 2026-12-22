# claim (1830z): class-29828 battery from-scratch stake (u61 band rank 135, next unclaimed after the 29004 stake) — CLOSED (same-session STOP_AT_WIN closure)

- Session context: 1830z long-lane session (same session as the 29004
  kit xcheck c6693617a6). Self-label 1830z.
- Queue check immediately before push: rank 127 = 16831 in flight
  (1550z), rank 128 = 17004 closed (1650z), rank 129 = 17044 closed
  (1720z), rank 130 = 17180 in flight (1650z), rank 131 = 23763 closed
  (1750z, STOP_AT_WIN 9/61, WIN child 753380), rank 132 = 26782
  citation-closable (adjudication pending, skipped by the queue),
  rank 133 = 28750 closed (1720z, STOP_AT_WIN 3/61, WIN child 873840),
  rank 134 = 29004 in flight (1750z-b, staked 18:13:51Z, 4/61 keys
  measured at ck1 18:27:18Z; xchecked by this session 18:33Z). **29828
  (viable_rank 135) unclaimed** (search_code 0 matches for 29828-battery
  immediately before this push; stake race protocol honored -- if a
  parallel stake lands within the push window, earlier ck0 timestamp
  wins per the 9809 precedent and the later session yields).
- Keys: 61 (unknown_r6 = 61 exactly), machine-extracted from the
  published u61 children CSV (blob-sha-verified bd0c99a16a01...); the
  extraction filter reproduces keys-29004.txt byte-exact (10th
  consecutive repro, re-verified this session in the 29004 xcheck) and
  keys-29828.txt is the 11th consecutive byte-exact extraction. legal
  mean 103.1311 (min 86, max 111), 0 dup s5_index, 0 dup key,
  0 winchild.
- Full-registry cross-check (addendum-4 post-state union, 2,064
  pair-unique rows / 2,019 unique kids, independently reconstructed from
  the published files this session): **0 pre-measured keys -- all 61
  keys are first cold-starts.** Dual-service 3 keys (886604+34700,
  889273+34796, 889588+34106, priorities 42/43/45); no WIN row on any
  dual key (none of the three kids is in the registry at all), so 29828
  is not citation-closable.
- Kit staged from the published 29004 kit (1750z-b) by machine sed
  (29004 -> 29828); the staging source pins were re-verified 12/12
  against its published MANIFEST this session (the 29004 xcheck) before
  sed, and the sed roundtrip (29828 -> 29004) was verified byte-exact
  6/6 on the staged scripts. Engines sha-pinned byte-exact (jsreplay
  845856175d3c..., third_impl 08ea958ff59c..., k18.csv ece228430fce...).
  Protocol unchanged: gate 4 fresh-cold @15M, 4/4 INDET -> 30M battery,
  third A/B at resolving cap, A30/B30 escalation, STOP_AT_WIN.
- k18cal START bracket PASS at 18:34:38Z: gate pp1/pp2 both
  node-exact `replay,0,5,88,0,15000000,2,2794769`, third nodes
  3,206,199 ttHits 1,825,665 (host value; pin judgment is nodes
  3,206,199 + ttOverwrites=66,792) ttOverwrites=66792, clean.
- Kit: research/experiments/n11-29828-battery-1830z-20261222/
  (MANIFEST-sha256 13 lines, self-line true-empty-hash convention).
- Read-only planning context: verdicts NOT consumed, all rows
  adoption-pending scratch, WIN/LOSS adjudication is the chain
  owner's alone. 11x11 empty board UNKNOWN (unchanged).

## Closure addendum (1830z, same session) — CLOSED

- STOP_AT_WIN terminal 3/61 at 18:42:38Z (measured the first 3 keys
  in published priority order; 58 unmeasured; completeness not
  claimed).
- **WIN child 889273 (dual-service 29828+34796, priority 43)**:
  WIN(1) @15M two-impl, gate 4/4 fresh-cold node-exact 5,755,173,
  third A/B pair-identical 6,789,250. Adoption-pending scratch,
  verdict NOT consumed.
- 886604 LOSS(2) (gate 2,916,921 / third 3,330,528 pair-identical);
  889588 LOSS(2) (gate 3,794,437 / third 4,368,389) — post-stop
  in-flight completion launched 18:39:01Z before the marker,
  disclosed per the 16246 convention.
- k18cal END PASS 18:44:42Z. WIN-aware closure audit 45/45 PASS
  (2-run byte-exact), audit script published alongside its output
  (output/audit_29828_closure.py). Verdict CSV 3 rows 0 mismatches.
- 11x11 empty board UNKNOWN (unchanged). Verdicts not consumed.
