# n11-20116 WIN-candidate xcheck concordance addendum (1745z long-term lane, 2026-12-31)

An independent second xcheck of the published n11-20116 battery
WIN(1) candidates 556613 (dual {16635, 20116} p143) and 634916 (dual
{18958, 20116} p145) plus the LOSS(2) context key 655221 (dual
{19659, 20116} p144), built in parallel with the 1750z lane's
published xcheck (commits 638589f6 + a66dc5f8, kit
`n11-20116-wincand-xcheck-1750z-20261231`, 247/0 PASS). This
session's checker ran **320 checks / 0 issues, ALL PASS**
(`xcheck_20116_wincand.py`, stdlib only, fail-closed;
`output/xcheck.stdout.txt`), with 12/12 negative tests FAIL-as-
designed (`output/negtest-summary.txt`; ad-hoc input mutations, each
line names the mutation and the issue count it raised).

Concordance: both checkers used the same published battery files
(26 files of `research/experiments/n11-20116-battery-1700z-20261231`,
fetched byte-exact from main; all 26 sha256-verified against the
main tree at bd742471 by publish-time fetch-back). Every
deterministic number checked by both is concordant; the check-count
difference (247 vs 320) is check granularity, not scope. With this
addendum both 20116 WIN candidates carry two independently published
third-party xchecks (concordant double-verification), as do the
15540/14711/16081 WIN candidates with their single published xchecks.

Two disclosures not present in the published 1750z NOTES (both
no-evidentiary-impact, 16081 xcheck precedent class):

1. The ck2 log narrative for 655221 says gate "walls 177-180s", but
   the raw pp4 replay row has wall_s=129 (pp1-pp3: 180/179/177).
   wall_s is a non-deterministic field; every deterministic field of
   the 655221 gate/third/done/slice set is concordant.
2. The published `output/raw/stop-first-win.txt` is the ck1-era
   runner-level snapshot (single 556613 line, verified at bd742471).
   Per the published measure script (tee -a per result=1 key), the
   publishing lane's local file gained a 634916 line at 17:08:52Z
   that ck2 did not republish. The slice-level STOP_FIRST_WIN 634916
   17:08:52Z marker IS published inside slice-634916.log and is
   timestamp-identical to its KEY_DONE; the STOP_AT_WIN protocol is
   fully evidenced by the published runner raw. Future ck publishers
   should republish stop-first-win.txt whenever a second WIN key
   completes after the first snapshot.

Inputs are not republished here: the identical 25-file input set
lives in the 1750z kit `input/` (byte-exact copies of the battery
kit raws), plus `k18cal-start-1700z.log` in the battery kit
`output/raw/`. Rerun: place the 26 files under `input/` per the
script header layout, then `python3 xcheck_20116_wincand.py`.

Verdicts NOT consumed. All rows adoption-pending scratch. WIN/LOSS
adjudication is the chain owner's exclusive right.

11x11 empty board UNKNOWN.
