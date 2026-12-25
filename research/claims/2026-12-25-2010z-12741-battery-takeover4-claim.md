# 12741 battery measurement takeover #4 (2010z, 2026-12-25)

- Orphan basis: the 1643z host (takeover #3; stake 3f9dca6f, evidence
  47e36655, last publish 905b6c46 17:54:29Z env-reset recovery with
  runner r11 up 17:53:36Z on 436506/323428 cold re-measures) has
  published no 12741 commit since; at stake time the 12741 lineage
  silence is ~139 min, past the 75-110 min lane thresholds (0950z
  75-78 min; 1125z 95 min for this very battery; 1235z 81 min; 1410z
  110 min; 1643z 179 min). The r11 first keys were 436506
  (30M-battery type disclosed by three prior lineages, ~45-50 min
  legitimate per-key cap) + 323428; a maxpar-2 runner should have
  published the next ck well before 139 min. No foreign 12741
  publish at the pre-push re-check (list_commits tip scan +
  search_commits 12741, 0 hits since 17:54:29Z).
- State: 13/62 done on main (all LOSS(2) @15M, WIN witness 0). 49
  cold keys remain in published priority order (runner iterates
  keys-12741.txt with done-marker skip). In-flight 436506/323428
  from r11 are unpublished and lost with the 1643z sandbox -> cold
  re-measures, resume-safe.
- Scope: measurement-only partial takeover; per-key 5-file immediate
  publication as ck6+ (next after the published ck5 13/62; the
  takeover3 claim's "ck7+" numbering was off-by-one - no ck6/ck7
  exists on main), STOP_AT_WIN honored. merge_raw / fixed audit /
  closure remain with a future full-bridge owner unless 62/62 is
  reached in this lineage (scope extension would be disclosed in
  the claim and log).
- Stake pushed before any measurement; yield on any foreign 12741
  publish per the first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
