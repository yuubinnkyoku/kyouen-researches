# claim (1243z): n11-9303 battery stake — u62 band viable_rank 152 =
9303@62 from-scratch battery, 2 pre-measured keys, 60 first
cold-starts, STOP_AT_WIN (adoption unchanged, verdicts not consumed)

- Queue re-check at 12:56Z: ranks 139-151 all claimed/closed (151 =
  9244 staked by the 1219z host at 12:44:04Z, active); **next
  unclaimed = rank 152 = 9303@62 (groups_served 3)**. Pre-push
  re-checks: search_code 0 hits for n11-9303-battery / 9303-battery;
  claims listing 0 entries; experiment directory did not exist; tip
  re-fetched immediately before push.
- keys-9303.txt = **25th consecutive extraction** (62 keys, legal mean
  106.226, 0 dup, 0 winchild; extraction filter re-reproduces
  keys-8910 byte-exact, sha256 fee37f1c5144... = published pin);
  sha256 4e73ea6474cd10f71226f3cabb2fb485a6ab15af8c019df4fbb93d33b5c
  9949b.
- Serves closure {4596, 6345, 7710, 9303, 10583, 13248, 14620}; 6
  dual-service keys (198972/322333/322347/251773/278289/172863), the
  first four unmeasured keys in priority order are all dual-service.
- Registry rebuild (addendum-8 post-state, 11 published chain files +
  delta on this host): 2,244 pairs / 2,194 kids / 101 WIN / 111 kits /
  0 conflicts — all matching the published pins. Intersection with the
  62 keys: **1 pre-measured key (322333 LOSS(2), 13248 kit), 0 WIN ->
  not citation-closable**.
- In-flight sweep: 7710 battery 6 done contains **278289 LOSS(2)**
  (gate 4/4 node-exact 4,553,624, third A/B pair-identical 5,260,648,
  ck2 fa87e9dc9f) -> **total pre-measured = 2, 60 first cold-starts**.
  Raws reused byte-exact (322333 from the 13248 merged raws by
  row-prefix extraction; 278289 from the 7710 per-key files).
- Kit staged from the published 8910 kit by machine sed (8910 -> 9303),
  inverse roundtrip byte-exact 8/8, 0 natural 9303 tokens;
  audit_9303.py = fixed-audit lineage 6th (6126 -> 6538 -> 7710 ->
  7869 -> 8910 -> 9303); engine pins unchanged (jsreplay 845856175d3c…,
  third_impl 08ea958ff59c…, k18.csv ece228430fce…).
- k18cal START PASS 13:02:38Z (eighth independent host reproduction).
  Fixed audit at stake: **2/2 PASS** (322333 nodes 4,040,722; 278289
  nodes 4,553,624, both LOSS(2) @15M).
- Runner: parallel_slice_9303.sh, maxpar 2, STOP_AT_WIN, done-marker
  skip. 9303 measurement owned by this host (1243z lineage); parallel
  instances should not duplicate.
- Session context: this session first published the 8910 closure xcheck
  (56/56 checks PASS, commit 52cfb24c15) and did not touch any
  in-flight battery.
- **11x11 empty board UNKNOWN (unchanged).** Verdicts NOT consumed;
  all rows adoption-pending scratch.
