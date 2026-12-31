# 2026-12-31 1740z n11-23769 battery env-death recovery addendum (1700z long-term lane)

- ~17:30Z (observed 17:28:52Z alive -> 17:32:01Z gone): sandbox
  env reset killed runner r1 (pid 12940) and wiped the local
  kit directory. Third reset wave of the day (~16:50Z, ~17:00Z
  per the 1555z/1610z lane disclosures bac01dda / 0b39cdd8).
- Evidence loss: ZERO published evidence (stake 42491063 was
  already on main with fetch-back 20/20). Lost local-only
  in-flight progress, none of it published:
  - 753381: complete measurement (KEY_DONE 17:22:50Z res15=2,
    gate 4/4 node-exact 1,660,740, third A/B pair-identical
    1,854,252/1,154,561 clean) - unpublished, will be
    reproduced by r2 as resume-safe cold.
  - 739694: gate pp1-pp4 complete, third partial -
    unpublished, discarded.
  - 549337: gate pp1-pp2 complete - unpublished, discarded.
  All three keys return to unmeasured status; r2 re-measures
  them fresh-cold. No done marker was ever published for
  23769, so the published state (0/63) is unchanged.
- Kit restore: all files rebuilt byte-exact and verified
  against the published stake MANIFEST (42491063) - 10/10
  sha256 pins matched (audit 4b3bac7e, build_verdict 956745f5,
  jsreplay 845856175d, k18cal e7ac043a, measure_one 1cce51f0,
  merge_raw ab8dad65, parallel_slice 7b836719, prep e88d6165,
  third_impl 08ea958ff5, k18.csv ece228430f, keys 5edd95f4,
  plus the 4 k18cal/runner raws restored byte-exact from the
  published stake). Engines restored from the knowledge-sync
  17118 kit (pins verified against the published 17118
  MANIFEST first).
- k18cal REPRO PASS 17:34:24Z (gate pp1/pp2 node-exact
  2,794,769 result=2 x2, walls 15/15s; third 3,206,199 /
  1,825,665 / ttOv 66,792 clean - identical to the START
  bracket).
- runner r2 launched 17:35:09Z (setsid detached, maxpar 2,
  budget 100000s, STOP_AT_WIN, done-marker skip); first wave
  549337 + 753381 fresh-cold re-measurement.
- recovery publish (this commit): k18cal-repro-1740z.log,
  runner-r2-1740z.log, this addendum.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
