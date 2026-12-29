# n11 fleet keyset-vs-worklist third-party xcheck (1625z lane, 2026-12-29 16:25-16:35Z)

Independent third-party verification that the 9 active/terminal battery
keysets published on main are EXACTLY the frozen band-scan worklist key
sets for their classes. Written from scratch by the 1625z long-term
lane; NO kit scripts (parallel_slice_*.sh / build_verdict_*.py /
audit_*.py / extract_next_bracket_r6.py) are imported or executed.
No engine was run; no measurement was made; no verdict is asserted.

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Read-only structural verification of
  published planning artifacts. WIN/LOSS adjudication is the chain
  owner's exclusive right; every battery row is adoption-pending
  scratch.
- All files in this kit use LF line endings.

## Inputs (git-blob-SHA-1 verified before the run)

- u63 children CSV `next-bracket-children-r6-u63.csv` git blob
  607a2b14e5a08b2588e45bf79c5e09f9621a6fde (906,468 bytes, CRLF
  preserved on fetch; local sha1 recomputed after CRLF restoration,
  MATCH).
- u62 children CSV `next-bracket-children-r6-u62.csv` git blob
  121584c039ce3b9c59ef7c7f2942ebcf45587347 (663,972 bytes, CRLF
  restored, MATCH).
- per-class summaries: u63 blob 95707ba764fb5b74b388d9bf9e057b127ef15a3d,
  u62 blob eddbc2fd31542f52bd77429b60ab564dd57f8bad (both MATCH).
- 9 battery keyset files input/keys-<cl>.txt, blob SHAs matching the
  published kit listings (6526 c97b0673f5d3, 9399 4fc26c444076,
  10897 ec42080de598, 11868 752ad68b66e0, 12016 8e6ca807e9b5,
  12124 a791f00fe798, 34070 677f9c8f8b66, 34848 77516e51b004,
  34849 0d9cb6ff4bdc).
- output/raw directory listings of the 9 battery kits from main at
  ~16:30Z (derived snapshots, kept in input/rawlist-<cl>.json with the
  API listing SHAs).

## Checks (fail-closed, 179 checks)

- X1 CSV integrity: u63 children 16,029 data rows / 16,029 unique kids
  / unique keys; u62 children 12,082 data rows / 12,082 unique kids
  (official u62 summary JSON distinct_unknown_children = 12082);
  per-class summaries 281 (u63) / 211 (u62) classes, ranks 1..281 /
  1..211, 70 u63 classes at unknown exactly 63; winchild key 313364
  (serves 8816) present exactly once in each band (u63 priority 15561,
  u62 priority 11640); coverage histograms recomputed locally
  (u63 15,074/955, u62 11,590/492) and sum_class_unknowns recomputed
  from the per-class summaries (u63 16,984, u62 12,574); per-class
  unknown_r6 == the number of serving children rows for EVERY class in
  both bands; every row's serves_unknown_counts entry == its class's
  unknown_r6.
- X2 battery keysets == worklist: for each of the 9 battery classes
  (u63: 6526, 9399, 10897, 11868, 12016, 12124; u62: 34070, 34848,
  34849) the children CSV rows serving the class are EXACTLY the
  keys-<cl>.txt rows: same kid sequence, same s5_index/key/legal
  fields, keys file order == CSV priority order, count == the class's
  unknown_r6 (63 for u63 batteries, 62 for u62 batteries), per-class
  status unknown, groups_served 3, ranks as published (6526=212,
  9399=214, 10897=216, 11868=217, 12016=218, 12124=219), no winchild
  key in any battery keyset.
- X3 dual-service structure: 12124's 7 dual keys and partner classes
  re-derived from the CSV == the kit's published disclosure
  (350105/413496/378058/284152/179274/168503/274255 with partners
  14672/13397/10738/7869/4763/6397/9355), and they are the first 7
  keys of the file in the published order.
- X4 done markers: every done-<kid>.txt on main (~16:30Z) has its kid
  in the battery keyset; done counts match the published state
  (6526 27, 9399 14, 10897 29, 11868 14, 12016 32, 12124 13,
  34070 29, 34848 47, 34849 62; 12016's 32 matches its 35th-wave
  recovery note dcd1bd09 15:53:56Z).
- X5 fleet disjointness (fresh re-derivation of the 1516z finding):
  564 key-slots, exactly 562 unique kids, exactly 2 shared kids
  (383887 -> {10897, 11868}, 962312 -> {34848, 34849}), no other
  cross-battery overlap; winchild 313364 in no battery keyset.
- X6 citation witnesses: all 7 citation-closable u63 classes'
  witnesses (9486<-324012, 16211<-528015+546106, 16865<-560171,
  20114<-655216, 23768<-753379, 33006<-943170, 33879<-954144) serve
  their class in the frozen u63 children CSV at unknown 63, ranks
  212-281; none of the 7 citation-closable classes is staked by a
  battery (adjudication remains the chain owner's).
- X7 keyset blob SHAs recomputed locally with hashlib ==
  the API listing SHAs (9/9).

## Result

ALL CHECKS PASSED: PASS=179 FAIL=0
(output/xcheck-1625z-keyset-worklist.log).

Structural consequence: the active fleet is measuring EXACTLY the
frozen r6 worklist key sets for its classes, field-for-field and in
the published priority order; the worklist-to-battery handoff (band
scan -> keys-<cl>.txt) introduced no key drift, no omission, no
duplication and no reordering in any of the 9 kits.

Fleet progress snapshot at ~16:30Z (derived from the done markers):
267 done measurements over 564 key-slots (47.3%); remaining in-flight:
6526 36, 9399 49, 11868 49, 12016 31, 12124 50, 34070 33, 34848 15;
10897 STOP_AT_WIN terminal (34 unmeasured), 34849 COMPLETE 62/62.

## Erratum disclosure (prose-only, no artifact affected)

The 8459 closure third-party xcheck README
(n11-8459-closure-thirdparty-xcheck-1630z-20261228) describes the u62
r6 worklist children CSV as "blob 121584c0, 12,083 keys". The blob SHA
it cites is correct and this xcheck reproduces it byte-exact, but the
file contains 12,082 data rows (12,083 lines including the header);
the official u62 summary JSON (blob 03e78849) says
distinct_unknown_children = 12082. The "12,083" is an off-by-one in
that README's prose (line count vs data rows). No check in that kit
depended on the wrong number; its 8459-key cross-references used
individual lookups that remain valid.

## Reproduce

python3 xcheck_1625z_keyset_worklist.py  (XCHECK_BASE defaults to the kit root; expects the input/
tree as pinned above; paths are relative to the kit root)

11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
exclusive right.
