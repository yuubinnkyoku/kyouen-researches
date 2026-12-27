claim (1900z): class-20117 battery - u62-band viable_rank 188 =
20117@62 from-scratch battery.

- Queue state at stake: per-class-summary-r6-u62.csv rank 188 =
  20117@62 (62 unknown, 0 winchild, groups_served 3); rank 187 =
  20111 claimed by the 1845z session (stake 0bb07feb, 19:39:20Z,
  active); rank 186 = 17113 CLOSED by this session (1900z
  takeover #1, closure data 49624962 + docs 5c13feb0). Ranks
  155-187 all claimed or closed. No 20117 claim, experiment
  directory or battery commit existed at the pre-push re-check
  (the only main-side 20117 mentions are the 20111 kit's
  serves-closure list and the band-scan worklist CSVs).
- Keys: 62 keys, 54th consecutive extraction (filter verified
  byte-exact against the published keys-17113.txt AND the
  published keys-20111.txt sha256
  981d12d613ec3073142331efcbe163afd62bd9b101c364fb48341349001b8684),
  sha256
  14c63d8897ff5128b19f4d1939d4c7d79f1f996206c78011de5a7a046f01f6cf,
  legal mean 104.403 (min 93 max 113), 0 dup s5_index, 0 dup
  key, 0 winchild.
- Serves-closure {20117, 20111, 16635, 17004, 17180, 18134,
  18958, 19659}: 7 dual-service keys (556600/16635,
  655219/19659, 665373/20111, 547201/17004, 566239/17180,
  605912/18134, 634913/18958). No partner-class battery kits
  exist for 16635/17004/17180/18134/18958/19659; the 20111 kit
  (1845z) is measuring 665373 in-flight -> 665373 is
  re-measured cold here for a cross-kit reproducibility record
  (562112/562139 same-engine precedent). Registry
  (published-winchild-registry.csv, 86 rows): 0 hits on all 62
  keys.
- Kit: sed 17113 -> 20117 from the published CLOSED 17113 kit
  (closure docs 5c13feb0; 0 natural 20117 tokens in the 17113
  originals, engine pins unchanged: jsreplay sha256 845856175d...
  / third_impl 08ea958ff59c... / k18.csv ece228430fce...,
  inverse roundtrip 6/6 byte-exact).
- k18cal START PASS 19:47:12Z on this sandbox host (gate
  pp1/pp2 node-exact 2,794,769, third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean); runner per
  parallel_slice_20117.sh (maxpar 2, done-marker skip,
  STOP_AT_WIN, budget 100000s, setsid detached).
- 20117 measurement owned by this sandbox lane (1900z lineage,
  long-term lane, same lineage as the 17113 takeover #1
  closure); parallel instances should not duplicate; a foreign
  publish on this kit triggers yield per the first-claim
  precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

## Takeover (0305z, 2026-12-27): orphan takeover of the stalled 1900z battery

- Orphan evidence: last battery-path commit = stake evidence f05bd1df
  at 19:47:42Z (list_commits path-filter at the pre-stake re-check
  03:09Z: 0 hits since). Silence 7h22m+ vs the ~120 min orphan bar
  (12741 takeover #10/#11 and 23766 0215z takeover precedents).
  Published ground truth: 0/62 done keys (the raw dir holds only the
  1900z stake-evidence k18cal bracket + audit log); 62 keys remain.
- The 1900z runner (setsid detached in the 1900z sandbox) died with
  that sandbox session; no key was ever measured. All 62 keys are
  cold-starts here (665373 dual-service {20111, 20117} cold
  re-measure per the claim's cross-kit convention).
- Bridge: kit 11/11 sha256-exact vs MANIFEST-sha256 (8 scripts + 2
  inputs + claim; engine pins 845856175d... / 08ea958ff59c... /
  k18.csv ece228430fce... unchanged).
- k18cal START PASS 03:08:29Z (3rd bracket): gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 / quads 95,670 clean (pins exact).
- Fixed audit at takeover: done-keys=0 PASS=0 FAIL=0
  (audit_20117.py re-parse; 0 done keys, 62 remain).
- 20117 measurement ownership moves to this sandbox lane (0305z
  lineage, same long-term lane); parallel instances should not
  duplicate; a foreign publish on this kit triggers yield per the
  first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

## Closure (0305z, 2026-12-27): STOP_AT_WIN terminal 3/62

- 556600 WIN(1) @15M two-impl (dual-service {16635, 20117},
  STOP_FIRST_WIN 03:13:41Z, 1st key cold-start), 655219 WIN(1)
  @15M two-impl (dual-service {19659, 20117}, STOP_FIRST_WIN
  03:13:34Z, 2nd key cold-start), 665373 LOSS(2) @30M battery
  (dual-service {20111, 20117}, in-flight completion, cross-kit
  node-exact reproduction of the 20111 kit's measurement).
- merge_raw 16 gate / 6 third rows, build_verdict 3 rows 0 mismatch
  (CSV CRLF md5 d6b265fea57a1517c213409e94e7fb28), fixed audit 1
  PASS + 2 known-limit FAIL (556600/655219 WIN rows, manually
  verified and disclosed per the 145020/436506/529355 precedent),
  k18cal END PASS 03:32:10Z. 59 keys unmeasured (STOP_AT_WIN
  terminal partial sweep, not a full-LOSS closure).
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.
