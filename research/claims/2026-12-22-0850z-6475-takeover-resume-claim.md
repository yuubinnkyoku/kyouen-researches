# claim (0850z, 2026-12-22): class-6475 battery TAKEOVER-RESUME (rank 100, u60 band)

- Takeover justification: the 0250z session staked class 6475 from scratch
  (research/claims/2026-12-22-0250z-6475-battery-claim.md) and last published
  activity is the slice2-end log + ck16 at 04:34:45Z (27/60 keys done, all
  LOSS(2) two-impl, 0 WIN, 0 legal mismatch). No takeover or resume claim
  for 6475 exists as of this stake; claims listing re-checked. The 0250z
  session's slice3 was in flight from prio 29 = 40553 when its environment
  was lost; that key is re-measured deterministically here (same
  engines/pins, fresh-cold).
- Resume state reconstructed from published files only (no local state
  from the 0250z session): kit core 13 files fetched byte-exact from
  n11-6475-battery-0250z-20261222 (12/13 sha256-MANIFEST verified; README.md
  differs by design because the 0250z session updated its Status section
  after staging), all 27 published done markers + both k18cal raw
  transcripts fetched. Machine-checked locally: 60 keys, 27 done, 33
  remaining, first undone = line 28 (prio 29) = 40553 legal 100, matching
  the published README resume point.
- k18cal RR bracket PASS on this host at 10:07:02Z: gate
  `88,0,15000000,2,2794769` node-exact both passes, third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792 (appended to
  the local k18cal transcripts; published with the next raw batch).
- Protocol unchanged (STOP_AT_WIN=1, maxpar=2 on this 2-core host, per-key
  legal probe -> gate 4 fresh-cold @15M -> 4/4 INDET -> 30M battery ->
  third A/B at the resolving cap -> third INDET -> A30/B30 @30M).
  Engines jsreplay.js 845856175d3c... / third_impl.js 08ea958ff59c...
  sha-pinned fail-closed, byte-exact per MANIFEST.
- Publication policy (env-reset lessons): per-key raws published at every
  key completion / small batch; a WIN child's raws published immediately
  at the stop marker. No k18cal done markers published into output/raw.
- Dual-driver avoidance: if the 0250z owner session or any parallel session
  is found actively measuring class 6475, this session yields immediately.
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
