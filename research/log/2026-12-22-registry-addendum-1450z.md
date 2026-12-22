# session log: published-winchild registry addendum (1450z, 2026-12-22)

- 14:5x-15:0xZ: addendum sweep of published-but-unregistered WIN rows
  and registry path errors, published as commit f19e1edc05
  (n11-published-winchild-registry-addendum-1450z-20261222, fetch-back
  14/14 byte-exact, deterministic -- 2 runs byte-exact).
- Contents:
  - 6503: 8 rows (WIN 162806 @30M from the 1230z closure battery).
  - 11735: path correction. The 0900z registry's fetch list cited the
    wrong kit path (0600z); the actual battery kit is
    n11-11735-battery-0955z-20261220, a complete 58-row all-LOSS
    battery that was entirely missing from the registry. All 58 rows
    added.
  - 12213: raws-derived WIN 45072 (STOP_FIRST_WIN 14:14:10Z 2026-12-21;
    gate 4x node-exact 6,085,603 @15M, third A/B pair-identical
    7,042,124/3,900,816; verdict CSV unpublished at addendum time --
    published later the same session by the 1450z 12213 closure).
  - 14-kit in-flight sweep: 0 further stop-first-win keys.
- Registry totals: 1927 -> 1993 rows, 86 -> 88 WIN, 92 -> 94 kits,
  16 -> 14 in-flight. New citation-closable: none (162806's dual
  partner 4364 already closing-tracked).
- Verdicts NOT consumed; all rows adoption-pending scratch. **11x11
  empty board: UNKNOWN (unchanged).**
