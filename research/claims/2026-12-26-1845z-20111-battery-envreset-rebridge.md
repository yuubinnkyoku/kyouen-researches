# 20111 battery (1845z) env-reset re-bridge evidence (2026-12-26 19:52Z)

The 1845z sandbox environment reset at ~19:45Z killed runner r1
(launched 19:39:23Z, evidence 6fae4f26) while the first two keys
665373 + 556378 were still in their gate/third phases. 0 done
markers existed, no per-key raws had been published, and no
measurement result was lost; the r1 slice log showed only
P20111_SLICE_START + 2 LAUNCH rows.

## Re-bridge (this commit)

- Kit re-bridged from main (stake 0bb07feb + evidence 6fae4f26):
  16/16 files fetched and verified by git blob sha1 on the bridged
  copies (MANIFEST, README, claim, k18.csv, keys-20111.txt, 8
  scripts, runner-r1.log, both k18cal raws). Engine sha256 pins
  byte-exact: jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c04
  6a8a53e8f34ed375e51febc3df, third_impl.js 08ea958ff59c3234ec5ac5
  5c40689bd0999a34e101a88ea0546800cc4a1998.
- k18cal START PASS 19:52:29Z (second START, rows appended to the
  published raws): gate pp1/pp2 result=2 node-exact 2,794,769 on
  both passes (wall 15/14), third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean (quads 95670, memoPower 22).
- Fixed audit: done-keys=0 PASS=0 FAIL=0, 62 remaining, exit 0.
- Runner r2 up 19:52:34Z (budget 100000, maxpar 2, STOP_AT_WIN),
  first keys 665373 + 556378 (both dual-service), legal probes
  PASS 104/104 and 98/98 at 19:52:34Z.

## Parallel-lane note

- 17113 (1445z kit) reached STOP_AT_WIN terminal 7/62 with 1 WIN
  child (49624962, 1900z takeover #1) - separate kit, no impact on
  this battery.
- 20117 (u62-band rank 188, dual-service partner of 20111) staked
  by the 1900z session at 19:47:34Z (98800c67). The 7 dual-service
  keys will be independently measured by both kits; per the
  562112/562139/529355 same-engine cross-kit precedent this is a
  reproducibility record, not a conflict. No yield: different
  classes, different kits, no shared raw files.

## Epistemic state

- 0/62 done. 11x11 empty board UNKNOWN (unchanged); verdicts NOT
  consumed; all rows adoption-pending scratch.
