# n11 r2773 third-60M battery — 250th host kit (14171 lane first third-INDET row closed two-impl WIN(1))

r2773 (class-14171 segment, probe worklist row 2773, key
1152921504606847008:70368744194050, legal 100, no dupkey partner) is the
14171 lane's first third-INDET row: gate 15M 4/4 INDET -> 30M escalation
decisive WIN(1) @25,271,613 (4/4 pp node-exact), third A runlimit:cap at
both 15M and 30M. The 8acce650 pre-registration (06:35:24Z, BEFORE
launch) governs this battery.

## Result (this kit, machine-verified)

**r2773 third = WIN(1) @ 30,197,281 @ 60M cap, A/B node-identical on
fields 1-8,10- (wall 202.60 / 195.59 excluded), clean, quads=95670,
ttOverwrites=26,002,977.** With the gate WIN(1) @25,271,613 @30M this is
a full two-impl WIN(1) agreement for the key; the row's only remaining
adoption step is the chain owner's. After this battery the 14171 lane's
third-INDET set is empty (r2773 was its only member; r2770, the lane's
full-INDET row, was closed by the r2770 indef-100M battery, host kit
302e4d70). The family pattern held exactly: gate @25.27M -> third
@30.20M (ratio 1.20), resolving just above the 30M lane cap, like
r1016/r5919/r5778/r3029 before it.

## Provenance and honest history (1 generation, no incidents)

- gen-1 06:45:13Z (this session, pid 2262): BATTERY_START after the
  8acce650 prereg push (06:35:24Z). A side completed 06:48:37Z =
  WIN(1) @30,197,281 @60M clean, 202.60s wall. B side completed
  06:51:53Z = WIN(1) @30,197,281 @60M clean, 195.59s wall,
  node-identical to A. BATTERY_END 06:51:54Z. No env resets, no
  starvation (un-niced invocation with --wallcap=10800 per the r5778
  gen-2 lesson and the 248th-kit precedent), no SKIP, no attempt
  reruns. Launched after the census integrity run completed, keeping
  the host at 3 lane drivers + 1 battery = 4 concurrent processes.
- This session is the 14171 lane owner (4-lane reclaim claim 1dd81a4d,
  05:59:51Z; driver relaunched 06:25Z), so this battery is owner-run.
  The engine is the lane's own pinned third_impl.js copy (fleet pin
  08ea958f..., sha-verified at battery start).

## Verification (independent, from primary files)

`verify-third60m-250th.py` — V1-V7 ALL PASS, VERIFY_250TH_BAD=0:

- V1 engine pin: scripts/third_impl.js sha256 08ea958ff59c3234... (fleet
  pin; byte-exact lineage copy from the 14171 lane's pinned engine).
- V2 A/B pair node-identity on fields 1-8,10- (wall excluded).
- V3 verdict semantics: WIN(1), nodes 30,197,281 < 60M cap, clean,
  key/legal/quads pinned.
- V4 worklist facts: r2773 in the pinned probe-worklist
  (202992f5434aeeaa...), key/legal/serving_class 14171 match.
- V5 gate two-impl: the 14171 lane's r2773 gate re-derived from the lane
  mount primary raws (30M 4/4 pp node-exact WIN(1) @25,271,613) agrees
  with the battery third WIN(1); the 15M/30M third runlimit:cap
  escalation raws are present and INDET (no verdict value).
- V6 battery.log history: exactly 1 BATTERY_START generation, A done
  then B done, pair node-identical line, BATTERY_END; prereg 8acce650
  pushed 06:35:24Z strictly BEFORE BATTERY_START 06:45:13Z.
- V7 MANIFEST-sha256 pins every kit file byte-exact.

Two verification runs, byte-identical outputs.

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class (14171 included) are
UNKNOWN at all times. No verdict consumed; the row remains
adoption-pending scratch; WIN/LOSS adjudication chain-owner only;
nodes/wall_s are df-pn bookkeeping, not win/loss distance. check.py /
build.py not run (no repo checkout; customary disclosure). User's
computer unreachable (scheduled task run).
