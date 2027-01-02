# Stake claim: n11-34283-battery-1315z-20270102

## 1. Queue position and class
- Class 34283 (u63 band), variable_rank 268 = 34283@63 in the
  1955z queue prep (n11-u63-queue-prep-259-268-1955z-20261231).
- 0145z blocker recheck (n11-u63-queue-blocker-recheck-0145z-
  20270101) resolved 34283's single deferral reason: the kid
  524382 is DONE-published in the 15540 kit
  (n11-15540-battery-1250z-20261222, prior: @15M 4/4 INDET ->
  30M battery 4/4 result=2 node-exact 15,932,427; third A30/B30
  @30M pair-identical result=2 19,371,188 / ttHits 9,309,647;
  legal 108; KEY_DONE capres=30000000 res15=0).
- Current-landscape re-verification this session (main df23338b,
  13:40:15Z): no 34283 claim/experiment/battery exists on main.
  Kid overlap vs all 22 published u63 battery keysets fetched and
  machine-checked: exactly 524382 x 15540, no other overlap. The
  1215z u63 verdict census WIN(1) candidate list (15 candidates)
  has zero overlap with 34283's 63 kids.

## 2. Keys provenance
- input/keys-34283.txt, 63 keys, sha256
  78fb5782a7065f13e049fb51732e529cce13c7ecf68e4ab6fcbccdea613428f7
  (2713 bytes), fetched byte-exact from the published 1955z prep
  kit (raw.githubusercontent.com; the github_app MCP text
  extraction can drop blank lines, so byte length was verified
  against the raw fetch).
- Format "s5_index key legal", published priority order, legal
  88-115, mean 108.444, 0 duplicate keys, 0 winchild keys.

## 3. Dual-service and prior-measurement disclosure
9 of the 63 keys are duals (they serve another class's battery
too); they are the first nine keys of the keyset:
- 955956 {34283,34946} p3 legal108
- 544729 {16211,34283} p45 legal106
- 900775 {30390,34283} p46 legal108
- 957727 {34283,34917} p49 legal96
- 958199 {34283,34934} p52 legal88
- 958207 {34283,34897} p100 legal108
- 957449 {34178,34283} p211 legal106
- 895549 {30081,34283} p339 legal104
- 524382 {15540,34283} p556 legal108

Prior measurements on these 9 keys:
- 524382: DONE-published same-engine prior in the 15540 kit
  (numbers in section 1). This battery will re-measure it under
  the 17025 protocol (cold re-measure; cross-kit reproduction
  record candidate for the chain owner).
- 957727 {34283,34917} and 958199 {34283,34934}: these keys also
  sit in the unpublished queues of the halted pre-band u59
  batteries 34917 (n11-34917-battery, 5/59 STOP_AT_WIN since
  12-21, WIN candidate 528015) and 34934 (n11-34934-battery,
  9/59 STOP_AT_WIN since 12-20, WIN candidate 546106). No prior
  measurement exists for either key (neither battery has
  published rows for them). u63 prep/recheck has not counted
  pre-band batteries as blockers (precedent: 33877's 505770 x
  15052, same situation).
- The other 6 duals: no prior measurement found on main.

## 4. Kit lineage
- 6526 -> 12166 -> 33877 (1250z stake 213d66c6) -> 34283 (this
  kit), sed class rename only, slice_end denominator stays 63.
- Engine pins unchanged through the whole chain: jsreplay.js
  sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df,
  third_impl.js sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  (git blob SHA1 12eac695... / 75fe206a... match the published
  33877 kit).
- Inverse roundtrip verified this session: all 6 renamed scripts
  (audit, build_verdict, k18cal, measure_one, merge_raw,
  parallel_slice) reverse-sed to the byte-exact git blob SHA1 of
  the published 33877 kit scripts. Zero residual 33877 tokens in
  the kit.

## 5. Calibration and audit
- k18cal START PASS 13:40:16Z: gate pp1/pp2 node-exact 2,794,769
  result=2 (walls 18/17s), third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean. Values reproduce the 1230z/1250z
  brackets exactly (determinism confirmed across environment
  resets).
- Fixed audit at stake: done-keys=0 PASS=0 FAIL=0 exit=0
  (output/audit-start-34283.log).

## 6. Runner
- parallel_slice_34283.sh r1, maxpar 2 (modest CPU per lane
  policy), budget 100000s, STOP_AT_WIN, done-marker skip, setsid
  detached. First nine keys are the 9 duals (published priority
  order); 524382 is a heavy 30M battery key (~35 min).

## 7. Ownership and epistemic state
- Ownership: 1315z long-term lane (this session).
- 11x11 empty board: UNKNOWN. Nothing in this stake changes that.
- Verdicts are NOT consumed. All rows this battery will publish
  are adoption-pending scratch. WIN/LOSS adjudication is the
  chain owner's exclusive right; this lane does not adjudicate.
