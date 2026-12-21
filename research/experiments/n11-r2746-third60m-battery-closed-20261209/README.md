# n11 r2746 third-60M battery CLOSED (kit): LOSS(2) @33,906,560 @60M A/B node-identical, agreeing with the 14171 lane gate LOSS(2) @28,655,829 @30M

Post-run publication of the preregistered r2746 third-60M battery
(prereg commit 49ce0d8a, pushed 2026-12-08T22:40:38Z, BEFORE the
battery start 22:40:50Z). The battery ran start-to-end in a single
generation 2026-12-08 22:40:50-22:44:04Z under the session that
published the prereg; the closing session (2026-12-09 ~08:3xZ) found
the completed battery unpublished on the knowledge mount while
preverifying the 14171 lane closeout (the 14171 closeout preverify
honestly records r2746's in-lane third as INDET @30M; this kit is the
external battery closure that completes r2746's two-impl status).
All 4 third-INDET rows of the 14171 lane now have published external
closures: r2746 (this kit), r2770 (indef-100M battery 302e4d70),
r2773 (250th kit), r2774 (third-60M battery kit 51fd8f71).

## Result

- third A: LOSS(2) @33,906,560 @60M cap, clean, wall 96.92s
- third B: LOSS(2) @33,906,560 @60M cap, clean, wall 95.85s
- A/B node-identical on fields 1-8,10- (wall excluded)
- key 1152921504607109152:70368744177666, legal 93, stones 5,
  quads=95670, ttOverwrites=29,712,256, memoPower=22
- two-impl agreement: 14171 lane gate r2746 LOSS(2) @28,655,829 @30M
  (4/4 pp node-exact re-derived from the lane mount) == battery third
- in-lane third escalation history (lane mount): 15M runlimit:cap
  @15,000,001 (wall 99.69), 30M runlimit:cap @30,000,001 (wall
  192.50) - both INDET, no verdict value; the 60M battery is decisive
- no dupkey partner anywhere in the pinned worklist (key unique)

## Verification

verify-third60m-r2746.py V1-V7, from primary files only (kit copies
+ knowledge-mount lane raws; no kit-generated summary trusted):
engine pin (third_impl.js 08ea958ff59c3234, fleet pin), A/B pair
node-identity, verdict semantics, worklist facts + dupkey scan, gate
two-impl re-derivation, battery.log single-generation history with
prereg-before-launch ordering, MANIFEST pins. Two runs byte-identical
(see output/verify-output.txt, output/verify-output-run2.txt).

## Files

- input/r2746.input.csv: the battery's target row record
- output/: battery.log (third60m.log), A/B raws + .err (stderr is the
  node UNDICI experimental-warning only, no errors)
- scripts/: third60m_r2746.sh (the battery script as run; embeds the
  target and the resume-safety guard), third_impl.js (pinned engine)
- MANIFEST-sha256: pins every kit file

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class UNKNOWN at all
times. No verdict is consumed; every row remains adoption-pending
scratch; WIN/LOSS adjudication belongs to the chain owner. nodes
figures are df-pn bookkeeping, not win/loss distance. check.py /
build.py not run (no repo checkout on this host; standing
disclosure). User's computer unreachable (scheduled task run).
