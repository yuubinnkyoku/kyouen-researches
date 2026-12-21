# n11 k315..k319 CROSS-HOST re-verification (gate 2x + third 1x each, node-exact vs the 53rd host on all five rows) - FIFTY-FOURTH HOST second log (2026-12-02)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes remain UNKNOWN. Nothing here adopts a verdict, flips
a class status, or claims a board outcome.

## What this log verifies

The 54th host (first log f9256cc7, environment: zig 0.13.0
d45312e6, pinned trio at repo commit 154f3b7a root 9193f5b6 / micro
5976935d / quarantine 2e36d694, gate_runner 9e483210, third_impl
08ea958f, k18 calibration byte-exact 04975a19 wall_s 5 + third
3,206,199) re-measured ALL FIVE class-16930 scratch rows published
by the 53rd host (k315..k319), on a freshly rebuilt environment
whose gate binary bytes differ from the publishing host's build.

Results: **5/5 gate node-exact and 5/5 third_impl node-exact**
(including identical expansion and ttHits), zero cutoffs, legal
derived == legal input in every run. Input csvs regenerated from
the published key/legal convention are byte-identical to the
publishing host's (k315 d11a4488, k316 c8aae118, k317 4c7c4ed9,
k318 da9aa22f, k319 5cf22003), independently confirming the input
derivation convention.

| row | key | legal | verdict | gate nodes (this host, p1/p2) | published gate nodes | third nodes/tt (this host) | published third pair |
|-----|-----|-------|---------|-------------------------------|----------------------|---------------------------|----------------------|
| k315 | 1154047404782125056:272 | 81 | LOSS(2) | 6,561,305 / 6,561,305 | 6,561,305 | 7,481,103 / 4,306,634 | 7,481,103 / 4,306,634 |
| k316 | 1157425104502652928:272 | 90 | LOSS(2) | 1,899,390 / 1,899,390 | 1,899,390 | 2,136,437 / 1,292,462 | 2,136,437 / 1,292,462 |
| k317 | 1152923703898537984:272 | 89 | LOSS(2) | 10,188,617 / 10,188,617 | 10,188,617 | 11,815,214 / 6,584,003 | 11,815,214 / 6,584,003 |
| k318 | 1152921504875806720:272 | 91 | LOSS(2) | 7,328,712 / 7,328,712 | 7,328,712 | 8,555,570 / 4,610,586 | 8,555,570 / 4,610,586 |
| k319 | 1152921504875282688:272 | 89 | LOSS(2) | 2,167,890 / 2,167,890 | 2,167,890 | 2,474,406 / 1,419,550 | 2,474,406 / 1,419,550 |

Raw 16-hex shas (this host): k315 31d6cdab/a86818d1 (both shas
already observed by the 53rd host as its wall-straddle pair);
k316 f3272e2f x2 (same as 53rd); k317 a52367b6/2a806fea (wall_s
19/20 straddle variants of the 53rd's 3c1921dd/62001d23, replay
fields node-identical); k318 b23b3fe3 x2 (same as 53rd); k319
e41c522c/dcf1370d (dcf1370d is the 53rd's 4/4 sha). The wall_s
field is the only raw byte that varies; every replay field
(legal, budget, result, nodes) is identical across hosts and
passes. gate wall_s: k315 13/12, k316 3/3, k317 19/20, k318 14/14,
k319 3/4; third wall_s: 22.80/6.65/35.23/25.13/7.58.

Practical effect: the 53rd host's k315..k319 scratch batch is now
reproduced node-exactly on a second, independently rebuilt host
(prior precedent: k306 cross-environment node-exact). All five
rows remain adoption-pending scratch; the WIN rows k320/k321 of
this host's first log are a separate batch.

## Status guards

- 11x11 empty board: UNKNOWN (unchanged).
- No verdict consumed, no class flipped, no row adopted; the
  chain owner adjudicates (k33 precedent, WIN-stop rule).
- Node counts are df-pn bookkeeping, not distance or depth claims.
- All rows closed under the 15M cap with no cutoffs.

## Next candidates

- Unchanged from this host's first log: probe_order 8+ of the
  k314-end refresh worklist requires regenerating the worklist
  from the canonical k314-end cache (third logs-only chain
  rebuild, or owner-published chain bytes; refresh clone f306885e
  recipe with the five input pins).
- Merge/conflict guard: latest main re-fetched immediately before
  this push.
