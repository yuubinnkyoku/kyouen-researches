# n11 r5796 third-60M battery CLOSED kit (2026-12-09)

Two-impl closure of worklist row **r5796** (key
1297036692682702880:65538, legal 87, serving class 14165, worklist
probe_order 81616):

- gate: **WIN(1) @25,477,263 @30M** (14165 lane, 4/4 pp node-exact,
  re-derived from primary raws by this kit's V5)
- third: **WIN(1) @30,404,725 @60M**, A/B pair node-identical on
  fields 1-8,10- (walls 286.38s / 345.13s excluded), status clean
- third/gate node ratio 1.193 (family-consistent: r1016 1.19,
  r2774 1.179, r2746 1.18)

r5796 was the 14165 lane's only gate-decided/third-INDET row
(machine-flagged by preverify_14165.py S5 at the 31-gate-done
mid-lane snapshot; the lane driver had already passed the row in the
12-08 orphan generation). The in-lane third was runlimit:cap at both
15M (@8,068,134 nodes) and 30M (@16,009,827 nodes); this battery is
the first 60M attempt and it resolved decisively. **r5796 is the
first WIN(1)-gate third-60M battery in the recorded family** (all
prior precedents r1016/r5919/r5778/r3029/r2773/r2746/r2774 were
LOSS(2) gates); the prereg's WIN(1) prediction held, giving two-impl
agreement. No dupkey partner exists for the key in the pinned
probe-worklist (202992f5434aeeaa...), so no other row's measurement
could have resolved it.

## Provenance

- Prereg (BEFORE launch): `e373b101`, pushed 2026-12-09T08:56:11Z
  (research/log/2026-12-09-n11-r5796-third60m-prereg-0900z.md).
  Disclosure: the prereg's session label "~09:10Z" is a forward-looking
  estimate; the commit timestamp is the primary record and precedes
  BATTERY_START (08:56:22Z) by 11 seconds.
- Battery: single generation, 08:56:22Z-09:06:58Z, engine fleet pin
  08ea958ff59c3234 (sha-verified at start), NO nice, --wallcap=10800,
  resume-safe, all outputs on the knowledge mount
  (`_r5796-third60m-battery/`). The lane driver's own r5796 outputs
  were NOT modified.
- Kit: assembled ~09:10Z by the same session from the knowledge-mount
  primary files; `verify-third60m-r5796.py` (V1-V7) run twice with
  byte-identical output (output/verify-output.txt,
  output/verify-output-run2.txt, unpinned per the 250th-kit
  convention). MANIFEST-sha256 pins the 9 primary files.

## Verification (verify-third60m-r5796.py, exit 0 iff BAD == 0)

V1 engine pin; V2 A/B pair node-identity (fields 1-8,10-); V3 verdict
semantics (WIN(1), nodes < 60M cap, clean, pinned key/legal/quads);
V4 worklist facts (serving class 14165, key unique, kit input csv
agreement); V5 gate two-impl agreement re-derived from the 14165 lane
mount (4/4 pp node-exact at 30M) + escalation raws 15M/30M
runlimit:cap INDET; V6 battery.log single-generation history with
prereg-before-launch ordering (08:56:11Z < 08:56:22Z); V7 MANIFEST
pins byte-exact.

## Epistemic state

Standard 11x11 empty board, 19 roots, two-stone root {60,27},
third-move {100,108}, S2, and all closure classes (14165 included)
remain UNKNOWN at all times; verdicts not consumed; this row remains
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only;
nodes/wall_s are df-pn bookkeeping, not game outcomes or distances;
check.py / build.py not run (no repo checkout, customary disclosure);
computer unreachable (scheduled-task run).
