# n11 214th host: second-host verification of the 211th kit (r1690 100M battery, class-5535) - 17 gates ALL PASS, tamper matrix complete incl. self-consistent forgery

Date: 2026-12-07 (~20:3x-21:0xZ session). Long-term lane.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (5535
included) are UNKNOWN at all times. No verdict is consumed; r1690
remains adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only; nodes/wall_s are df-pn bookkeeping.**

## What was done

Second-host verification (SHV) of the 211th host kit
(`n11-indef100m-battery-class5535-r1690-two-hundred-eleventh-host`,
commit `5f408dd3`): the r1690 pinned-protocol 100M battery that
resolved the class-5535 segment's last 30M-indef row (gate 4/4
node-exact result=2 @ 30,363,350; third A/B node-identical
result=2 @ 36,124,445). With the 211th kit, all ten census
INDET@cap rows (735, 750, 818, 847, 985, 1079, 1112, 1119, 1254,
1690) have published 100M resolutions.

Verification layers (no search re-run, the 201st-SHV precedent):

1. Mirror fetch from live main: 18 kit files, MANIFEST-sha256
   17/17 sha256 exact (gates 1.1-1.3).
2. Re-derivation from the raw transcripts: k18cal 2-pass
   `88,0,15000000,2,2794769` + third prefix exact; r1690 gate
   pp1-pp4 node-exact `94,0,100000000,2,30363350`; key/legal
   agreement (lo=1155877026222047232, legal=94); third A/B
   node-identical result=2 @ 36,124,445; two-implementation
   agreement; battery log carries START/k18cal OK/4-4 line/third
   line/ALL_COMPLETE (gates 2.1-2.8).
3. Cross-run-set checks vs the local 5535 lane mount: input
   byte-exact, lane-log lines verbatim, results.md claims match
   re-derivation, lane cross-records confirm the fully-INDET@30M
   premise (gates 2.8, 3.1-3.3, 4.1).

17 gates ALL PASS, 3 runs byte-identical
(`output/second-host-verification.txt`).

## Tamper matrix (live-measured)

T1 README +1B -> {1.2}; T2 pp1 node bump -> {1.2, 2.2}; T3 pp2 ->
{1.2, 2.4}; T4 pp3 -> {1.2, 2.7}; T5 self-consistent forgery (pp1
node bump + MANIFEST hash rewritten) -> {2.2} only (the semantic
node pin catches what the hash intake passes); T6 input +1B ->
{1.2, 2.8}.

Harness bug disclosed: the first T1/T6 attempt used a nonexistent
`append` shell command, so the mirror was silently untampered and
the controls showed NO_FIRE; redone with a real append they fire
as designed. The NO_FIRE was a harness bug, not a verifier gap.

## Disclosures

- No search re-run on this host; fresh-host calibration evidence
  is this host's 19:35:29Z k18cal reproduction (the class-16513
  lane's calibration, gate 2-pass + third prefix exact).
- The 211th kit's MANIFEST is not ASCII-sorted (its own
  deterministic order); sort order is convention, not integrity;
  gate 1.3 checks count/uniqueness/hex/no-self only and the
  ordering difference is disclosed in the kit README.
- check.py/build.py not run (sandbox has no repo clone;
  customary disclosure).

## Epistemic state

11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only.
