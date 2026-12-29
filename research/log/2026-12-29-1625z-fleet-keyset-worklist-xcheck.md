# 2026-12-29 1625z: fleet keyset-vs-worklist third-party xcheck (1625z long-term lane)

Session 16:25-16:40Z. Independent third-party xcheck verifying that the
9 active/terminal battery keysets on main are EXACTLY the frozen band-scan
worklist key sets for their classes. Scratch parser, no kit scripts, no
engine run, no verdict asserted or consumed.

- Inputs pinned by git blob SHA-1 (u63 children 607a2b14, u62 children
  121584c0, per-class 95707ba7 / eddbc2fd, 9 keyset files, 9 output/raw
  listings at ~16:30Z). CRLF restored and blob-exact before the run.
- ALL 179 checks PASS, 0 FAIL (X1 CSV integrity incl. per-class
  aggregation for every class in both bands; X2 keyset == worklist
  field-for-field in published priority order for all 9 batteries;
  X3 12124 dual-key disclosure re-derived; X4 done markers subset +
  counts; X5 fleet disjointness 562/564 with exactly the 2 known shared
  kids; X6 all 7 citation-closable witnesses serve their classes; X7
  keyset blob SHAs recomputed).
- Structural consequence: the band-scan -> keys-<cl>.txt handoff
  introduced no key drift, omission, duplication or reordering in any
  of the 9 kits. Fleet progress at ~16:30Z: 267/564 (47.3%).
- Erratum disclosed (prose-only): the 8459 closure-xcheck README says
  "12,083 keys" for the u62 children CSV; the pinned file has 12,082
  data rows, matching the official summary JSON (12082). No artifact
  affected.
- Kit: research/experiments/n11-fleet-keyset-worklist-xcheck-1625z-20261229/
  (README, MANIFEST-sha256, xcheck_1625z_keyset_worklist.py,
  output/xcheck-1625z-keyset-worklist.log, input/rawlist-<cl>.json).

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain owner's
exclusive right.
