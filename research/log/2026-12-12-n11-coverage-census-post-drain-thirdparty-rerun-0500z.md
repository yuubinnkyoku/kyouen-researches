# Session log: post-drain census third-party rerun (0500z long-term lane, 2026-12-12)

Same session as the 18683 prereg third-party rerun
(`research/log/2026-12-12-n11-18683-prereg-thirdparty-rerun-0500z.md`);
this log covers the second worked item.

**0415Z official post-drain census repo-side reproduction.** The
official census (commit 069cc6a8) grounds the class-18683 lane's
pre-registered obligations and census expectations, so this session
reproduced it end-to-end from published bytes in a fresh container:

- Fetched the 0415Z kit (snapshot parts, pinned parsers, drain_check,
  expectations CSV, published outputs): 18/18 sha256 == MANIFEST pins.
- Fetched the four republished external inputs from the 20261207
  ledger kit: 4/4 sha256 == the 0415Z external pins. Copied
  probe-worklist.csv read-only from the staged 180th lane dir (the
  one input no repo kit republishes); sha256 == pin 202992f5...
- Ran dupkey_ledger_v4.py + class_planner_v4.py twice: 7/7 outputs
  byte-identical between runs. All five outputs byte-exact vs the
  published census outputs (the two CRLF csv outputs compared as
  fetched strings — file_system.write_file normalizes CRLF to LF on
  write, a tooling note recorded in the kit). Parser run logs
  byte-identical to the published verify logs.
- drain_check.py on the reproduced planner: 1016/9001/11426/11779 ALL
  DRAIN_STAGE_COMPLETE, OK=23 BAD=0, byte-identical to the published
  run. Stage-4 row re-derived (gate 2418 / third 2285 / ledger-only
  674 / rows 3092 / secured 55/55 / closed 64 = 63+1, 0 FAIL / dup
  groups 3597 / conflicts 0); queue head class 18683 re-confirmed
  (58 rows, 2 measured, 55 remaining).

Published as
`research/experiments/n11-coverage-census-post-drain-thirdparty-rerun-0500z-20261212`.
The 18683 lane (owner session 0450z, launched 04:46Z) was not touched;
its obligations were not yet landed at publication time (r6668 in
flight ~04:53Z), so lane-side node-exact checks of OB1/OB2/OB3 remain
for a later session in the 11779 laneside-xcheck pattern.

Epistemic status: 11x11 empty board UNKNOWN; no verdict consumed;
WIN/LOSS adjudication chain-owner only; nodes are df-pn ledger
counts, not distances; check.py/build.py not run (no repo checkout;
customary disclosure); computer unreachable (scheduled task run).
