# 12741 battery measurement takeover #5 (0035z, 2026-12-26)

- Orphan basis: the 2010z host (takeover #4; last 12741 publish
  48a8513b 22:05:15Z addendum-1 436506 third-lane 60M supplement;
  runner r13 up 21:09:54Z, last LAUNCH lines 436481 21:57:59Z /
  436485 21:58:16Z) has published no 12741 commit since; at stake
  time the silence is ~150 min, past the 75-179 min lane thresholds
  this battery's own takeover history established (1200z ~75-78,
  1425z ~95, 1643z ~179, 2010z ~139). The r13 in-flight keys
  436481/436485 are standard @15M class (same-class precedents
  436477/436479, launched 21:40-41Z, were measured and published
  within ~24 min in ck7 9ab2a85c); 150 min with no completion, no
  disclosure, and no post-reset recovery contradicts the 2010z
  host's own demonstrated ~10 min reset-recovery (11038 recovery
  c9b0aeb9 21:16:40Z for the ~21:07Z reset). Pre-push re-check:
  path-scoped tip scan shows no 12741 commit since 48a8513b and no
  foreign 12741 claim in research/claims.
- State: 17/62 done on main (all LOSS(2), WIN witness 0; 436506
  additionally carries the addendum-1 third-lane 60M supplement
  A60/B60 pair-identical LOSS(2) @30,335,534 clean). 45 cold keys
  remain in published priority order (runner iterates
  keys-12741.txt with done-marker skip). In-flight 436481/436485
  from r13 are unpublished and lost with the 2010z sandbox -> cold
  re-measures, resume-safe.
- Scope: measurement-only partial takeover; per-key 5-file
  immediate publication as ck8+ (next after ck7 9ab2a85c 17/62 and
  addendum-1 48a8513b), STOP_AT_WIN honored. merge_raw / fixed
  audit / closure remain with a future full-bridge owner unless
  62/62 is reached in this lineage (scope extension would be
  disclosed in the claim and log).
- CPU disclosure: this host also runs the 6126 battery runner r16
  (2315z takeover #5, maxpar 2, 29/62). The 12741 runner starts at
  maxpar 1 (3 workers total on 2 cores, within the 4-parallel
  guideline); if the 6126 runner terminates first, maxpar may be
  raised with disclosure in the next ck.
- Stake pushed before any measurement; yield on any foreign 12741
  publish per the first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
