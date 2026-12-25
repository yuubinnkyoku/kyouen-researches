# n11-14497 battery takeover #2 claim (2125z, 2026-12-25)

- Orphan basis: the 1905z takeover lineage's last 14497 publish
  is ck16 bf741fbf (19:56:31Z, keys 30/62). At the stake decision
  (2026-12-25T21:20:35.020Z) that is ~91 minutes of total silence: no ck, no
  bridge evidence, no runner evidence, no env-reset disclosure,
  no recovery. Recent takeover thresholds in this lane are
  75-110 min (6126 takeover #4 at ~93 min, 14497 takeover #1
  at ~110 min); the ~21:07Z reset wave killed the 12741 r12 /
  11038 r11 runners and both lineages disclosed + recovered
  within ~10 min, while the 1905z 14497 lineage has not
  disclosed or recovered for 90+ min -> judged dead
  (env-reset death without recovery).
- Stake pushed before the kit bridge (this commit). Kit
  re-bridge from main with git blob sha1 verification,
  k18cal START PASS, fixed audit 30/30, runner resume to
  follow as evidence commits.
- Ownership: 14497 measurement moves to the 2125z lineage per
  the first-claim takeover precedent. A returning 1905z host
  yields; its raws, if any, would be cross-host consistency
  records.
- Epistemic state: 30/62 done (all LOSS(2)); 11x11 empty
  board UNKNOWN (unchanged); verdicts NOT consumed; all rows
  adoption-pending scratch.
