# n11 r5853 third-60M battery CLOSED kit (class 14165, 176th lane)

r5853 was 14165's other two-impl-open row with an external-battery
obligation: gate LOSS(2) @28,217,209 @30M (4/4 node-exact, r5853.done
"2 28217209 30000000"; byte-exact reproduction of r5964's gate,
machine-confirmed VERIFY_DUPCLOSURE5_OK=33 BAD=0, e05420c4) but the
pinned third_impl.js hit runlimit:cap at both 15M (visited 7,536,422)
and 30M (visited 14,942,236), recorded "0 30000001 30000000 indef". The
key 1152921504606847008:68719542274 is the r5964==r5853 DUP key (the
key's only two worklist rows: r5853 14165 + r5964 14170; pinned worklist
sha 202992f5...); the input CSV is byte-identical to r5964's.

This battery re-ran the pinned third_impl.js pair (A/B independent fresh
runs) at the 60M cap. RESULT: **third LOSS(2) @33,381,208 @60M, A/B
node-identical on fields 1-8,10- (walls 230.00/210.51), clean,
quads=95670** -- matching BOTH the r5853 gate per the two-impl rule
(third/gate node ratio 1.1830, inside the family band 1.18-1.21) AND
r5964's third-60M battery raws (5228ca2f: LOSS(2) @33,381,208 @60M A/B
node-identical on this same key; cross-battery node-identity on fields
1,3-8,10-, row label field 2 and wall field 9 excluded). This is the
DIRECT (non-dup-transfer) two-impl closure for r5853, superseding the
dup-transfer argument.

Prereg prediction (644ecb83, pushed 13:43:27Z, BEFORE the START
13:45:15Z): LOSS(2) @33,381,208 exactly (r5964 battery parity) --
CONFIRMED byte-exact. Family record now 12/12 (r1016/r5919/r5931/
r5952/r5796/r1399/r1449/r5964/r5965/r5966/r5849/r5853: every
30M-signature row resolved decisively at 60M).

With this kit and the r5849 kit, class 14165 reaches full 58/58 two-impl
closure evidence (54 in-lane CLOSED + 4 external batteries: r5796,
r5840, r5849, r5853).

## Generation history (honestly disclosed)

- Exactly ONE START generation (clean single generation, r5840 precedent
  4737b735/3471b4b1): 2026-12-09 13:45:15Z pid 738, deadline 1796830200,
  NO nice (1-core cgroup lesson b5f22cac). A done 13:49:06 (wall 230.00),
  B done 13:52:37 (wall 210.51), pair node-identical, ALL_COMPLETE
  13:52:38. No earlier generation ever wrote a raw (the battery was
  staged and launched once, strictly after the prereg push).

## Kit contents

- scripts/third60m_r5853.sh: the battery driver (byte-identical to the
  mount original, published pre-launch in the prereg commit 644ecb83).
- scripts/third_impl.js: the pinned engine (fleet sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998).
- input/r5853.input.csv: the row input (key 1152921504606847008:
  68719542274, legal 104, stones 5; byte-identical to r5964's).
- output/r5853.third.{A,B}.60000000 (+ .err): the primary 60M raws.
- output/third60m.log: single-generation battery log.
- output/verify-output.txt, verify-output-run2.txt: verify-r5853-60m.py
  runs 1 and 2 (byte-identical, VERIFY_R5853_OK=19 BAD=0).
- verify-r5853-60m.py: independent verifier V1-V7 incl. cross-battery
  node-identity checks V5x (published BEFORE completion in the prereg
  commit 644ecb83; third-party bash verifier edition 341c9174,
  13:40:33Z, also predates the launch).
- MANIFEST-sha256: 10 file pins, all byte-exact.

Note on the prereg README prose: third A @15M field8 was 7,536,422; the
prereg README (644ecb83) wrote 7,536,424 (two-digit transcription slip,
corrected by the third-party ERRATUM bb05cd5b; zero impact on machine
verification, which reads raws).

Verdicts are NOT consumed; the row remains adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's. Nodes are df-pn ledger
bookkeeping. 11x11 empty board UNKNOWN.
