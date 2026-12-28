# 2026-12-28 n11 third-party raw audit (0220z long-lane)

Session: 0220z long-lane (11x11 battery lane). While the two takeover4
runners (33779 / 32518, see their battery logs) were measuring, the lane
ran an independent third-party audit of the 0020z-lane publishes then on
main: the 34839 closure (WIN child 962146), the 34849 dual-key cross-kit
records, and the 34848 962220 30M third-escalation.

Method: fresh git-blob-exact bridge of the relevant raws (56 files across
the 34839 / 34849 / 34848 / 30541 / 34812 kits), own parser written from
the raw formats (no kit audit script imports), 139 checks.

Results: 139 PASS / 0 FAIL. Details in
`research/experiments/n11-third-party-raw-audit-0220z-20261228/`
(README.md, audit_indep.py, audit-results.json).

Notable finding: 962220 raws are node-exact across the 34812/34848 kits
(stronger than the 0020z "verdict-concordant, not node-exact" record; the
LOSS(2) evidence for the dual key is strengthened, not weakened). The
962146 WIN(1) two-impl record for 34796 re-parsed clean end to end.

11x11 empty board UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive right.
