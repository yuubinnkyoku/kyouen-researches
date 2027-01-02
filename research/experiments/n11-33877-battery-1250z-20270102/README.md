# n11-33877-battery (1250z) - 63-key STOP_AT_WIN battery

Class 33877 battery, 1250z long-term-lane sandbox session. u63-band
variable_rank 261 = 33877@63, from the 1955z queue prep
(n11-u63-queue-prep-259-268-1955z-20261231) with the 0145z blocker
recheck cleared (n11-u63-queue-blocker-recheck-0145z-20270101).

Kit lineage: sed 12166 -> 33877 from the 1130z-lane bridged 12166 kit
(lineage 6526 -> 12166 -> 33877; engine pins unchanged through
the whole chain; NO content change beyond the class rename -
slice_end denominator stays 63; inverse roundtrip verified this
session: all 6 renamed scripts reverse-sed to the byte-exact git
blob SHA1 of the published 12166 kit scripts).

## Status
- Rank 261 in the u63 band. 63 unknown children, 0 winchild keys,
  54 cold single-service keys + 9 dual keys (4 with published
  same-engine priors: 891349 in the 29892 kit, 901467
  in the 30635 kit, 951687 in the 33576 kit, 954141 in the 33779
  kit - cross-kit reproduction record candidates; in-flight
  overlap vs the 21 published u63 batteries is exactly 901467).
- Keys: 63 (sha256
  65a96c347bec4a4d4e92b676e9e7c73a89ffc2ef7d4d836886eaf8308eac9801),
  from the published 1955z prep kit, fetched byte-exact,
  legal 96-115 mean 109.079, 0 dup, 0 winchild.
- Serves-classes dual keys 9: 547210 {17103, 33877} p492, 901467
  {30635, 33877} p493, 954948 {33877, 33879} p496, 954949
  {33877, 33880} p499, 947052 {33301, 33877} p503, 951687 {33576,
  33877} p507, 954141 {33779, 33877} p512, 891349 {29892,
  33877} p522, 505770 {15052, 33877} p700 - the first nine
  keys of the keyset.
- k18cal START PASS 12:50:15Z (gate pp1/pp2 node-exact 2,794,769,
  third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean;
  values reproduce the 1230z session's bracket exactly).
- Runner: parallel_slice_33877.sh r1, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys provenance,
  dual-service + prior-measurement disclosures, kit lineage,
  k18cal START PASS).
- input/keys-33877.txt - 63 keys, "s5_index key legal" format,
  published priority order.
- scripts/ - battery scripts (sed 12166 -> 33877; jsreplay.js /
  third_impl.js engine pins unchanged).
- output/raw/ - per-key gate/third/legal/done raws, slice logs,
  runner logs, k18cal bracket rows, audit logs.

## Epistemic state
- 11x11 empty board: UNKNOWN. Nothing in this kit changes that.
- Verdicts are NOT consumed. All rows are adoption-pending
  scratch. WIN/LOSS adjudication is the chain owner's exclusive
  right.
