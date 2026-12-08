# 240th host kit: r1019 indef-100M battery (class-25835 gate-indef-30m row)

Row r1019 (probe worklist row 1019, serving_class 25835, key
**1152921504607928320:34359740416**, legal 90) was INDET in the class-25835 lane at both caps: gate 15M
4/4 INDET -> 30M 4/4 node-exact INDET (gate-indef-30m, 2026-12-08
19:30:03Z), third A/B pair INDET at 30M (19:37:32Z). This kit is
the pinned 100M escalation battery that resolves it, following the
r985/r1009 precedent (235th host kit, same protocol).

## Result (raw, two-implementation, independently re-verifiable)

- Gate: 4 fresh-cold passes @100M, replay fields 4-8 node-exact
  **[90,0,100000000,1,32535891]** -> WIN(1) @32,535,891 nodes
  (completed 19:52:54Z).
- Third: A/B pair @100M node-identical on fields 1-8,10- (wall
  seconds 581.11 / 589.57 excluded), both **WIN(1) @39,178,595**
  nodes, clean (completed 20:12:27Z).
- Two-impl agreement: gate WIN(1) == third WIN(1). The row is
  resolved WIN(1) at the 100M cap by both implementations.
- k18 calibration: gate pp1/pp2 [88,0,15000000,2,2794769] equal,
  third prefix third,k18cal,5,88,88,2,3206199,1825665.

## Provenance and integrity

- Pre-registration published BEFORE launch: commit 8163fa85
  (2026-12-08 19:31:43Z), script pinned there
  (scripts/battery100m_r1019.sh, sha256
  ceca081d7959a955abea55a9567151413534a0a6876867c190459c5686d8f90a,
  byte-identical copy in this kit).
- Inputs: input/r1019.input.csv byte-identical to the class-25835
  lane segment copy (sha256
  ec06cd56832d6e5b98066d69e5dbf66e1e7e14f6fadd6d640eeb4e1c38f7bc79);
  input/k18.input.csv byte-identical to the fleet pin (sha256
  40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629).
- Launch: 19:33:34Z (PID 2085, deadline +2h). Incident: the
  hosting session's 19:47Z env reset killed the battery mid
  gate-pp4 (disclosed in the 34912 reclaim log, commit 1875b904);
  the gen-17 relaunch at 19:48:45Z retained the completed pp1-pp3
  (mutually node-exact) and re-ran only pp4 fresh-cold. No
  completed pass was ever re-run; the four published passes are
  four independent fresh-cold runs.
- Independent verification from kit raws only:
  scripts/verify-indef100m-240th.py, ALL PASS,
  VERIFY_240TH_BAD=0 (V1 gate 4/4 node-exact with replay_done
  markers, V2 budget/legal/decisive + done marker, V3 third A/B
  node-identity + lo/hi/legal agreement with the input line +
  clean, V4 two-impl agreement, V5 input pins, V6 k18cal).
- MANIFEST-sha256 pins every kit file.

## Epistemic state

Standard 11x11 empty board UNKNOWN. This row result is
adoption-pending scratch; verdicts are NOT consumed by this kit;
WIN/LOSS adjudication for the class-25835 chain is chain-owner
only. check.py / build.py not run (no repo checkout; customary
disclosure).
