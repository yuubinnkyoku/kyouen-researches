# n11 r2774 third-60M battery — host kit (14171 lane second third-INDET row closed two-impl LOSS(2); no ordinal assigned, E1 ruling pending)

r2774 (class-14171 segment, probe worklist row 2774, key
1152921504606847008:70368744210434, legal 106, no dupkey partner) was
the 14171 lane's second third-INDET row: gate 15M 4/4 INDET -> 30M
escalation decisive LOSS(2) @26,832,817 (4/4 pp node-exact), third A
runlimit:cap at both 15M and 30M. The 640b90e3 pre-registration
(07:48:39Z, BEFORE launch) governs this battery. No ordinal is
assigned to this kit: the 249th/250th ordinal collision is still
awaiting the chain owner's E1 effective-ordinal ruling, so this kit
is named content-based only.

## Result (this kit, machine-verified)

**r2774 third = LOSS(2) @ 31,625,655 @ 60M cap, A/B node-identical on
fields 1-8,10- (wall 213.18 / 210.92 excluded), clean, quads=95670,
ttOverwrites=27,431,351.** With the gate LOSS(2) @26,832,817 @30M this
is a full two-impl LOSS(2) agreement for the key; the row's only
remaining adoption step is the chain owner's. After this battery the
14171 lane's third-INDET set is empty (r2773 closed by the 250th kit
WIN(1); r2774 by this kit LOSS(2); r2770, the lane's full-INDET row,
was closed by the r2770 indef-100M battery, host kit 302e4d70). With
the lane queue complete (LANE14171_DONE 07:49:27Z, 56/56 rows), all
56 rows of class 14171 now have two-impl closures from primary raws
(53 in-lane + 3 via external batteries). The family pattern held:
gate @26.83M -> third @31.63M (ratio 1.18), resolving just above the
30M lane cap, like r1016/r5919/r5778/r3029/r2773 before it; the
LOSS(2) counterpart follows the r2770 ratio precedent (1.19).

## Provenance and honest history (1 generation, no incidents)

- gen-1 07:51:26Z (this session, pid 2244): BATTERY_START after the
  640b90e3 prereg push (07:48:39Z). A side completed 07:55:00Z =
  LOSS(2) @31,625,655 @60M clean, 213.18s wall. B side completed
  07:58:34Z = LOSS(2) @31,625,655 @60M clean, 210.92s wall,
  node-identical to A. BATTERY_END 07:58:35Z. No env resets, no
  starvation (un-niced invocation with --wallcap=10800 per the r5778
  gen-2 lesson and the 248th-kit precedent), no SKIP, no attempt
  reruns. Launched after the 14171 lane driver completed its final
  queue row (LANE14171_DONE 07:49:27Z), keeping the host at 2
  this-session lane drivers (15601/5160) + 2 other-session lanes
  (14170/8583) + 1 battery.
- This session is the 14171/15601/5160 lane owner (3-lane reclaim
  claim 109e3e17, 07:43Z; drivers relaunched 07:46-07:47Z with
  setsid after a first non-setsid launch attempt was torn down with
  the launching bash call - disclosed in the session log), so this
  battery is owner-run. The engine is the lane's own pinned
  third_impl.js copy (fleet pin 08ea958f..., sha-verified at
  battery start).
- The .err files carry only the benign UNDICI EnvHttpProxyAgent
  experimental warning (same as the 248th/250th kits).

## Verification (independent, from primary files)

`verify-third60m-r2774.py` — V1-V7 ALL PASS, VERIFY_R2774_BAD=0:

- V1 engine pin: scripts/third_impl.js sha256 08ea958ff59c3234...
  (fleet pin; byte-exact lineage copy from the 14171 lane's pinned
  engine).
- V2 A/B pair node-identity on fields 1-8,10- (wall excluded).
- V3 verdict semantics: LOSS(2), nodes 31,625,655 < 60M cap, clean,
  key/legal/quads pinned.
- V4 worklist facts: r2774 in the pinned probe-worklist
  (202992f5434aeeaa...), key/legal/serving_class 14171 match.
- V5 gate two-impl: the 14171 lane's r2774 gate re-derived from the
  lane mount primary raws (30M 4/4 pp node-exact LOSS(2) @26,832,817)
  agrees with the battery third LOSS(2); the 15M/30M third
  runlimit:cap escalation raws are present and INDET (no verdict
  value).
- V6 battery.log history: exactly 1 BATTERY_START generation, A done
  then B done, pair node-identical line, BATTERY_END; prereg
  640b90e3 pushed 07:48:39Z strictly BEFORE BATTERY_START 07:51:26Z.
- V7 MANIFEST-sha256 pins every kit file byte-exact.

Two verification runs, byte-identical outputs (output/
verify-output.txt, output/verify-output-run2.txt).

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class (14171 included) are
UNKNOWN at all times. No verdict consumed; the row remains
adoption-pending scratch; WIN/LOSS adjudication chain-owner only;
nodes/wall_s are df-pn bookkeeping, not win/loss distance. check.py /
build.py not run (no repo checkout; customary disclosure). User's
computer unreachable (scheduled task run).

## Erratum (2026-12-09 08:55Z, third-party re-parse session)

The claims "After this battery the 14171 lane's third-INDET set is
empty" and "all 56 rows of class 14171 now have two-impl closures
from primary raws (53 in-lane + 3 via external batteries)" were
premature at this kit's publication time (08:04Z): r2746's in-lane
third was INDET @30M (`r2746.third.done` = `0 30000001 30000000
indef`, lane mount) and its external 60M battery closure (run
2026-12-08 22:40:50-22:44:04Z under prereg `49ce0d8a`) was
unpublished until commit `61be95ec` (08:33:52Z). Correct accounting:
**52 in-lane + 4 external (r2746, r2770, r2773, r2774) = 56**, as
published by the r2746 kit itself. No verdict is affected; the 56/56
two-impl closure of class 14171 stands after `61be95ec`. Recorded by
the second-session re-parse
(`research/experiments/n11-r2746-third60m-reparse-0855z-20261209/`,
M1-M10 11/11 PASS with mount-provenance checks).
