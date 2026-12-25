# 11038 battery measurement takeover (2010z, 2026-12-25)

- Orphan basis: the 2135z stake (4e5fb476, 2026-12-24 21:37:58Z)
  was never followed with bridge evidence, k18cal, or a runner
  launch (~22.9h dead stake at takeover time; the 6126 takeover #4
  precedent treats a ~93 min evidence-less stake as dead). The
  last measurement publish is ck19 (1612z, 4f0eb73d) at
  2026-12-24 18:18:20Z; the last lineage publish of any kind is
  the 2135z stake itself. No foreign 11038 publish at the pre-push
  re-check (list_commits tip scan + search_commits 11038, 0
  battery commits today).
- State: 19/62 done on main (all LOSS(2) @15M, WIN witness 0;
  331695 is a third-escalation record). 43 cold keys remain in
  published priority order; first: 388543 (the 30M battery key
  lost in-flight by three lineages) + 336599 (r10 in-flight, no
  done marker).
- Scope: measurement-only partial takeover; per-key 5-file
  immediate publication as ck20+ (next after the published ck19
  19/62), STOP_AT_WIN honored. merge_raw / fixed audit / closure
  remain with a future full-bridge owner unless 62/62 is reached
  in this lineage (scope extension would be disclosed).
- Host load disclosure: this 2-core host already runs the 12741
  takeover #4 runner at maxpar 2 (2010z lineage, same session);
  the 11038 runner starts at maxpar 1, 3 workers total, within
  the 4-parallel guideline (1050z/1425z precedent).
- Stake pushed before any measurement; yield on any foreign
  11038 publish per the first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
