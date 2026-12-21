# 2026-12-12 n11-r6687-twoimpl60m-thirdparty-xcheck-0850z

## What

Independent third-party verification of the 0810z session's r6687
two-impl 60M battery kit
(research/experiments/n11-r6687-twoimpl60m-battery-0830z-20261212,
commits 173fbe22 / a6b6ed7b / 6102ceb2).

## Result

- Kit reconstructed (33 files via get_file_contents + 3 mount
  originals); MANIFEST-sha256 re-hashed: OK=35 BAD=0. One
  transcription variant of the battery script (2 bytes, line 119
  spacing) was caught by the MANIFEST hash and replaced with the
  byte-exact mount original -- the hash gate worked as designed.
- Their verifier rerun twice on my host: VERIFY_OK=29 VERIFY_BAD=0
  both times, byte-identical to each other and to the kit's published
  transcripts.
- Independent value checks from the raws: k18 gate/third calibrations
  == fleet pins; r6687 30M repro == lane INDET form; gate 60M 4/4
  node-exact 103,0,60000000,1,30861702; third A/B pair-identical
  result=1 @36,948,460 clean; cross-impl agreement result=1.
- Cross-kit: the jsreplay gate value is node-exact identical to the
  0820z host_bin fleet-binary measurement (commit 9f8dca29). The
  three-way closure (host_bin == jsreplay == third_impl, all
  result=1) is CONFIRMED. Zero conflicts.

## Epistemic status

Verdicts NOT consumed; r6687 remains adoption-pending scratch;
WIN/LOSS adjudication chain-owner only. 11x11 UNKNOWN.
