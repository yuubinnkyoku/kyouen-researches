# n11-34283-battery (1315z) - 63-key STOP_AT_WIN battery

Class 34283 battery, 1315z long-term-lane sandbox session. u63-band
variable_rank 268 = 34283@63, from the 1955z queue prep
(n11-u63-queue-prep-259-268-1955z-20261231) with the 0145z blocker
recheck resolution (n11-u63-queue-blocker-recheck-0145z-20270101:
34283's single deferral reason resolved into the DONE-published
same-engine prior 524382 in the 15540 kit) and a full
current-landscape re-verification this session (kid overlap vs all
22 published u63 battery keysets fetched and machine-checked:
exactly 524382 x 15540, no other overlap).

Kit lineage: sed 33877 -> 34283 from the published 33877 kit
(1250z stake 213d66c6; lineage 6526 -> 12166 -> 33877 -> 34283;
engine pins unchanged through the whole chain; NO content change
beyond the class rename - slice_end denominator stays 63; inverse
roundtrip verified this session: all 6 renamed scripts reverse-sed
to the byte-exact git blob SHA1 of the published 33877 kit scripts).

## Status
- Rank 268 in the u63 band. 63 unknown children, 0 winchild keys,
  54 cold single-service keys + 9 dual keys (1 with a published
  same-engine prior: 524382 in the 15540 kit - cross-kit
  reproduction record candidate, 17025 protocol; 2 further duals
  sit in the unpublished queues of the halted pre-band u59
  batteries 34917/34934 - disclosed in claim.md, no prior
  measurement exists for them).
- Keys: 63 (sha256
  78fb5782a7065f13e049fb51732e529cce13c7ecf68e4ab6fcbccdea613428f7,
  2713 bytes), from the published 1955z prep kit, fetched
  byte-exact, legal 88-115 mean 108.444, 0 dup, 0 winchild,
  0 WIN-candidate overlap vs the 1215z census list.
- Serves-classes dual keys 9 (the first nine keys of the keyset):
  955956 {34283,34946} p3, 544729 {16211,34283} p45, 900775
  {30390,34283} p46, 957727 {34283,34917} p49, 958199 {34283,
  34934} p52, 958207 {34283,34897} p100, 957449 {34178,34283}
  p211, 895549 {30081,34283} p339, 524382 {15540,34283} p556.
- k18cal START PASS 13:40:16Z (gate pp1/pp2 node-exact 2,794,769,
  third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean;
  values reproduce the 1230z/1250z brackets exactly).
- Runner: parallel_slice_34283.sh r1, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys provenance,
  dual-service + prior-measurement disclosures, kit lineage,
  k18cal START PASS).
- input/keys-34283.txt - 63 keys, "s5_index key legal" format,
  published priority order.
- scripts/ - battery scripts (sed 33877 -> 34283; jsreplay.js /
  third_impl.js engine pins unchanged).
- output/raw/ - per-key gate/third/legal/done raws, slice logs,
  runner logs, k18cal bracket rows, audit logs.

## Epistemic state
- 11x11 empty board: UNKNOWN. Nothing in this kit changes that.
- Verdicts are NOT consumed. All rows are adoption-pending
  scratch. WIN/LOSS adjudication is the chain owner's exclusive
  right.
