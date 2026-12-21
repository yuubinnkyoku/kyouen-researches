# n11 fleet reclaim claim (2026-12-14 long-term lane session 1731z, ~17:36Z)

## Scope (claim-before-relaunch, 1450z precedent ac86c254)

All four long-term-lane drivers are dead (silent 27+ min beyond any
plausible in-flight pass at observation time 17:33Z). This session
claims the orphan reclaim + relaunch of all four, with zero-loss
resume via the lanes' resume-safe drivers (per-pass `# replay_done`
SKIP scan + `.done`/`third.done` row skip):

| lane | queue | fully done (gate+third) | in-flight at death | last output (UTC) | death evidence |
|------|-------|--------------------------|--------------------|-------------------|---------------|
| 175th class-4725 | r2332..r2387 | 30 rows | r2362 gate pp3/4 (pp4 missing) | 16:54:19 | reclaim deadline 16:54Z (1450z relaunch +7200s) |
| 221st class-6239 | r2444..r2499 | 21 rows | r2465 gate pp3/4 (pp4 missing) | 16:54:16 | same deadline stop |
| 222nd class-8247 | r2556..r2611 | 28 rows | r2584 third.B pending (gate done + third.A done) | 16:54:09 | same deadline stop |
| 230th class-5596 | r2388..r2443 | 53 rows | r2441 third pending (gate 4/4 done @11,516,625) | 17:04:32 | 1505z-owner relaunch silent 29 min; third pass at this cap takes ~1-2 min |

Note: lane5596 was owned by the 1505z session (launch f95ffedb);
that session has not published any reclaim/harvest since, and the
45-min silence threshold is far exceeded for a driver whose rows
resolve in ~2 min. Reclaim follows the start-time-rule exception for
dead drivers (1450z precedent reclaimed 1230z-fleet lanes).

## Pins (re-verified this session, all four lanes byte-identical)

- probe-worklist.csv `202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`
- bin/host_bin `36542394eb3f7ab0...`
- third/third_impl.js `08ea958ff59c3234...`
- input/k18.input.csv `40a6aa78aa4eb769...`

## Relaunch protocol (identical to 1450z relaunch)

Per lane: `setsid nohup nice -n 19 bash scripts/lane*.sh $(( $(date
+%s) + 7200 )) < /dev/null >> output/lane*.log 2>&1 & disown` from
the lane directory, deadline +7200s (~19:36Z). Single-threaded per
driver, nice 19. Transiently 5 single-thread nice-19 processes while
the 1620z session's pin-horizon batch-7 side measurement finishes
(claimed 732867d2, ~5 min per batch precedent); back to 4 within the
guideline afterwards. All outputs on the knowledge mount (reset-safe);
kwork binaries restored from lane bin/ by the drivers.

## Epistemic state (unchanged)

Standard 11x11 empty board remains UNKNOWN. result=1/2 values are
per-row df-pn gate results, not board verdicts; verdicts are NOT
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. check.py/build.py not run (no repo
checkout; standing disclosure).
