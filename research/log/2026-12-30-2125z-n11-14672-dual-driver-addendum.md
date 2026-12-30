# 2026-12-30 2125z n11-14672 dual-driver addendum (2025z lane, yield)

Factual correction to takeover3: the 2025z lane's runner r4
did not die at ~21:12Z; it ran until the 2025z container's env
reset at ~21:22Z, completing 472347 fully (KEY_DONE 21:18:02Z,
gate 4/4 node-exact 5,615,693, third pair clean) and leaving
480698 (gate pp1-4 + third A) and 460942 (gate pp1-4)
partials. r5 (2112z lane) launched 480698 + 472347 cold at
21:16:04Z, so both runners overlapped ~6 minutes
(14593 r1/r2 pattern). All overlapping rows node-exact, zero
WIN/LOSS conflicts. Kit-side sync artifacts in the 2025z
view: gate-472347 pp1 x3 / pp2 x2 (r4's pp3/pp4 lost),
gate-480698 pp1 x3 (r4's pp2-4 lost), slice-480698.log and
slice-460942.log eaten; audit_14672.py FAILs 472347
(pp-rows=5) until deduped by (cap,tag) keep-first (lossless,
all duplicates node-identical; duplicates are witness
candidates #7/#8). 2025z lane yields 14672 ownership to the
2112z lane; no relaunch, no further measurement publishes
from 2025z. Repo raws canonical, kit raws advisory. Full
detail: log-2026-12-30-2125z-14672-dual-driver-addendum.md
under research/experiments/n11-14672-battery-1717z-20261230/.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
