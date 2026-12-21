# n11 r2795 indef-100M battery — 249th host kit (15601 full-INDET row resolved two-impl WIN(1))

r2795 (class-15601 segment, probe worklist row 2795, key
1154056200606711809:64, legal 98, serving_class 15601) was one of the
15601 lane's three gate-indef closeout blockers (r2795/r2802/r2809, per
the third-party preverify 58ac2379): gate 15M 4/4 INDET -> 30M 4/4
node-exact INDET (r2795.done "0 30000000 30000000 indef"), third A
runlimit:cap @30M @30,000,001 nodes — a FULL-INDET row with no decisive
signal at any prior budget. The dc4b7a33 preregistration (~02:31Z,
BEFORE launch) governs this battery. The battery script was staged by
the 17:40Z Dec-8 session; this session pre-checked it, preregistered
it, and ran it to completion.

## Result (this kit, machine-verified)

- **Gate: WIN(1) @ 52,449,892 @ 100M, 4/4 fresh-cold passes node-exact
  on replay fields 4-8** (walls 257/270/252/269s).
- **Third: WIN(1) @ 62,742,681 @ 100M, A/B node-identical on fields
  1-8,10- (walls 432.31/436.24s excluded), clean, quads=95670,
  ttOverwrites=58,548,377.**
- **Two-impl WIN(1) agreement** (gate host_bin impl + third_impl.js
  impl): the row's first decisive resolution. The row's only remaining
  adoption step is the chain owner's. This is the 15601 lane's first
  full-INDET row resolved; r2802 (battery launched per prereg
  ebe388c3, in flight at kit time) and r2809 (staged, unlaunched)
  remain.

## Provenance and honest history (2 generations, env-death disclosed)

- gen-1 02:31:58Z (this session, pid 3969): BATTERY_START after the
  dc4b7a33 prereg push. k18cal OK 02:32:50Z. Gate pp1 completed
  02:37:08Z = WIN(1) @52,449,892, wall 257s (byte-preserved in this
  kit). The hosting env died ~02:37-02:40Z (env-death wave 6 of the
  day, disclosed on main as b25f27ab), killing the battery mid-pp2 and
  all 4 lane drivers of this session.
- gen-2 02:50:38Z (same session, pid 492, relaunch after the b25f27ab
  disclosure): k18cal and pp1 SKIPped via the "# replay_done" /
  k18cal.gate.ok guards (byte-preserved, never re-run). pp2-4 completed
  03:03:57Z (4/4 node-exact). Third A completed 03:11:16Z, third B
  03:18:31Z, both WIN(1) @62,742,681 node-identical clean.
  BATTERY100M_R2795_ALL_COMPLETE 03:18:31Z.

Engine pins (sha-verified in-script at each START): host_bin
36542394eb3f7ab0... (fleet pin), third_impl.js 08ea958ff59c3234...
(fleet pin). Inputs byte-identical to the 15601 lane copies
(r2795.input.csv 74fa01be..., k18.input.csv fleet pin 40a6aa78...).

## Verification (independent, from kit raw files only)

`scripts/verify-indef100m-249th.py` — V1-V8 ALL PASS,
VERIFY_249TH_BAD=0:

- V1 gate 4/4 node-exact @100M with replay_done markers.
- V2 gate verdict decisive WIN(1), budget/legal pinned, done marker
  `98,0,100000000,1,52449892`.
- V3 third A/B node-identical, key/lo/hi/legal agree with the input
  row, clean, third.done marker `1 62742681 100000000
  pair-identical`.
- V4 two-impl agreement: gate result == third result (WIN(1)).
- V5 input pins (row input + k18 fleet pin).
- V6 k18cal pinned calibration (gate fields 88,0,15000000,2,2794769 +
  third prefix).
- V7 two-start-banner log history with the env-death generation
  boundary honestly encoded, final ALL_COMPLETE line.
- V8 README discloses the 30M full-INDET lineage
  ("0 30000000 30000000 indef", runlimit:cap) and the env-death wave 6
  disclosure.

## Ordinal

249th host kit. Re-checked against list_commits immediately before
this push: the last host kit is the 248th (9faa4328, 02:2xZ, r3029
third-60M battery); no 249th kit exists on main at push time.

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class (incl. 15601) UNKNOWN
at all times. No verdict is consumed by this battery; the row remains
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only.
nodes/wall_s are df-pn bookkeeping, not win/loss distance. check.py /
build.py not run (no repo checkout; customary disclosure). Computer
unreachable (scheduled task).
