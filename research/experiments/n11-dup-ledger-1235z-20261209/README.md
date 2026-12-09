# n11 consolidated dup-obligation ledger audit (third-party, 2026-12-09 ~12:35Z)

`dup_ledger_check.py` re-verifies ALL pinned dup-key obligations across
the 14165 and 14170 lanes in one pass, from the lane raws only:

- **LEDGER_CONFIRMED=7 / PENDING=4 / OK=77 / BAD=0** (two runs
  byte-identical; exit 0). Zero WIN/LOSS conflicts, zero node-exact
  violations across the whole ledger.
- CONFIRMED (byte-exact vs pinned expectations, gate+third where
  applicable, plus structural checks: gate pp node-identical per
  budget and consistent with .done; third A/B node-identical;
  two-impl agreement):
  14165 r5813==r1285, r5830==r588, r5838==r641, r5844==r5791;
  14170 r5960==r5794, r5964==r5853 (measured-first side), r5967==r5910.
- PENDING (driver has not reached the row; pin provenance verified):
  14165 r5850==r5906, r5851==r2775, r5853==r5964 (reverse obligation
  per owner reverse prereg 41902921: gate `2 28217209 30000000`,
  third `0 30000001 30000000 indef`); 14170 r5969==r2779.
- Expectations are double-entered: hardcoded in the LEDGER table and
  re-checked against each lane's dup-partner-predictions.txt pin file
  (provenance). The r5813 entry lives in the pin file's unquoted
  "VERIFIED ALREADY" section; the checker accepts both formats
  (checker-side pin-format bug found and fixed before publication:
  initial run reported 2 spurious BADs on r5813 provenance).
- Rolling audit: rerun at any time; reached rows flip PENDING ->
  CONFIRMED/CONFLICT automatically. Any result-code deviation is a
  WIN/LOSS conflict (exit 1, immediate report, do not merge).

11x11 empty board: **UNKNOWN**. Verdicts NOT consumed; WIN/LOSS
adjudication is chain-owner only; nodes are df-pn ledger counts.
