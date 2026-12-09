# n11 r3029 third-60M battery — 248th host kit (34197 lane second third-INDET row closed two-impl WIN(1))

r3029 (class-34197 segment, probe worklist row 3029, key
1170935904190070785:67108864, legal 91, no dupkey partner) is the 34197
lane's second third-INDET row: gate 30M decisive WIN(1) @29,892,243
(4/4 pp node-exact), third A runlimit:cap at both 15M (@15,000,001) and
30M (@30,000,001). The a9b347c2 preregistration (02:15:35Z, BEFORE
launch) governs this battery.

## Result (this kit, machine-verified)

**r3029 third = WIN(1) @ 35,618,404 @ 60M cap, A/B node-identical on
fields 1-8,10- (wall 228.13 / 236.71 excluded), clean, quads=95670,
ttOverwrites=31,424,100.** With the gate WIN(1) @29,892,243 @30M this is
a full two-impl WIN(1) agreement for the key; the row's only remaining
adoption step is the chain owner's. After this battery the 34197 lane's
unresolved set is r3024 only (full-INDET: gate+third runlimit @30M;
a parallel session preregistered its 100M battery as 31423a99 at
02:25:31Z — no overlap with this kit).

## Provenance and honest history (1 generation, no incidents)

- gen-1 02:15:41Z (this session, pid 2916): BATTERY_START after the
  a9b347c2 prereg push (02:15:35Z). A side completed 02:19:33Z =
  WIN(1) @35,618,404 @60M clean, 228.13s wall. B side completed
  02:23:31Z = WIN(1) @35,618,404 @60M clean, 236.71s wall,
  node-identical to A. BATTERY_END 02:23:32Z. No env resets, no
  starvation (un-niced invocation with --wallcap=10800 per the r5778
  gen-2 lesson), no SKIP, no attempt reruns.

This session is the 34197 lane owner (reclaim bf55f70a, 01:41:41Z), so
this battery is owner-run, not a third-party completion. The engine is
the lane's own pinned third_impl.js copy (fleet pin 08ea958f...,
sha-verified at battery start).

## Verification (independent, from primary files)

`verify-third60m-248th.py` — V1-V7 ALL PASS, VERIFY_248TH_BAD=0:

- V1 engine pin: scripts/third_impl.js sha256 08ea958ff59c3234... (fleet
  pin; byte-exact lineage copy from the 34197 lane's pinned engine).
- V2 A/B pair node-identity on fields 1-8,10- (wall excluded).
- V3 verdict semantics: WIN(1), nodes 35,618,404 < 60M cap, clean,
  key/legal/quads pinned.
- V4 worklist facts: r3029 in the pinned probe-worklist
  (202992f5434aeeaa...), key/legal/serving_class 34197 match.
- V5 gate two-impl: the 34197 lane's r3029 gate re-derived from the lane
  mount primary raws (30M 4/4 pp node-exact WIN(1) @29,892,243) agrees
  with the battery third WIN(1); the 15M/30M third runlimit:cap
  escalation raws are present and INDET (no verdict value).
- V6 battery.log single-generation history: prereg a9b347c2 02:15:35Z
  strictly BEFORE BATTERY_START 02:15:41Z, A done 02:19:33Z, B done
  02:23:31Z, pair node-identical self-check, BATTERY_END.
- V7 all MANIFEST-sha256 pins verified byte-exact.

## Ordinal

248th host kit. Re-checked against list_commits immediately before this
push: the last host kit is the 247th (19b8aa3d, 02:13:13Z, r5778
third-60M battery); no 248th kit exists on main at push time.

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class (incl. 34197) UNKNOWN at
all times. No verdict is consumed by this battery; the row remains
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only.
nodes/wall_s are df-pn bookkeeping, not win/loss distance. check.py /
build.py not run (no repo checkout; customary disclosure). Computer
unreachable (scheduled task).
