# n11 premeasure raw-vs-CSV consistency audit (98th host second log, 2026-12-04)

Session start HEAD for this log `519c3135` (this host's first log).
Audit-only host, same constraints as the first log (direct network
403, no compiler, node + python3, GitHub via connector API). No new
measurements; this log adds one machine verification to the kit
published in the first log.

## Why this audit

The 520..703 coverage map published in the first log leans on three
third-impl premeasure evidence sets that were either recovered from
dead sessions (12643 rows 492..504/519..529 from
`_n11-12643-premeasure-kit`, 14103 rows 598..649 minus 648 from
`_n96-lane-kit/raws/`) or published as summary CSVs only (96th
13758 rows 545..597). A recovery or summary step can transpose
numbers; the raws are the authority. This log machine-checks every
raw line of all three sets against its published CSV row.

## New script and result

`verify-premeasure-raws-ninetyeighth.py` (added to the first log's
kit, sha256
`b4b0eff2fa3f98eb378a8b94e57603e37dbbc55529ec52cc28c260a7819ce899`):

1. **96th 13758 premeasure** (`raw-passA-13758.txt` /
   `raw-passB-13758.txt` / `calibration-k18.txt` vs
   `results-class13758-rows545-597.csv`): k18 calibration pair
   node-identical (3,206,199 / 1,825,665 / ttOverwrites 66,792 /
   result 2 / clean). All 53 rows: A/B final passes node-identical
   (nodes, ttHits, ttOverwrites), keys/legals match the facts CSV,
   and every row matches the results CSV on result /
   third_expansions / tt_overwrites / cap. **The escalation set is
   exactly {574, 597}**: both rows have a 15M runlimit:cap INDET
   line (15,000,001) in pass A followed by a 30M clean line, and
   the results CSV caps are 30M for exactly those two rows. Row 574
   is the later gate-confirmed WIN; row 597 is the remaining
   escalation candidate for gate confirmation.

2. **Recovered 12643 premeasure** (`premeasure-12643-raws.txt` vs
   `premeasure-12643-492-529-recovered.csv`): 24 rows. 22 rows have
   clean A/B pairs node-identical; row 504 has four lines (A, A15,
   B, B15) all runlimit:cap INDET node-identical (15,000,001 /
   ttHits 7,808,429 / ttOverwrites 10,805,688); row 529 is
   single-pass (A only, clean LOSS 10,897,398). Every row matches
   the CSV on verdict, nodes, ttov, ttOverwrites, reason and
   pair_status; keys/legals match the facts CSV. The batch log has
   exactly 22 PAIR_MATCH lines and all 22 agree with the CSV on
   expansion and verdict (rows 504 and 529 are absent from the log,
   consistent with INDET and mid-row death).

3. **Recovered 14103 premeasure** (`premeasure-14103-raws.txt` vs
   `premeasure-14103-598-649-ninetysixth-host.csv`): 51 rows. 44
   rows have B + A.15000000 pairs node-identical clean @15M; the 7
   escalated rows (606, 608, 611, 616, 617, 618, 644) have B clean
   + A.15000000 runlimit:cap INDET + A.30000000 clean, with the 30M
   A pass node-identical to B. Every row matches the CSV on key,
   legal, verdict, nodes, ttov, ttOverwrites, final_cap and the
   escalation flag.

Zero mismatches anywhere. `output/audit-logs.txt` in the kit has
been regenerated to include all five verification runs (sha256
`bfefd2112aeebe0317f434fa6e3bd5834b5ec5785413e3e7d51683d810369d64`).

## Lesson

The three premeasure raw formats differ in tag layout (untagged
96th passes, `pm.<row>.<pass>` for 12643,
`pm96.<row>.<pass>[.<cap>]` for 14103) and the escalation evidence
lives in different places per set (extra pass-A lines for 13758,
tag-suffix lines for 14103). A raw parser must key on the row
field and the cap suffix, never on line count alone; the 12643
batch log omits exactly the non-clean rows, so "log lines == rows"
is false in general.

## Status disclosure

Standard 11x11 empty board UNKNOWN; 19 roots, two-stone root
{60,27}, third move {100,108}, and all closure classes (12643,
13758, 14103, 16513 included) UNKNOWN at all times; no verdict
consumed; all rows adoption-pending scratch; WIN-row adjudication
belongs to the chain owner; nodes/wall_s are bookkeeping.
check.py/build.py not run (no full repo checkout in this sandbox,
per convention; audit-only host without network or compiler).
