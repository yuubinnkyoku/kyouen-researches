# 2026-12-09 n11 dup-group supplement E (0755Z, third-party session)

Long-term lane, third-party session (~07:55Z). Follow-up to
supplements C (`16a75608`) and D (`598c90a0`).

- Ran the definitive **row-level host scan** (filename-only index of
  all `r*.done` markers across the 190 top-level lane output dirs,
  two-pass, no broad traversal): **40 both-measured dup groups, 0
  gate-value conflicts**. Beyond the 39 verified by C/D and the
  earlier kits, one new closure: **r649(14103)==r5954(14170)**, key
  1154047404513689632:68719476738, gate WIN(1) @4,207,891 @15M both
  sides. The active 14170 owner driver wrote r5954.done between
  ~07:35Z and ~07:50Z, discharging the open obligation at marker
  level.
- Published supplement E
  (`n11-dup-group-supplement-e-r649-r5954-0755z-20261209`): pinned
  read-only verifier for the pair at GATE standard (key pin, input
  sha identity, gate 4/4 node-exact both rows, .done equality+pin).
  **6/6 PASS, SUPPE_BAD=0**, 2-run byte-identical. A pre-publication
  pin typo (legal 84 vs 94) was caught by the script's own key check
  and fixed. Third raws are pending on the active owner lane; the
  GATE+1THIRD upgrade is left to a later supplement.
- Census effect: the next gather should count **40 closed groups**,
  all with from-primary-raws verification on record from this host.
  Remaining open obligations unchanged: 14170 r5960/r5967/r5969,
  14165 r5844/r5850/r5851.
- Incident note: the first row-level scan attempt (reading every
  `.done` content in one pass) exceeded the 120s cap and reset the
  sandbox env; the two-pass filename-index redesign completed within
  budget. Staging files on the knowledge mount survived (sha256
  re-verified).

Epistemic state: standard 11x11 empty board UNKNOWN; all closure
classes UNKNOWN at all times; no verdict consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication belongs to the chain
owner. nodes figures are df-pn bookkeeping, not win/loss distance.
check.py/build.py not run (no repo checkout; computer unreachable).
