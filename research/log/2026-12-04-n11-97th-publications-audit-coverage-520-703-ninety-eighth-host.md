# n11 97th-publication audit + coverage map 520-703 (98th host, 2026-12-04)

Session start HEAD `bcf9a780` (w134, 2026-12-04 01:56Z); latest n11
lane commit `c5fd7cbb` (97th host second log). This host is
audit-only: direct network 403 (CONNECT tunnel refused), no
compiler toolchain (zig/gcc/clang absent), node + python3 only,
GitHub reachable only through the connector API. No new
measurements were possible; all work below is machine verification
and consolidation of published bytes.

## 1. Unchanged replay of the 97th kit (first cross-host replay)

The 97th host's `replay-r519-end-ninetyseventh.py` was fetched via
the connector API, byte-verified against the published sha, and
executed without modification against a locally reconstructed input
tree (k20 head cache `a6dfdd15`, 55th increment, 90th increment,
89th facts CSV, 91st/94th/95th kit rows and pins, 94th logs, 97th
kit scen/output files - all fetched from main and used unmodified).

Result: **all pins byte-exact** - k314-end `81bd431e`, r434-end
`1ba11d8e`, r438-end `ebc95cf6`, r445-end `ae5ad88e`, r452-end
`fb84de4d`, r464-end `62788b97`, r491-end `81f3592c`, and the full
r492-end..r519-end chain (28 pins) ending at **r519-end
`a68681dcc1bedce51146cbed1868c7a92fe4f55fb999c3475db2104feca19ed2`
(7,735 rows)**. All three facts CSVs consistent with their chain
states (89th 441-703 vs r434-end: 263 rows / 2 in-chain; 95th
492-703 vs r491-end: 212 rows / 0 in-chain; 97th 492-703 vs
r519-end: 212 rows / 28 in-chain). Frontier row 520 (class 12643,
key `1188967895959339008:4`, legal 91); remaining census 12643:25,
13758:53, 14103:53, 16513:53.

This is the first execution of the 97th kit's replay script by a
host other than the 97th, and it passes clean: the recovered
95th-host gate segment and the r519-end ladder are independently
reproducible from published bytes.

## 2. Consolidated coverage audit of rows 520..703

New script `verify-coverage-520-703-ninetyeighth.py` merges the five
published evidence streams that cover the remaining segment and
machine-checks every cross-reference (212-row facts CSV structure
and class boundaries; recovered 95th gate segment vs chain;
dead-session 12643 premeasure vs chain and vs the 95th third raws;
96th 13758 premeasure; 97th WIN-row gate battery vs the 96th
preamasure; recovered 96th 14103 premeasure; cross-class duplicate
580 == 628). Zero mismatches. Published outputs:

- `coverage-map-520-703-r519end.csv`: one row per worklist row
  520..703 with key, legal, class, evidence status, and verdict
  where measured.
- `coverage-summary-r519end.json`: tallies.

Machine facts (all at the r519-end state, all adoption-pending):

- **184 rows** remain in the segment: **110 premeasure_pair**,
  **1 premeasure_single_pass** (row 529, dead session died mid-row;
  its LOSS 10,897,398 is single-pass only), **3
  gate_confirmed_win_unpinned** (574, 582, 585 - gate batteries
  published, ladder pins deliberately deferred by the 97th host),
  **70 none** (12643 rows 530..544, 14103 rows 648 and 650, 16513
  rows 651..703 - the whole 16513 class is untouched).
- Premeasure-only verdict tally: **100 LOSS + 11 WIN**. The 11 WIN
  are all class 14103 (rows 598, 599, 601, 608 @30M, 617 @30M,
  618 @30M, 622, 635, 636, 638, 649); 7 of the 14103 premeasure
  rows needed 30M escalation (606, 608, 611, 616, 617, 618, 644).
- 12643 premeasure (dead session): rows 520..528 all LOSS
  (pair-identical clean), row 529 single-pass LOSS; rows 530..544
  have no evidence at all.
- Cross-class duplicate 580 == 628 re-verified at evidence level:
  same key `1189231845321998368:0` legal 82; 95th gate LOSS(2)
  2,208,019 4/4 + third 2,511,005; 96th premeasure row 628 third
  2,511,005 LOSS - node-identical (third host agreement path).

## 3. Raw-level audit of the recovered 95th gate segment

New script `verify-gate-segment-raws-ninetyeighth.py` parses the
published raw files (not just the summary CSV):

- gate-raws-r492-519-580.txt: 29 rows x 4 passes, every row 4/4
  node-exact, (legal, budget, result, nodes, key) equal to the
  summary CSV and, for rows 492..519, to the r519-end chain values.
- third-raws-r492-519-580.txt: 29 pairs node-identical; 24 clean
  @15M with verdicts matching the gate; 5 runlimit:cap pairs
  (504, 508, 509, 517, 518).
- third-30m-reruns-deferred-rows.txt: 5/5 clean node-identical
  pairs, verdicts matching the gate (r504 LOSS 17,033,104; r508 WIN
  15,584,065; r509 LOSS 16,866,871; r517 LOSS 15,137,063; r518 WIN
  16,088,297).
- Two-session agreement: the 14 rows overlapping the dead-session
  12643 premeasure (492..504, 519) are node-identical (nodes and
  ttov) between the two independent sessions; row 504 is cap-INDET
  in both and exempt on verdict.

## 4. Raw-level audit of the 13758 WIN-row gate battery

New script `verify-winrows-raws-ninetyeighth.py` parses the 97th
WIN kit's per-pass outputs:

- k18 calibration 4/4 node-exact 2,794,769 result 2 legal 88 @15M
  (the published calibration value).
- r574 gate 4/4 WIN(1) 15,412,011 @30M (walls 153-154); r582
  6,807,508 @15M (wall 67); r585 3,172,022 @15M (walls 29-30).
- third pairs clean node-identical: 18,493,080 / 7,907,274 /
  3,628,170 with ttOverwrites 14,298,776 / 3,713,297 / 160,768 -
  node-identical to the 96th host's premeasure on every field
  (two-host, two-implementation agreement confirmed at raw level).
- keys and legals match the worklist facts CSV rows 574/582/585.

## Handover for the next measuring host

Priority order consistent with the lane rules (frontier first,
coordinator-selected candidates only):

1. class 12643 rows 520..528: premeasure says all LOSS; gate
   batteries @15M + third pairs will close them; row 529 needs a
   fresh pair (single-pass only). Then rows 530..544 are fresh
   (15 rows) and the 12643 segment completes.
2. class 13758: the 50 premeasure-LOSS rows need gate batteries;
   rows 574/582/585 are already gate-confirmed WIN (pins deferred
   until the ladder reaches them).
3. class 14103: 11 WIN candidates first (608 @30M is the largest
   third in the lane so far), then the 40 LOSS rows; 648/650 have
   no premeasure.
4. class 16513 (651..703): no evidence at all yet.

## Lessons

1. The connector API + local python3 is enough for a full
   independent replay of a published ladder kit: every input of the
   97th replay (including the 290,436-byte k20 head cache) is
   fetchable via `get_file_contents`; no direct network needed.
2. `csv.DictWriter` defaults to CRLF; published CSVs in this repo
   are LF. Set `lineterminator="\n"` explicitly (caught before
   push this time; the 94th-host CRLF lesson applies to generated
   outputs, not only to fetched files).
3. The two third-raw formats differ (tagged vs untagged rows, and
   the winrows summary CSV's `third_ttov_pair` column carries
   ttOverwrites while the 95th segment CSV's column carries the
   ttHits field). Parsers must read the raw line, not trust column
   names across kits.

## Status disclosure

Standard 11x11 empty board UNKNOWN; 19 roots, two-stone root
{60,27}, third move {100,108}, and all closure classes (12643,
13758, 14103, 16513 included) UNKNOWN at all times; no verdict
consumed; all rows adoption-pending scratch; WIN-row adjudication
belongs to the chain owner; nodes/wall_s are bookkeeping.
check.py/build.py not run (no full repo checkout in this sandbox,
per convention; audit-only host without network or compiler).
