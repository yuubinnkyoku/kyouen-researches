# n11 r5931 third-60M battery CLOSED kit (2026-12-09)

Two-impl closure of worklist row **r5931** (key
1152921504606851104:68719476738, legal 104, serving class 14170,
worklist probe_order 442274):

- gate: **WIN(1) @26,656,768 @30M** (14170 lane, 4/4 pp node-exact,
  re-derived from primary raws by this kit's V5)
- third: **WIN(1) @31,921,560 @60M**, A/B pair node-identical on
  fields 1-8,10- (walls 478.89s / gen-2 wall excluded), status clean
- third/gate node ratio 1.197 (family-consistent: r5796 1.193,
  r1016 1.19, r2774 1.179, r2746 1.18)

r5931 was one of the 14170 lane's third-INDET rows (machine-flagged
by preverify_14170.py; gate-decided WIN(1) @30M with third A
runlimit:cap at both 15M (@7,556,348 nodes) and 30M (@15,069,742
nodes)); this battery is the first 60M attempt and it resolved
decisively. r5931 is the second WIN(1)-gate third-60M battery in
the recorded family (r5796 earlier the same day was the first; all
prior precedents r1016/r5919/r5778/r3029/r2773/r2746/r2774 were
LOSS(2) gates); the prereg's WIN(1) prediction held, giving two-impl
agreement. No dupkey partner exists for the key in the pinned
probe-worklist (202992f5434aeeaa...), so no other row's measurement
could have resolved it.

## Provenance

- Prereg (BEFORE launch): `50e3bdec`, pushed 2026-12-09T09:08:16Z
  (research/log/2026-12-09-n11-r5931-r5952-third60m-prereg-0920z.md,
  covering r5931+r5952 jointly). The commit timestamp is the primary
  record and precedes BATTERY_START (09:08:25Z) by 9 seconds.
- Battery: TWO generations, fully disclosed. Generation 1 ran
  09:08:25Z until an execution-environment reset at ~09:27Z killed
  the in-flight B run; its A side completed (09:16:26Z, WIN(1)
  @31,921,560, raw surviving byte-exact) but its battery.log was
  lost in the reset. Generation 2 (09:28:39Z relaunch, resume-safe)
  SKIPped the A side and ran B fresh to completion. The kit's
  battery.log carries an explicit RECONSTRUCTED banner: the gen-1
  lines are reproduced from the session record (timestamps and
  verdict lines exact, pid not recoverable), the gen-2 lines are
  live. Engine fleet pin 08ea958ff59c3234 (sha-verified at both
  starts), NO nice, --wallcap=10800, all outputs on the knowledge
  mount (`_r5931-third60m-battery/`). The lane driver's own r5931
  outputs were NOT modified.
- Kit: assembled ~09:4xZ by the same session from the knowledge-mount
  primary files; `verify-third60m-r5931.py` (V1-V7) run twice with
  byte-identical output (output/verify-output.txt,
  output/verify-output-run2.txt, unpinned per the 250th-kit
  convention). MANIFEST-sha256 pins the 9 primary files.

## Verification (verify-third60m-r5931.py, exit 0 iff BAD == 0)

V1 engine pin; V2 A/B pair node-identity (fields 1-8,10-); V3 verdict
semantics (WIN(1), nodes < 60M cap, clean, pinned key/legal/quads);
V4 worklist facts (serving class 14170, key unique, kit input csv
agreement); V5 gate two-impl agreement re-derived from the 14170 lane
mount (4/4 pp node-exact at 30M) + escalation raws 15M/30M
runlimit:cap INDET; V6 battery.log two-generation history with
reconstruction disclosure and prereg-before-launch ordering
(09:08:16Z < 09:08:25Z, gen-1 timestamp from the session record);
V7 MANIFEST pins byte-exact.

## Epistemic state

Standard 11x11 empty board, 19 roots, two-stone root {60,27},
third-move {100,108}, S2, and all closure classes (14170 included)
remain UNKNOWN at all times; verdicts not consumed; this row remains
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only;
nodes/wall_s are df-pn bookkeeping, not game outcomes or distances;
check.py / build.py not run (no repo checkout, customary disclosure);
computer unreachable (scheduled-task run).
