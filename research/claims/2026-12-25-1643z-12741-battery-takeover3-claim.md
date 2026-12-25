# 12741 battery measurement takeover #3 (1643z, 2026-12-25)

- Orphan basis: the 1425z host (takeover #2, evidence commit
  b9511815 14:38:07Z) has published no 12741 commit since; at
  stake time the 12741 lineage silence is 179 min, past the
  75-95 min lane threshold (per-key cadence 5-15 min). The 1410z
  lineage ran runner r7 on 436506 but published nothing and its
  sandbox is gone (env reset between sessions; in-flight lost,
  cold re-measure resume-safe). No foreign 12741 publish at the
  pre-push re-check (list_commits since 17:00Z, search_commits
  12741).
- State: 13/62 done on main (all LOSS(2), WIN witness 0). 49
  cold keys remain in published priority order (runner iterates
  keys-12741.txt with done-marker skip).
- Scope: measurement-only partial takeover; per-key 5-file
  immediate publication as ck7+ (next ck number after the
  kit's published sequence), STOP_AT_WIN honored. merge_raw /
  fixed audit / closure remain with a future full-bridge owner
  unless 62/62 is reached in this lineage (scope extension
  would be disclosed in claim.md).
- Stake pushed before any measurement; yield on any foreign
  12741 publish per the first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
