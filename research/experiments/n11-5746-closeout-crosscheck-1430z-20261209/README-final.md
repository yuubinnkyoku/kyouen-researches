# n11 5746 closeout cross-check FINAL (completion edition): CLOSEOUT5746_OK=574 BAD=0, x2 byte-identical; 58/58 rows CLOSED, two-impl 58/58, all pinned dup predictions HIT

Final edition of the pinned second-implementation cross-check
(verify_closeout_5746.sh, published pre-completion in this kit,
d4097ba8; script-first policy). Ran to completion after
LANE5746_DONE 15:42:28Z Dec-9 (58/58 rows) by the ~14:00Z
long-lane closeout session (closeout preverify kit:
n11-5746-closeout-preverify-1550z-20261209, 191 OK / 0 BAD).

- Executed script: byte-exact with the published git blob
  d6fc50db64326887a3b235b8c45f113691e9a2f4 (transcription verified
  by blob SHA-1 comparison BEFORE any run; two hand-transcription
  deviations were caught and fixed by that comparison, none executed).
- Completion runs: CLOSEOUT5746_OK=574 BAD=0, twice, byte-identical
  (output/closeout5746-final-run1.txt / -run2.txt; the mid-lane
  edition's 262 OK / BAD=0 runs remain in output/closeout5746-run*.txt).
- Results: 58/58 rows CLOSED (gate 14 WIN(1) / 44 LOSS(2) / 0 INDET;
  third 14 WIN(1) / 44 LOSS(2) / 0 INDET; two-impl agreement 58/58;
  0 pending). All pinned dup predictions HIT: r5442==r487 LOSS(2),
  r5443==r491 WIN(1), r5445==r384 WIN(1); pinned primaries
  r5390/r5391/r5412 byte-exact; r5414 third pin confirmed
  (LOSS(2) @13,469,200 pair-identical @15M).
- Lane completion spans three driver generations, all disclosed
  (sibling claim 84402257 + launch 14:09:10Z; duplicate claim
  66a0dd78 + launch ~14:11:04Z, race disclosed in 404ab828; env
  reset ~15:00Z, gen-3 relaunch 15:06Z, DONE 15:42:28Z). Details and
  the sync-race log-loss disclosure: closeout preverify kit README.

Epistemic state: 11x11 empty board UNKNOWN; class 5746 UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication chain-owner only. nodes are df-pn bookkeeping, not
win/loss distance. check.py / build.py not run (no repo checkout;
standing disclosure). User's computer unreachable (scheduled task).
