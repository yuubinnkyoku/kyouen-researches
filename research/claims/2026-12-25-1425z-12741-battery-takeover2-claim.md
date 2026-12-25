claim (1425z): class-12741 battery ORPHAN TAKEOVER #2 - ownership moves
to the 1425z long-term-lane lineage (same session as the 1410z
6126 takeover; 1410z/1425z are the same host).

- Orphan evidence: last 12741 publish is the 1125z env-reset
  recovery (39019357, 12:35:41Z; runner r5 up 12:34:05Z on
  436506/323428 cold restarts); at the takeover decision
  (~14:25Z) that is ~110 minutes of silence, over the recent
  takeover thresholds (0950z 75-78 min; 1125z 95 min for this
  very battery; 1235z 81 min; 1410z 110 min for 6126). The 1125z
  host survived one reset before (12:24Z, recovered and
  published) but no recovery note exists for the current
  window; the r5 first keys were 436506 (30M battery type,
  ~45-50 min cap on a legitimate per-key cadence) + 323428, and
  a maxpar-2 runner should have published ck6 well before
  110 min.
- State at claim: 13/62 done (all LOSS(2)), 49 keys remain.
  In-flight 436506 / 323428 have no done markers and no
  published per-key files -> cold re-measures per the
  deterministic first cold-start protocol.
- Plan: kit re-bridge from main (80 files: 13 kit + 67
  output/raws, git blob sha1 verified against the main
  directory listing) -> k18cal START -> fixed audit 13/13 ->
  runner r6 (maxpar 1 on this 2-core host - the 6126 r11 runner
  already holds 2 workers here, 3 total within the 4-parallel
  guideline, STOP_AT_WIN, budget 100000s, setsid).
- Per the first-claim takeover precedent (1400z/1300z/1125z),
  a returning 1125z host yields to this published takeover; its
  raws, if any, would be cross-host consistency records.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
