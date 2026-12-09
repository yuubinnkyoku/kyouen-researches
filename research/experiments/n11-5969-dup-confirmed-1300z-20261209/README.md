# n11 r5969==r2779 dup closure CONFIRMED (14170 final row, machine check)

The 14170 lane's FINAL queue row r5969 (key
1152921504606847008:70437463654402, legal 100, class 14170) is the
pinned dup partner of r2779 (class 14171 lane, 218th host). The
14165/14170 dup ledger (bdeabaff) listed r5969==r2779 as PENDING;
this kit closes it.

The published third-party verifier verify_dup_closure2.sh (62d8760f,
byte-identical copy, git blob f64058011c2d5d88ab4fb8100bfb54909fb39438)
was run AFTER the 14170 driver reached r5969 (gate 12:53:09Z, third
12:55:58Z, LANE14170_DONE 12:55:58Z).

RESULT: **VERIFY_DUPCLOSURE2_OK=24 BAD=0, 2 runs byte-identical**.
Machine-confirmed: worklist rows identical (s5_index 483963, same
key/legal), input csv sha256 equal, engine pins equal (fleet
08ea958f...), gate "2 7147849 15000000" byte-equal across lanes
(4/4 node-exact both sides), third "2 8417208 15000000
pair-identical" byte-equal across lanes, third A/B node-identical
within each lane AND cross-lane (A==A, B==B on fields 1-8,10-15),
lane log lines match, pp .err files empty. WIN/LOSS conflicts: 0.
Node-exact violations: 0.

This was the LAST pinned dup obligation of the 14170 lane. The
consolidated ledger (bdeabaff) PENDING set now reduces to the 14165
side only: r5850==r5906, r5851==r2775, r5853==r5964 (reverse
reproduction, check-r5853-dup f181dcc5).

Verdicts are NOT consumed; rows remain adoption-pending scratch.
11x11 empty board UNKNOWN.
