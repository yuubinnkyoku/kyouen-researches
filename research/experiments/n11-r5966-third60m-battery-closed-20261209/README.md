# n11 r5966 third-60M battery CLOSED kit (class 14170, 178th lane)

r5966 was 14170's newest two-impl-open row: gate LOSS(2) @27,783,895
@30M (4/4 node-exact, r5966.done "2 27783895 30000000") but the
pinned third_impl.js hit runlimit:cap at both 15M (visited 7,586,913)
and 30M (visited 15,147,662), recorded "0 30000001 30000000 indef".

This battery re-ran the pinned third_impl.js pair (A/B independent
fresh runs) at the 60M cap. RESULT: **third LOSS(2) @33,050,533 @60M,
A/B node-identical on fields 1-8,10- (walls 332.41/394.99), clean,
quads=95670** -- the two-impl closure matches the gate verdict
(third/gate node ratio 1.1896, inside the family band 1.18-1.21).
Prereg prediction (8d70d221, pushed 12:42:14Z, BEFORE the gen-2
relaunch START 12:43:18Z): LOSS(2) decisive at 60M -- CONFIRMED
exactly. Family record now 10/10 (r1016/r5919/r5931/r5952/r5796/
r1399/r1449/r5964/r5965/r5966 all resolved decisively at 60M).

## Generation history (honestly disclosed)

- gen-1: START 12:22:41Z pid 3428 (staging session, deadline
  1796834700) -- died in the ~12:22-12:24Z env teardown with ZERO
  raws, before publishing any prereg. Disclosed in the reclaim claim
  (research/log/2026-12-09-n11-lane-reclaim-14165-14170-r5966battery-1245z.md)
  and in the prereg README
  (research/experiments/n11-r5966-third60m-battery-20261209/).
- gen-2: START 12:43:18Z pid 560 (reclaim-session relaunch, deadline
  1796826600, NO nice per the 1-core cgroup lesson b5f22cac) -- the
  complete run: A done 12:48:51, B done 12:55:28, pair node-identical,
  ALL_COMPLETE 12:55:32. Exactly 1 "A done" and 1 "B done" line (gen-1
  produced none).

## Kit contents

- scripts/third60m_r5966.sh: the battery driver (byte-identical to
  the mount original, git blob 4dc302d040ca0f9a4327ee9e90dfdef0f215cd2d,
  published pre-completion in the prereg commit 8d70d221).
- scripts/third_impl.js: the pinned engine (fleet sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998).
- input/r5966.input.csv: the row input (key 1152921504606847008:
  68753031170, legal 97, stones 5).
- output/r5966.third.{A,B}.60000000 (+ .err): the primary 60M raws.
- output/third60m.log: 2-generation battery log (both START lines).
- output/verify-output.txt, verify-output-run2.txt: verify-r5966-60m.py
  runs 1 and 2 (byte-identical, VERIFY_R5966_OK=17 BAD=0).
- verify-r5966-60m.py: independent verifier V1-V7 (published BEFORE
  completion, commit 37950a1e; pre-completion test run 10 OK / 5
  correct not-yet signals).
- MANIFEST-sha256: 10 file pins, all byte-exact.

Verdicts are NOT consumed; the row remains adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's. Nodes are df-pn ledger
bookkeeping. 11x11 empty board UNKNOWN.
