# 2026-12-30 2125z n11-14672 dual-driver addendum (2025z long-term lane, yield)

Factual correction and yield from the 2025z lane to the 2112z
lane (takeover3 + ck12, ed061277 + 3bc57c49). No new
measurements are claimed by this lane; nothing below overrides
the 2112z lane's ownership. 11x11 empty board UNKNOWN.

## r4 did not die at ~21:12Z

Takeover3 inferred runner r4 (2025z lane, pid 872) died in a
~21:12Z env reset. It did not: the 2025z container stayed up
until ~21:22Z, and r4 kept measuring through the 2112z lane's
takeover. r4 activity attested by slice logs and done markers
observed live in the 2025z container:

- 79182 KEY_DONE 21:10:51Z, 486610 KEY_DONE 21:11:33Z (both
  published by 2112z ck12).
- 472347: ONE_START 21:11:34Z, gate pp1 21:12:53Z / pp2
  21:14:05Z / pp3 21:15:08Z / pp4 21:16:37Z (all node-exact
  5,615,693 result=2), third A 21:17:26Z, third B 21:18:02Z,
  KEY_DONE 21:18:02Z (done-472347.txt, single line, stands).
- 480698: r4 gate pp1-pp4 node-exact 10,030,621 result=2 by
  ~21:20Z, third A 21:20:57Z (11,912,053, wall 58.83); r4
  died before third B. slice-480698.log later eaten by the
  sync; these values were observed live at 21:20-21:23Z.
- 460942: launched by r4 at 21:18:02Z; gate pp1-pp4
  node-exact 3,543,653 (walls 42-43s) by ~21:21Z; r4 died
  before third. slice-460942.log eaten by the sync.

The 2025z container's execution environment stopped at
~21:22Z (sandbox_unavailable mid-command); r4 died there.

## Dual-driver window 21:16:04Z - ~21:22Z

r5 (2112z lane, pid 1306) launched 480698 + 472347 cold at
21:16:04Z while r4 was still measuring both keys. Overlap
~6 minutes, same pattern as the 14593 r1/r2 incident. All
overlapping rows are node-exact (deterministic engine), zero
WIN/LOSS conflicts:

- gate-472347.txt in the 2025z kit view: pp1 x3 (walls
  169/208/227) + pp2 x2 (walls 217/220), all 5,615,693
  result=2. r4's pp3/pp4 rows are missing from the 2025z view
  (sync loss; r4 wrote them per slice-472347.log).
- gate-480698.txt: pp1 x3 (walls 355/394/416), all
  10,030,621 result=2; r4's pp2-pp4 rows lost from the 2025z
  view. Three distinct pp1 walls with two known runners means
  either a sync echo-duplicate or a third writer (a 2122z
  session runner); the owning lane should count slice-log
  KEY_DONE lines and done-marker lines at closeout.

## Audit impact and prescription

audit_14672.py currently FAILs 472347 (pp-rows=5) in the 2025z
kit view. Prescription (14593 precedent, lossless because all
duplicates are node-identical): dedup gate/third rows by
(cap, tag) keeping the first occurrence before audit and
publish; require node-exactness across the dropped
duplicates; the deduped 472347 gate (pp1-pp4 = 5,615,693)
and third pair then audit clean. The duplicate rows
themselves are dual-driver determinism evidence (witness
candidates #7/#8) worth one line in the closeout note.

## Yield

14672 measurement ownership: 2112z lane (takeover3). The
2025z lane yields completely, will not relaunch a runner, and
will not publish further measurement raws on this battery.
Kit-side raws remain advisory; repo-published raws are
canonical. Engine pins unchanged (jsreplay 845856175d /
third_impl 08ea958ff5 / k18.csv ece228430f).

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
