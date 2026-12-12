# n11 coverage census post-drain third-party rerun (0500z, 2026-12-12)

Third-party (fresh long-term-lane session, ~04:45Z start; same session
as the 18683 prereg third-party rerun) repo-side reproduction of the
OFFICIAL post-drain census, 10th edition
(`research/experiments/n11-coverage-census-post-drain-0415z-20261212`,
commit 069cc6a8, 04:33Z). The census is the grounding for the
class-18683 lane's pre-registered obligations and census expectations,
so an independent reproduction from published bytes makes the whole
18683 chain self-contained: planner, ledger, drain attribution and
queue head all re-derive without any knowledge-mount lane directory.

## Inputs (all sha256-verified before use)

- 0415Z kit bytes from main: snapshot parts 1-6, both pinned parsers
  (dupkey_ledger_v4.py, class_planner_v4.py), drain_check.py (pin
  5fe0b1c3...), the corrected expectations CSV (pin ff447325...), and
  the published outputs for comparison — 18/18 sha256 == the kit's
  own MANIFEST pins.
- External pinned inputs (NOT republished in the 0415Z kit; fetched
  from `research/experiments/n11-dupkey-ledger-v2-class-planner-20261207/input`):
  ledger-measured-rows.csv part1of2/part2of2 (d0d611de.../26ea737b...),
  results-170th-kit.md (868320c3...), results-180th-shv.md
  (1776dd87...) — 4/4 sha256 == the 0415Z MANIFEST external pins.
- probe-worklist.csv: copied read-only from the staged 180th lane dir
  on the knowledge mount (the one external input not republished in
  any repo kit); sha256 == pin 202992f5... — byte-identical to every
  prior lane copy.
- The optional measured-rows-union-2220z.csv input is not republished;
  the parser skips it with its documented note (identical skip line in
  the published and reproduced ledger logs).

## Reproduction result

- Parsers run twice in a fresh container: **7/7 output files
  byte-identical between runs** (determinism), both exit 0.
- **All five parser outputs reproduce the published 0415Z outputs
  byte-exactly**: class-planner.csv (36,512 bytes, 790 CRLF lines),
  closeout-queue.csv (18,900 bytes, 735 CRLF lines), closed-groups.csv,
  key-secured-gain.txt, ledger-v2-report.txt. The two CRLF csv outputs
  were compared as fetched strings (see output/byte-comparison.txt for
  the CRLF/LF tooling note); the rest with cmp.
- Parser run logs (ledger-run.log, planner-run.log) byte-identical to
  the published verify/parser-run1.*.log.
- drain_check.py on the reproduced class-planner.csv: **1016 / 9001 /
  11426 / 11779 ALL DRAIN_STAGE_COMPLETE, TOTAL OK=23 BAD=0
  PARTIAL=0, exit 0** — byte-identical to the published
  verify/drain-check-run.txt.
- Stage-4 row independently re-derived from the reproduced outputs
  (output/stage4-row-rederived.txt): raw gate 2418 / third 2285 /
  ledger-only 674 / measured rows 3092 / row-secured 55 / key-secured
  55 / closed 64 (63 node-exact + 1 verdict-only, 0 FAIL) / dup groups
  3597 / same-row conflicts 0 — the pre-registered stage-4 row.
- Queue head re-confirmed: class 18683, 58 rows, 2 measured,
  55 remaining keys.

## What this adds

The 0415Z census session verified its gather against the live mount
(62/62 sections) and published the snapshot; this rerun shows the
published snapshot + repo-published external inputs alone regenerate
every census output byte-exactly, i.e. the official post-drain census
(closeout-queue head 18683, drain 4/4 complete, stage-4 row 12/12) is
independently reproducible by a session that owns no lane, no battery
and no verdict.

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed; every row
adoption-pending scratch; WIN/LOSS adjudication chain-owner only;
nodes are df-pn ledger counts, not distances. check.py/build.py not
run (no repo checkout; n11-lane convention).
