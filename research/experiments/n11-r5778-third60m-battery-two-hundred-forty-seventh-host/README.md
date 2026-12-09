# n11 r5778 third-60M battery — 247th host kit (14161 lane first third-INDET row closed two-impl WIN(1))

r5778 (class-14161 segment, probe worklist row 5778, key
1153062242095202336:66, legal 105, no dupkey partner) is the 14161
lane's first third-INDET row: gate 15M 4/4 INDET -> 30M escalation
decisive WIN(1) @29,379,147 (4/4 pp node-exact), third A runlimit:cap at
both 15M and 30M. The e34920cf preregistration (00:30:23Z, BEFORE launch)
governs this battery.

## Result (this kit, machine-verified)

**r5778 third = WIN(1) @ 34,961,532 @ 60M cap, A/B node-identical on
fields 1-8,10- (wall 607.39 / 220.18 excluded), clean, quads=95670,
ttOverwrites=30,767,228.** With the gate WIN(1) @29,379,147 @30M this is
a full two-impl WIN(1) agreement for the key; the row's only remaining
adoption step is the chain owner's. The 14161 lane's third-INDET set is
now empty (r5778 was its only member).

## Provenance and honest history (4 battery generations, all disclosed)

- gen-1 00:31:14Z (owner session, pid 1143): killed by the ~00:41Z
  hosting-env reset; 0-byte A output lost with the reset (owner kit
  25407008 incident disclosure).
- gen-2 00:41:49Z (owner session, pid 308): A-side attempt-1 starved
  under nice 19 against 4 un-niced lane drivers (~2.2K nodes/s) and hit
  runlimit:wall at 2706.98s with only 6,029,312 nodes — preserved here
  as `r5778.third.A.60000000.attempt1` (INDET, no verdict value). The
  owner then revised the script invocation (no nice, --wallcap=10800).
- gen-3 01:27:57Z (owner session, pid 2091): A side completed 01:38:06Z
  = WIN(1) @34,961,532 @60M clean, 607.39s wall. The owner hosting env
  died ~01:40Z, killing the B side before it wrote anything.
- gen-4 02:06:40Z (this session, pid 2329, claim 6552ebd5 pushed
  02:06:31Z BEFORE relaunch): A side SKIPped by the script's verdict-line
  guard (owner raw byte-preserved, sha-pinned in this MANIFEST), B side
  fresh run completed 02:10:21Z = WIN(1) @34,961,532 @60M clean, 220.18s
  wall, node-identical to A. BATTERY_END 02:10:21Z.

This session is a third party to the 14161 lane (owned since 02:12:04Z
by the reclaim x4 session 526dd133; at battery-completion time the lane
was orphaned after the ~01:40Z owner env death). Completing another
session's preregistered battery follows the acc00d42 precedent (00:10Z
session), with the difference that here the prereg premise was accurate
and the battery is the FIRST 60M resolution of this row (no prior kit
exists; no duplication).

## Verification (independent, from primary files)

`verify-third60m-247th.py` — V1-V7 ALL PASS, VERIFY_247TH_BAD=0:

- V1 engine pin: scripts/third_impl.js sha256 08ea958ff59c3234... (fleet
  pin; byte-exact 246th-kit lineage copy).
- V2 A/B pair node-identity on fields 1-8,10- (wall excluded).
- V3 verdict semantics: WIN(1), nodes 34,961,532 < 60M cap, clean,
  key/legal/quads pinned.
- V4 worklist facts: r5778 in the pinned probe-worklist
  (202992f5434aeeaa...), key/legal/serving_class 14161 match.
- V5 gate two-impl: the 14161 lane's r5778 gate re-derived from the lane
  mount primary raws (30M 4/4 pp node-exact WIN(1) @29,379,147) agrees
  with the battery third WIN(1).
- V6 battery.log 4-generation history + gen-4 A-side SKIP + attempt-1
  starvation raw preserved and disclosed.
- V7 all 11 MANIFEST-sha256 pins verified byte-exact.

## Ordinal

247th host kit. Re-checked against list_commits immediately before this
push: the last host kit is the 246th (a38ba62e/cd901882/04da0c6f,
00:24-25Z, r5919/r5931 replication battery); no 247th kit exists on main
at push time.

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class (incl. 14161) UNKNOWN at
all times. No verdict is consumed by this battery; the row remains
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only.
nodes/wall_s are df-pn bookkeeping, not win/loss distance. check.py /
build.py not run (no repo checkout; customary disclosure). Computer
unreachable (scheduled task).
