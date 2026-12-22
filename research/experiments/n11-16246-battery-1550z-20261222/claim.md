# claim (1550z): class-16246 battery from-scratch (u61 band rank 126, next unclaimed after the 14568 parallel stake)

- Session context: 1550z long-lane session. This session first staged
  viable_rank 125 = 14568@61 from the published 12200 kit (machine sed,
  two-run byte-exact, k18cal START PASS 15:54:27Z), but a parallel 1550z
  session pushed its own 14568 ck0 at 15:54:38Z (819497c3) while this
  session was still pre-push; per the 9809 precedent this session yields
  the 14568 stake (nothing pushed to the 14568 kit path by this session).
  Yield-time mutual verification: the parallel session's published 14568
  kit is byte-exact identical to this session's local staging on all 10
  non-README/claim files (k18.csv, keys-14568.txt, 6 derived scripts,
  jsreplay.js, third_impl.js), and its k18cal bracket is node-exact on
  all pin fields (gate 2,794,769 x2, third 3,206,199 ttOverwrites=66,792;
  only wall_s comment fields differ) -- a two-host verification of the
  deterministic staging, same as the 9809 26-second collision disclosure.
- The u61 band queue head is consumed in published viable_rank order:
  rank 110 = 8825 closed by 0900z (STOP_AT_WIN 7/61, WIN child 309954,
  closure claim 055351bd), rank 111 = 13547 staked by 1050z (1310z
  takeover; env reset #7 restage 1425z), rank 112 = 3610 staked by 0900z,
  rank 113 = 3822 staked by 1150z, rank 114 = 4596 staked by 1200z, rank
  115 = 6503 closed by 1230z (STOP_AT_WIN 3/61, WIN child 162806, closure
  claim 201c2d71), rank 116 = 6860 staked by 1300z (in flight), rank 117 =
  6961 staked by 1320z (in flight), rank 118 = 7486 skipped as
  citation-closable (published WIN child 162791, 0900z registry), rank
  119 = 9176 staked by 1230z (in flight), rank 120 = 9378 staked by 1400z
  (in flight, ck9 15:36Z), rank 121 = 9435 skipped as citation-closable
  (published WIN child 323727, 12914 kit, 0900z audit), rank 122 = 9710
  staked by 1430z (in flight, ck8 15:15Z), rank 123 = 9809 staked by 1450z
  (parallel session, in flight), rank 124 = 12200 staked by 1450z (in
  flight; env reset ~15:45-15:48Z disclosed 15:50Z, re-staged by the
  managing session), rank 125 = 14568 staked by the parallel 1550z session
  (in flight). **This session stakes viable_rank 126 = 16246@61
  (groups_served 3)**, the next unclaimed class needing a battery, as a
  from-scratch STOP_AT_WIN battery. Stake race disclosure: claims listing
  re-fetched immediately before this push (0 matches for 16246); if a
  parallel stake lands within the push window, earlier ck0 timestamp wins
  per the 9809 precedent and the later session yields.
- Keys: 61 (unknown_r6 = 61 exactly), machine-extracted from the
  published u61 children CSV; extraction filter reproduces the published
  keys-8825.txt byte-exact (contains-semantics, 18th consecutive, verified
  this session against the published CSV fetched fresh at 15:51Z and the
  published keys-8825.txt). legal mean 100.8197 (min 84, max 111),
  priorities 93..7202, 0 dup s5_index, 0 dup key, 0 winchild.
  Full-registry cross-check (2,050-row combined registry: 1,927-row 0900z
  published-verdict-rows.csv + 66-row 1450z addendum f19e1edc05 + 57-row
  12213 closure verdict CSV incorporated by the 1500z addendum-2
  0a9a8420): 0 pre-measured keys among the 61; all 61 are first
  cold-starts under this lineage. Dual-service 3 keys: 528105 (31157 +
  16246, priority 93), 546529 (31542 + 16246, priority 94), 547560
  (30409 + 16246, priority 95), all first cold-starts (0 registry rows);
  partner status at staging: 31157 (u60 band) is not among the 13
  in-flight kits of the 1500z addendum-2 sweep and 528105 has no registry
  row, 31542/30409 are u57-band classes with no registry rows for
  546529/547560.
- Kit staged from the published 12200 kit (1450z, same-day lineage) by
  machine sed (12200 -> 16246); before sed, the 10 non-README/claim files
  (6 derived scripts + jsreplay.js + third_impl.js + input/k18.csv +
  input/keys-12200.txt) were verified byte-exact against the published
  12200 MANIFEST pins, the sed roundtrip (16246 -> 12200) reproduces all
  6 derived scripts byte-exact, and two independent staging runs are
  byte-exact identical. Engines sha-pinned byte-exact (jsreplay
  845856175d3c..., third_impl 08ea958ff59c..., k18.csv ece228430fce...).
  Protocol unchanged: gate 4 fresh-cold @15M, 4/4 INDET -> 30M battery,
  third A/B at resolving cap, A30/B30 escalation, STOP_AT_WIN.
- k18cal START bracket PASS at 15:57:54Z: gate pp1/pp2 both node-exact
  `88,0,15000000,2,2794769`, third nodes 3,206,199 ttHits 1,825,665 (host
  value; environment-sensitive field -- pin judgment is nodes 3,206,199 +
  ttOverwrites=66,792, per the 1450z lesson) ttOverwrites=66792, clean.
- Kit: research/experiments/n11-16246-battery-1550z-20261222/
  (MANIFEST-sha256 13 lines, self-line empty-hash convention).
- Read-only planning context: verdicts NOT consumed, all rows
  adoption-pending scratch, WIN/LOSS adjudication is the chain owner's.
  16246 is a projection input class under ifadopted_r6, not an adjudicated
  verdict.
- **11x11 empty board: UNKNOWN (unchanged).**
- status: COMPLETE (STOP_AT_WIN terminal 4/61, first WIN child 547560
  @15M two-impl at 16:06:50Z; post-stop completions 528105 WIN @15M
  two-impl and 547566 WIN gate @15M + third @30M, disclosed; 546529
  LOSS(2) @15M two-impl; 57 keys unmeasured, completeness not claimed;
  closure addendum below)

## Closure addendum (1550z): class-16246 battery COMPLETE - STOP_AT_WIN terminal 4/61

- Terminal: first WIN child 547560 WIN(1) two-impl @15M (gate 4/4
  node-exact 2,839,890; third A/B pair-identical 3,280,150, ttHits
  1,788,585, ttOverwrites=76,155, clean) at 16:06:50Z; STOP_AT_WIN
  honored, no further keys launched except the disclosed race-window
  launch below.
- Post-stop completions (disclosed): 528105 WIN(1) two-impl @15M (gate
  4/4 node-exact 6,911,397; third A/B pair-identical 8,105,002, ttHits
  4,305,905, ttOverwrites=3,910,839, clean), in flight at the stop,
  done 16:08:18Z. 547566 WIN(1) (gate 4/4 node-exact 13,537,472 @15M;
  third A/B INDET runlimit:cap @15M -> A30/B30 @30M WIN(1) 16,177,705
  pair-identical, ttHits 8,115,565, ttOverwrites=11,983,401, clean):
  launched by the slice loop in the stop-marker race window (the
  launcher's marker check raced 547560's marker write), completed
  post-stop by the closure pipeline at 16:18:38Z.
- 546529 LOSS(2) two-impl @15M (gate 4/4 node-exact 3,307,940; third
  A/B pair-identical 3,792,705, ttOverwrites=202,366, clean), measured
  before the stop. 57 keys unmeasured; completeness NOT claimed.
- k18cal END bracket PASS 16:10:59Z (gate 2,794,769 2x node-exact;
  third 3,206,199 ttOverwrites=66,792 clean).
- Verdict CSV: costchild-verdict-16246.csv (4 rows: 3 WIN + 1 LOSS, 0
  mismatch; md5 raw-CRLF 6578c8b33ec41becfcf99321d277ad19 / LF
  d9dc02fe75b8a99031c80c0d60e5c341). Closure audit 61/61 PASS,
  TERMINAL-SIGNATURE OK (audit_16246_closure.py).
- Env reset ~16:20Z disclosed: pre-reset local ck2/ck3 drafts lost,
  zero published-data loss (closure raws already on main in ck1
  45a9f7d5); ck2 evidence regenerated byte-exact from the published
  ck1 raws alone (verdict CSV md5 identical to the pre-reset local
  build) -- the closure evidence is independently regenerable from
  published data.
- Citation candidates (adjudication is the chain owner's alone): WIN
  child 547560 serves 16246 + 30409 (u57 band), WIN child 528105
  serves 16246 + 31157 (u60 band); 547566 single-service. 16246
  remains a projection input class under ifadopted_r6; verdicts NOT
  consumed.
- **11x11 empty board: UNKNOWN (unchanged).**
- Publication: ck0 89adeee7e6 (stake, fetch-back 16/16 byte-exact),
  ck1 45a9f7d5 (closure raws), ck2 4c4b448a (verdict CSV + closure
  audit, env-reset recovery), ck3 (this docs commit).
