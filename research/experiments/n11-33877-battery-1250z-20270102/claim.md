claim (1250z): class-33877 battery - u63-band variable_rank 261 =
33877@63 from-scratch battery.

- Queue state at stake: rank 261 = 33877@63 per the 1955z u63
  queue prep (n11-u63-queue-prep-259-268-1955z-20261231: 63 keys
  prep, 0 dup, legal 96-115 mean 109.079, 0 winchild,
  citation-closable not listed) and the 0145z blocker recheck
  (n11-u63-queue-blocker-recheck-0145z-20270101: the 33877 defer
  reason is cleared; full current-landscape prep re-verification
  done before this stake). The queue classes ahead of
  33877 are held or active at stake time: 23769 (44/63) is under
  chain-owner adjudication hold (WIN candidate 760030), 14711 is
  the active 1100z-lane battery (ck25 88e7e2be at 12:26:31Z), and
  the others are blocked or citation-closable per the 0145z
  recheck. Pre-push re-check at main 4553a37e: no 33877 claim,
  experiment directory or battery commit exists (code search
  "33877" only hits prep/blocker/census CSVs and dual-partner
  sweeps naming it as an unstaked queue class).
- Keys: 63 keys from the published 1955z prep kit
  (n11-u63-queue-prep-259-268-1955z-20261231/input/keys-33877.txt),
  fetched byte-exact this session: 2529 bytes, sha256
  65a96c347bec4a4d4e92b676e9e7c73a89ffc2ef7d4d836886eaf8308eac9801,
  63 rows, published priority order (the 9 duals first).
- Serves-classes dual keys 9 (the first nine lines of the keyset, so
  the runner's first waves measure all nine): 547210 {17103,
  33877} p492, 901467 {30635, 33877} p493, 954948 {33877, 33879}
  p496, 954949 {33877, 33880} p499, 947052 {33301, 33877} p503,
  951687 {33576, 33877} p507, 954141 {33779, 33877} p512, 891349
  {29892, 33877} p522, 505770 {15052, 33877} p700.
- Prior-measurement disclosure (code search on all 9 dual key
  strings, plus an in-flight overlap check of this keyset against
  all 21 published u63 battery keysets fetched this session): 4
  dual keys have published same-engine prior measurements -
  891349 LOSS(2) @15M in the 29892 kit (gate 7,581,312 / third
  9,004,365, legal 102), 901467 LOSS(2) @15M in the 30635 kit
  (gate 8,296,447 / third 9,833,693, legal 108), 951687
  LOSS(2) @15M in the 33576 kit (gate 12,272,776 / third
  14,390,654, legal 96), 954141 LOSS(2) @15M in the 33779 kit
  (gate 9,349,889 / third 10,991,184, legal 104) - all four
  re-verified against the published raw rows this session (gate
  node counts, third node counts, legal, KEY_DONE res15=2). The
  cold re-measures here create same-engine cross-kit
  reproduction records for those four lines (17025 protocol).
  In-flight overlap vs the 21 published u63 batteries: exactly
  one key, 901467 (30635); no other key of this keyset appears
  in any published u63 battery keyset. 505770's code-search hits
  in the 7869 kit are a numeric substring coincidence (key_hi
  1188950577074143232 contains "505770"; no 505770 measurement
  exists there). The 54 single-service keys are cold by
  construction (33877 first appears in the u63 band).
- Kit: sed 12166 -> 33877 from the 1130z-lane bridged 12166 kit
  state (kit lineage 6526 -> 12166 -> 33877; the 12166 kit was
  re-bridged from main and 179/179 git blob SHA byte-exact
  verified in the 1130z session, then completed 63/63 at
  8343496c). Inverse roundtrip verified this session: all 6
  renamed scripts reverse-sed to byte-exact git blob SHA1 of the
  published 12166 kit scripts; 0 residual 12166 tokens; engine
  pins unchanged: jsreplay sha256 845856175d... /
  third_impl 08ea958ff5... / k18.csv ece22830fce... (rewritten
  by the START bracket from the pinned contents) / keys-33877
  65a96c34...
- k18cal START bracket PASS 12:50:15Z (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes, walls 15s/15s; third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean;
  k18cal-start-1250z.log). This is a fresh from-scratch rerun on
  a reset environment; every pinned value reproduces the 1230z
  session's bracket exactly (determinism cross-check across
  environment resets).
- Fixed audit at stake: 0 done keys, PASS=0 FAIL=0 (clean
  cold-start state; audit-start-33877.log).
- Runner: parallel_slice_33877.sh r1, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached; 547210 + 901467
  cold first (dual keys priority 492 and 493). Host load: this
  1250z session's host is otherwise idle (the 12166 battery is
  complete and the 14711 battery runs on the 1100z lane's own
  host), so this battery's 2 node processes are the only load
  here (within the ~4-parallel lane guideline).
- 33877 measurement ownership: 1250z lane; a foreign publish on
  this battery triggers yield. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right.
