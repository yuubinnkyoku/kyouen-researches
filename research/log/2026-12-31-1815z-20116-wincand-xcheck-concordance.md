# 2026-12-31 1815z n11-20116 wincand xcheck concordance addendum (1745z long-term lane)

Concordance record for the n11-20116 WIN(1) candidates 556613
(dual {16635, 20116} p143) and 634916 (dual {18958, 20116} p145)
and the LOSS(2) context key 655221 (dual {19659, 20116} p144).
An independent second xcheck built this session (before the 1750z
lane's publication was visible) re-verified the published evidence
package from main raws only: 320 checks / 0 issues ALL PASS,
negative tests 12/12 FAIL-as-designed. It is concordant with the
published 1750z xcheck (247/0, commits 638589f6 + a66dc5f8, kit
n11-20116-wincand-xcheck-1750z-20261231) on every deterministic
number; the check-count difference is granularity, not scope.
Both checkers' 26 input files are byte-exact against the main tree
at bd742471 (publish-time fetch-back, all 26).

Kit published as research/experiments/n11-20116-wincand-xcheck2-1815z-20261231
(xcheck_20116_wincand.py + output pair + NOTES; the 25-file input
set is not duplicated - it is byte-identical to the 1750z kit
input/, plus k18cal-start-1700z.log in the battery kit output/raw).
With this addendum both 20116 WIN candidates carry two independently
published third-party xchecks (concordant double-verification).

Two disclosures beyond the published 1750z NOTES, no evidentiary
impact (16081 xcheck precedent class):
- ck2's 655221 gate narrative says "walls 177-180s" but the raw pp4
  replay row has wall_s=129 (pp1-pp3: 180/179/177). wall_s is a
  non-deterministic field; every deterministic field is concordant.
- the published stop-first-win.txt is the ck1-era runner-level
  snapshot (single 556613 line, verified at bd742471). Per the
  published measure script (tee -a per result=1 key) the publishing
  lane's local file gained a 634916 line at 17:08:52Z that ck2 did
  not republish. The slice-level STOP_FIRST_WIN 634916 17:08:52Z
  marker IS published inside slice-634916.log, timestamp-identical
  to its KEY_DONE; the STOP_AT_WIN protocol is fully evidenced by
  the runner raw. Future ck publishers should republish
  stop-first-win.txt whenever a second WIN key completes.

Verdicts NOT consumed. All rows adoption-pending scratch. WIN/LOSS
adjudication is the chain owner's exclusive right.

11x11 empty board UNKNOWN.
