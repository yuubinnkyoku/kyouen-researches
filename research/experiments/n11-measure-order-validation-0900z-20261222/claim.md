# claim (0900z): measurement-order validation analysis -- priority ordering is
the best of 6 candidate orderings for STOP_AT_WIN early-WIN discovery; the
marginal WIN/legal correlation does NOT translate into a better order

- Question (lane priority 5, measurement-based exploration-order
  improvement): the registry's 1,927 verdict rows show a strong
  marginal correlation between low legal counts and WIN verdicts
  (WIN legal mean 90.05 vs LOSS 97.95; WIN rate 18.8% at legal 80-84
  vs ~1% at 100+). Does reordering a battery's keys by legal count
  (or key structure) find the WIN child earlier than the published
  priority order?
- Method (zero new computation, published data only): for all 82
  classes in the u60/u61/u62 bands with at least one published WIN
  child (74 u60 + 4 u61 {8825, 7486, 9435, 26782} + 4 u62 {12253,
  26779, 29201, 31765} -- exactly matching the registry's
  citation-closable sets), take the class's full published key list,
  and compute the position of the first known WIN key under 6
  orderings. Position-based comparison over full key lists is
  unbiased (the marginal WIN-rate table is not: LOSS rows are a
  pre-stop sample).
- **Result: the published priority order wins.** Total
  keys-to-first-WIN over the 82 classes: priority 737 (baseline);
  legal-ascending 788 (+6.9%); legal-ascending with hi>0 tiebreak
  796 (+8.0%); hi>0-first-then-priority 990 (+34.3%);
  hi>0-first-then-legal 1061 (+44.0%); legal-descending 3685
  (+400.0%). Per-class positions in output/order-comparison.csv
  (e.g. 8825's WIN 309954 sits at legal position 1 but priority
  position 6; 5343's WIN sits at priority position 1 but legal
  position 40 -- priority wins on aggregate).
- Conclusion: keep the published priority order for future
  batteries; legal-based reordering is measurably worse. The
  marginal WIN/legal correlation is real but is already dominated by
  the coordinator's priority model.
- Read-only planning context: verdicts NOT consumed, all rows
  adoption-pending scratch, WIN/LOSS adjudication is the chain
  owner's. Inputs copied verbatim from the published registry and
  bandscan kits (sha-pinned in MANIFEST).
- **11x11 empty board: UNKNOWN (unchanged).**
