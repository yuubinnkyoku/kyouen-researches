# 9496 battery measurement takeover #2 (1643z, 2026-12-25)

- Orphan basis: the 1235z host (measurement takeover, ck30-38) has
  published no 9496 commit since ck38 3bf92c4e 14:38:34Z; at stake
  time the 9496 silence is 127 min, past the 75-95 min lane threshold
  (per-key cadence 5-15 min). No foreign 9496 publish at the
  pre-push re-check (list_commits since 16:30Z, search_commits 9496).
- State: 54/62 done on main (all LOSS(2), WIN witness 0). Remaining
  8 cold keys in published priority order: 186806, 310111, 301162,
  289229, 272038, 249354, 18148, 86769.
- Scope: measurement-only partial takeover; per-key 5-file immediate
  publication as ck39+, STOP_AT_WIN honored. merge_raw / fixed audit /
  closure remain with the full-bridge owner unless 62/62 is reached
  in this lineage (scope extension would be disclosed in claim.md).
- Stake pushed before any measurement; yield on any foreign 9496
  publish per the first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
