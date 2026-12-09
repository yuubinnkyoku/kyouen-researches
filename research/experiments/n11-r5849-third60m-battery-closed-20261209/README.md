# n11 r5849 third-60M battery CLOSED kit (class 14165, 176th lane)

r5849 was 14165's last two-impl-open row without an external closure: gate
LOSS(2) @24,957,756 @30M (4/4 node-exact, r5849.done "2 24957756 30000000")
but the pinned third_impl.js hit runlimit:cap at both 15M (visited
7,660,634) and 30M (visited 15,082,506), recorded
"0 30000001 30000000 indef". The key 1152921504606847008:33619970 is
UNIQUE in the pinned worklist (sha 202992f5...): no dup partner, so this
battery was the only closure route for the row.

This battery re-ran the pinned third_impl.js pair (A/B independent fresh
runs) at the 60M cap. RESULT: **third LOSS(2) @30,097,444 @60M, A/B
node-identical on fields 1-8,10- (walls 210.00/212.06), clean,
quads=95670** -- the two-impl closure matches the gate verdict
(third/gate node ratio 1.2059, inside the family band 1.18-1.21).

Prereg prediction (644ecb83, pushed 13:43:27Z, BEFORE the START
13:45:15Z): LOSS(2) decisive at 60M, expected decisive point ~29.5-30.3M
nodes -- CONFIRMED exactly (30,097,444). Family record now 12/12
(r1016/r5919/r5931/r5952/r5796/r1399/r1449/r5964/r5965/r5966/r5849/r5853:
every 30M-signature row resolved decisively at 60M).

With this kit and the r5853 kit, class 14165 reaches full 58/58 two-impl
closure evidence (54 in-lane CLOSED + 4 external batteries: r5796, r5840,
r5849, r5853).

## Generation history (honestly disclosed)

- Exactly ONE START generation (clean single generation, r5840 precedent
  4737b735/3471b4b1): 2026-12-09 13:45:15Z pid 737, deadline 1796830200,
  NO nice (1-core cgroup lesson b5f22cac). A done 13:48:46 (wall 210.00),
  B done 13:52:21 (wall 212.06), pair node-identical, ALL_COMPLETE
  13:52:22. No earlier generation ever wrote a raw (the battery was
  staged and launched once, strictly after the prereg push).

## Kit contents

- scripts/third60m_r5849.sh: the battery driver (byte-identical to the
  mount original, published pre-launch in the prereg commit 644ecb83).
- scripts/third_impl.js: the pinned engine (fleet sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998).
- input/r5849.input.csv: the row input (key 1152921504606847008:33619970,
  legal 99, stones 5).
- output/r5849.third.{A,B}.60000000 (+ .err): the primary 60M raws.
- output/third60m.log: single-generation battery log.
- output/verify-output.txt, verify-output-run2.txt: verify-r5849-60m.py
  runs 1 and 2 (byte-identical, VERIFY_R5849_OK=16 BAD=0).
- verify-r5849-60m.py: independent verifier V1-V7 (published BEFORE
  completion in the prereg commit 644ecb83; third-party bash verifier
  edition 341c9174, 13:40:33Z, also predates the launch).
- MANIFEST-sha256: 10 file pins, all byte-exact.

Verdicts are NOT consumed; the row remains adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's. Nodes are df-pn ledger
bookkeeping. 11x11 empty board UNKNOWN.
