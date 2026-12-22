# claim (1720z): registry addendum-3 dual publication reconciled -- merged baseline 2,064 pairs / 94 WIN (adoption-pending); next addendum = addendum-4

- Two addendum-3 kits were published 5 minutes apart by parallel
  sessions (1650z at 17:39:12Z: 14568/17004 closure CSVs + 16831
  in-flight raws, 8 new rows; 1720z at 17:44:16Z: 17044 closure CSV,
  2 new rows). Different directories, no file conflicts, both valid
  read-only incorporations, neither superseded; the 1650z kit is the
  earlier publication.
- Merged pair-unique baseline (machine-checked this session):
  **2,064 (kid, kit_class) pairs, 2,019 unique kids, 94 WIN rows**
  (88 + 16246's 3 + 14568's 392668 + 17004's 561903 + 17044's 556350),
  all adoption-pending. The only overlap between the two addenda is
  the 14568 rows (already inside the 1720z baseline).
- Numbering: the next registry addendum must be numbered **addendum-4**
  and merge both addendum-3 kits (baseline = the 2,064-pair union).
  Neither published addendum-3 is renumbered.
- Stake yield: this session yielded the class-17180 stake to the 1650z
  session (their ck0 84d1956f2f at 17:43:26Z detected at the pre-push
  race check; this session's 17180 kit was never pushed). 17180 is
  in flight with the 1650z session; 1 pre-measured key there (561868
  LOSS(2) via the 17004 closure).
- Technical lesson published in the log: file_system.write_file can
  normalize CRLF -> LF on new files nondeterministically; fetched
  files must be blob-SHA/pin-verified before republication (three
  files caught and repaired this session before publication).
- **11x11 empty board: UNKNOWN (unchanged). Verdicts NOT consumed.**
- status: CLOSED (reconciliation published; no registry content was
  changed by this claim -- it is a disclosure and accounting note)
