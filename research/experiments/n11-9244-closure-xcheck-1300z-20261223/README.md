# n11 9244-closure cross-host xcheck (1300z, 2026-12-23): fresh-host
reproduction of the 9244 STOP_AT_WIN terminal key

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** The closure row stays
  adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
  alone. This xcheck adds a second-host reproduction of the terminal
  key; adoption status is unchanged.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

Third-party fresh-cold reproduction (this host, 1300z session) of the
terminal key published by the 9244 battery closure (1219z,
STOP_AT_WIN terminal 2/62, commits 9a3424f27c / 36ccfd0e47 /
eb23555cc0):

- **321506** â WIN(1) @15M (gate 13,556,779 / third A30/B30 @30M
  16,032,224); dual-service 9244+13811. Per the 1219z closure commit
  this is the first WIN witness for the class 9244 and the second
  cross-battery WIN witness row for the class 13811 (after 221274 in
  the 2250z battery). This xcheck resolves the "cross-host xcheck
  pending" item of the 1219z closure (1500z closure convention).

Protocol per the lane convention (same as the 29828 / 3984 / 8910
closure xchecks): gate 4 fresh-cold passes @15M + third A/B pair at
the resolving cap with A30/B30 escalation @30M (the 321506 protocol:
third INDET at the 15M cap, escalated), with the sha-pinned engines
(jsreplay 845856175d3c..., third_impl 08ea958ff59c...), legal probe
(third cap=1), and k18cal START/END brackets on both sides of the
measurement. The measurement scripts are the published kit scripts
(measure_one_9244.sh / k18cal_9244.sh, byte-identical, engine
sha-pins fail-closed); the per-key run was invoked with the same
command line the script uses.

## Results (see output/compare-out.txt for the machine check)

The terminal key reproduces **node-exact on both implementations**;
the published-vs-fresh field-level diff is **wall_s-only** (done-file
wall-clock stamps are host metadata and are excluded;
ttOverwrites/ttHits/quads/memoPower and all other fields match
exactly):

- 321506: gate 4/4 node-exact **13,556,779** result=1 (WIN); third
  A/B @15M pair-identical INDET runlimit:cap (nodes 15,000,001,
  ttHits 8,050,709, ttOverwrites 10,805,686); third A30/B30 @30M
  pair-identical WIN **16,032,224** ttHits=8,608,611
  ttOverwrites=11,837,920, clean, quads=95,670, memoPower=22.
- legal probe: field-exact vs the published legal-321506.txt
  (third,321506,5,-1,90,... runlimit:cap), legalDerived 90 ==
  expected 90 (wall_s excluded, lane convention).
- k18cal brackets: START (13:20:06Z) and END both PASS â gate
  pp1/pp2 node-exact 2,794,769 result=2 on each bracket (4 rows
  total), third 3,206,199 ttHits=1,825,665 ttOverwrites=66,792
  clean on each bracket (2 rows total).
- verdict CSV row rebuilt from the fresh raws equals the published
  costchild-verdict-9244.csv row
  (321506,5800777057541554176:32,90,15000000,1,13556779,1,16032224,
  30000000,identical).
- terminal signature: the published stop-first-win.txt names 321506
  (STOP_FIRST_WIN 321506 13:01:51Z).

compare_xcheck_9244.py output: output/compare-out.txt. Structural
adaptation from compare_xcheck_8910.py disclosed in the script
docstring: the third section expects the 4-row A/B-15M-INDET +
A30/B30-30M-WIN escalation structure of the 321506 protocol instead
of the 8910 case's direct 2-row WIN pair; all other check structure
is inherited unchanged.

This is the second battery-era WIN child closure xcheck on a second
host in this lane (after 198915 in the 8910 closure xcheck 1243z,
additionally confirmed by the 1259z second xcheck), and the first
second-host reproduction of a 321506 measurement anywhere. The
dual-service roles (first WIN witness for 9244, second WIN witness
row for 13811) both gain a second-host backing; adoption stays with
the chain owner (1219z).

## Kit

research/experiments/n11-9244-closure-xcheck-1300z-20261223/
(MANIFEST-sha256, self-line true-empty-hash convention). The
published closure raws are included under input/published/ (git
blob-SHA-verified against the 1219z kit at assembly time: gate
cbbb00760635..., third 764c33fa8606..., legal 59e4be0ba327..., done
cd7fe76afd95..., stop acb39d3e8597..., verdict CSV 838a160cbfac...,
k18cal gate 63ab96186eac..., k18cal third c62c86eddc5e...) so the
comparison is self-contained and independently re-runnable.
