# claim (1041z): class-7710 battery from-scratch stake (u62 band rank 148, the eighth u62-band queue item) — STAKED

- Session context: 1041z long-lane session. Self-label 1041z. This
  session first took over the orphaned 6538 stake (kit rebuilt via the
  bridge route, 12/12 MANIFEST sha256 OK, k18cal START PASS 10:47:04Z,
  fixed audit 1/1 PASS, runner r1 launched 10:47:35Z), then detected
  the 1045z takeover of 6538 (log commit 6a20ae2cad 10:46:20Z, first
  claim) and yielded per the 0310z/0907z first-claim precedent
  (duplicate runner stopped before any key completed, done 1/62
  unchanged; yield published, commit 9289cd3c58; the 1045z host's
  ck1 at 10:57:06Z confirms the delegation was live), then staked
  the next unclaimed u62-band queue item. Pre-stake work for 7710:
  u62 children CSV fetched full (663,972 B / 12,083 lines, git blob
  121584c039ce...); the extraction filter re-reproduced keys-6538 and
  keys-6653 byte-exact (sha256 52a4f9b4a11e... / c681e71acabc... both
  matching the published pins) — keys-7710.txt is the 22nd
  consecutive extraction; the addendum-7 post-state (2,132 kids,
  pin match) rebuilt from the published 9 chain CSVs + addendum-7
  delta on this host.
- Queue check immediately before push (11:02Z re-check): u62 band:
  rank 139 = 3984 closed (2105z lineage). 140 = 4508 (2115z, 8 done,
  last publish 22:09Z 12/22). 141 = 4933 (parallel host, 18 done).
  142 = 6126 (0907z host, 8 done, ck8 10:35:26Z). 143 = 6536 (0100z,
  32 done, ck18 10:50:52Z). 144 = 6538 (1045z host, 2 done, ck1
  10:57:06Z). 145 = 6653 (0800z publisher, 57 done). 146 = 7118
  (0900z sibling, 19 done). 147 = 7626 (0510z, 19 done). **rank 148
  = 7710 is the next unclaimed queue item.** The 4 citation-closable
  u62 classes (12253/26779/29201/31765, ranks 166/193/195/203) sit
  behind 7710 and remain adjudication-pending. **7710 (viable_rank
  148) unclaimed** (claims listing + search_code for 7710 in claims
  paths, 7710-battery and n11-7710 anywhere: 0 matches, re-checked
  immediately before this push; stake race protocol honored — if a
  parallel stake lands within the push window, earlier ck0
  timestamp wins and the later session yields).
- Keys: 62 (unknown_now = 62 exactly), machine-extracted from the
  published u62 children CSV; keys-7710.txt is the 22nd consecutive
  extraction. legal mean 105.581 (min 86, max 113), 0 dup s5_index,
  0 dup key, 0 winchild keys. **Serves-classes closure: {7710, 9303,
  6345, 4596, 14620, 13248, 10583}** (serves-driven pre-stake sweep,
  per the 0100z part-2 lesson).
- Registry cross-check (addendum-7 post-state, 2,132 kids rebuilt on
  this host, pin match): **1 registry pre-measured key — 250385
  (dual 7710+13248, LOSS(2), published verdict row; source kit
  n11-13248-battery-0704z-20261219, gate 4/4 node-exact 2,717,854
  @15M result=2, third A/B pair-identical 3,108,872).** 0 WIN rows
  among the 62 -> not citation-closable; from-scratch battery
  required.
- In-flight raws-derived pre-measured keys (serves-driven sweep:
  13248 battery 57 done incl. 250385 / 6345 battery 3 done / 4596
  battery 5 done / 14620 battery 3 done; no batteries for
  9303/10583): **0 additional keys.** The pre-measured key's per-key
  raws (done/gate/legal/third, gate 16 lines and third 2 lines
  extracted from the 13248 kit's merged raw files) are copied into
  this kit byte-exact. Cache-reuse convention: 250385 is NOT
  re-measured; **61 first cold-starts.**
- Dual-service 6 keys (172837/221540/250385/272644/278280/278289;
  partners 4596/6345/13248/10583/14620/9303). The pre-measured dual
  key 250385 is LOSS(2) (adoption-pending), so no dual-closure WIN
  opportunity remains via it; a WIN on 172837/221540/272644/278280/
  278289 would close a second class (dual-closure WIN pattern).
- Kit staged from the published 6538 kit (0247z) by machine sed
  (6538 -> 7710) with 0 non-sed tokens; inverse roundtrip byte-exact
  8/8; 0 residual tokens; 0 natural 7710 tokens in the source
  scripts. **audit_7710.py carries the fixed-audit lineage**
  (published fixed audit_6126.py, 0057z closure-side
  third-escalation fix -> audit_6538.py -> audit_7710.py by sed,
  inverse roundtrip byte-exact) — third u62-band stake with the
  fixed audit from stake time; disclosed in the kit README. Engines
  sha-pinned byte-exact (jsreplay 845856175d3c..., third_impl
  08ea958ff59c..., k18.csv ece228430fce...). Protocol unchanged:
  gate 4 fresh-cold @15M, 4/4 INDET -> 30M battery, third A/B at
  resolving cap, A30/B30 escalation, STOP_AT_WIN.
- k18cal START bracket PASS at 11:00:40Z: gate pp1/pp2 both
  node-exact `replay,0,5,88,0,15000000,2,2794769`; third nodes
  3,206,199 ttHits 1,825,665 ttOverwrites=66792, clean, quads=95670,
  memoPower=22.
- Kit: research/experiments/n11-7710-battery-1041z-20261223/
  (MANIFEST-sha256 13 lines, self-line true-empty-hash convention).
- Read-only planning context: verdicts NOT consumed, all rows
  adoption-pending scratch, WIN/LOSS adjudication is the chain
  owner's alone. 11x11 empty board UNKNOWN (unchanged).
