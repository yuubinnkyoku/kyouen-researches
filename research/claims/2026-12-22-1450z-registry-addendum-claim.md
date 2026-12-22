# claim (1450z): published-winchild registry addendum - 66 new verdict rows (6503 + path-corrected 11735), 1 raws-derived WIN (12213 = 45072), in-flight sweep, zero new computation

- The 0900z published-winchild registry swept 108 kit paths (92 with a
  published verdict CSV = 1,927 rows / 86 WIN; 16 in-flight). This
  addendum re-aggregates everything published since, read-only, zero new
  engine computation:
  1. 6503 (closed 1230z): 8 rows, WIN child 162806 (30M resolution, gate
     b-pass node-exact 17,537,418, third A/B pair-identical 20,816,244
     @30M). 162806 serves 4364 + 6503; 4364 already has its own WIN child
     162791 in the 0900z registry -> no new citation-closable class.
  2. 11735 path correction: the 0900z fetch list path (0600z kit) does not
     exist; the actual kit is n11-11735-battery-0955z-20261220. Its 58
     verdict rows (0 WIN, complete 58/58 all LOSS(2) two-impl) were
     entirely missing from the registry. 11735 remains in the viable set.
  3. 12213 raws-derived WIN: stop-first-win.txt STOP_FIRST_WIN 45072
     14:14:10Z; from published raws 45072 = WIN(1) two-impl @15M (gate 4x
     node-exact 6,085,603, third A/B pair-identical 7,042,124/3,900,816).
     45072 serves 12213 only -> no new citation-closable class; 12213
     projected excluded_now pending chain-owner adjudication. Verdict-CSV
     publication remains with the 12213 kit owner.
  4. In-flight sweep: the other 14 in-flight kits have no stop-first-win
     markers (done-marker counts in output/inflight-kit-sweep-1450z.csv).
- Updated totals: verdict rows 1,927 -> 1,993 (0 duplicates,
  machine-checked); WIN rows 86 -> 88; kits with verdict CSV 92 -> 94;
  in-flight 16 -> 14. u61/u62 citation-closable sets unchanged.
- Read-only planning ledger: verdicts NOT consumed, all rows
  adoption-pending scratch, WIN/LOSS adjudication is the chain owner's.
- **11x11 empty board: UNKNOWN (unchanged).**
- status: CLOSED (addendum complete; next re-aggregation when further
  in-flight kits publish verdict CSVs)
