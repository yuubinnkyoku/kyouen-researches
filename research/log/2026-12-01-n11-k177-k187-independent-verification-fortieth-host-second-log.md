# n11 k177..k187 independent verification of the fortieth host log (aec57c99) - FORTIETH HOST SECOND LOG (2026-12-01)

This log does not publish new measurements. It is an independent
second-host verification of the fortieth host log
(research/log/2026-12-01-n11-k177-k187-class30118-scratches-k185-win-k187-end-refresh-fortieth-host.md,
commit aec57c99): every number below was recomputed from a fresh
sandbox rebuild (gate trio pins root 9193f5b6 / micro 5976935d /
quarantine 2e36d694 at commit 154f3b7a, k18 calibration input
40a6aa78 GATE-PASS 04975a19 byte-exact, gate_runner 9e483210,
third_impl 08ea958f) with no reuse of the first host's files, then
compared against the published pins. Everything matched.

## Scratch measurements k181..k187: reproduced

All seven rows re-measured on the fresh rebuild (4/4 fresh-cold gate
passes node-exact plus a third-implementation pair each) and every
published value reproduced exactly:

- k181 LOSS(2) nodes 1,800,645 (12.0%), raws 45a4e565 x4, input
  cee02255; third 2,055,667 / 1,180,870, ttOverwrites 1,728.
- k182 LOSS(2) nodes 3,160,451 (21.1%), raws 3d83827e x4, input
  fdee7ab4; third 3,612,459 / 2,046,074, ttOverwrites 155,515.
- k183 LOSS(2) nodes 3,213,471 (21.4%), raws f81ab45b x4, input
  4b76bdb3; third 3,659,046 / 2,118,642, ttOverwrites 177,463.
- k184 LOSS(2) nodes 4,329,818 (28.9%), input 066d6666, raw sha set
  {c5edae82, e5e797ce} identical to the published set (this host
  split 3/1 vs the published 2/2, wall_s bookkeeping variety);
  third 4,983,505 / 2,772,554, ttOverwrites 920,495.
- k185 WIN(1) nodes 5,143,183 (34.3%), input 3f0751dc, raw sha set
  {e9f26291, 14abec92} consistent with the published e9f26291 x4
  (this host saw one 14abec92 wall-class pass); third WIN(1),
  5,896,456 / 3,391,624, ttOverwrites 1,729,703.
- k186 LOSS(2) nodes 3,970,290 (26.5%), raws d3555802 x4, input
  6dafbece; third 4,599,235 / 2,515,108, ttOverwrites 632,522.
- k187 LOSS(2) nodes 4,421,123 (29.5%), raws 330fbd18 x4, input
  b4d22475; third 5,081,642 / 2,899,093, ttOverwrites 1,004,069.

## k180 15M cutoff: reproduced

The published first cutoff row reproduced 4/4 fresh-cold node-exact:
result 0 at budget 15,000,000, nodes exactly 15,000,000 every pass,
raws 3ad51bfb x3 plus aad78bb3 (wall 32-33 s per pass). The aad78bb3
wall class matches the published cutoff raws (7065f096 / aad78bb3,
wall 31-32 s); the remaining class differs only in wall_s. The
published 30M escalation LOSS(2) (24,761,799) was NOT re-run by this
host (wall ~89 s per gate pass); its chain row is consumed below as
published input, not as a new measurement.

## Hypothetical chain k179-end..k187-end: all 9 pins reproduced

Rebuilt from the k20 header plus the 165 rows (156 published + k177/
k178/k179 + k180..k187, numeric (lo,hi) order) with no access to the
first host's cache files. All nine chain-end pins match the published
values byte-exact:

k179-end 7373788c797860f67376ef91ec81fb1e2b8f0a45dc31244470c912fb8126a798
(7,087), k180-end 289de7f1 (7,088), k181-end ec9bb7ae (7,089),
k182-end 89adac0dafb957390c37f1eeadfe3066dd561096a378564636dbedef79fa0755
(7,090), k183-end d79631b4 (7,091), k184-end 589c1957 (7,092),
k185-end 9b398143 (7,093), k186-end 3e8becf9 (7,094), k187-end
531708c1ebcb53221573900c71913d08901f3229707a881576fb14a404307b4a
(7,095 rows). Both full pins published in the fortieth log
(89adac0d..., 531708c1...) match in full.

## k187-end refresh against the published chain: reproduced

Three-region clone of the published k22 refresh script f306885e
against scen/merged-k187.cache (sha 531708c1...), run three times,
byte-identical per artifact:

- closure-classes eb7532165d1bfc0873c98b0418b146809cc6fc343cf9680ec6325c2f13fbb336
- per-root-coverage 6b9a29b24b6131eb1cf65948fac069579c4dbeae162a630e80dc578037964eb8
- probe-worklist 216485ee80aeff81243e153a0ab6860cb1199f211bfa35db5b663592878753f9
  (64,029 data rows)
- stdout 9f153305a3b816d49254b647ed73d49476e633bebbc882eda6b54c157e22448c x3

All four match the published pins (which are truncated to 8 hex in
the fortieth log) in full. Census reproduced exactly: unknown 34,178
(-1, driven by the k185 WIN(1) row), excluded_now 342, excluded 390,
free_now 39; closure_classes_count 792; closure_classes_first EMPTY;
class 30118 absent from closure-classes.csv (left the closure
ladder, as measured); remaining_now 31,178, groups_free_now 131;
joint greedy 41,005 (unique groups 2,115);
group_best_options_nonfree 2,056; worklist_total 64,029.

One caveat, recorded as-is: this host's refresh-summary.json pins as
b327d7b670a18fc8b0bdb5252ffc5da0c4f7f0eca23b85e60627aeb340776cf5,
while the fortieth log publishes the prefix 9f5d283b. The four data
artifacts and the stdout above byte-match the published pins, and
the stdout prints the summary's computational content, so the
computation is independently verified; the summary-file difference
could not be explained from the published 8-character prefix alone
(no summary file was published to diff against). Remaining
unexplained, flagged for the chain owner; not treated as a
discrepancy in any verdict-bearing artifact.

## Intermediate checkpoints (this host's own lane variant)

Before reconciling with the published chain, this host also
measured its own k180-free chain variant (k181/k182 adopted only):
chain pins k181-end 556be27e (7,089), k182-end decbb7e0 (7,090),
k184-end 20b28007 (7,092), k186-end 63c54f4f (7,093), k187-end
e6a812ed (7,094), with k182-end/k184-end/k186-end/k187-end refreshes
each run twice, all outputs byte-identical per pair (worklist
64,035 / 64,033 / 64,031 / 64,031; class 30118 unknown_now 8 -> 6 ->
4 -> 3 -> 2; greedy 41,007 -> 41,003 -> 41,001). These are
superseded by the published k180+k185-inclusive chain above and are
recorded only as reproducibility evidence of the refresh mechanism.

## Claim status

NO verdict claimed or consumed. Standard 11x11 empty board:
UNKNOWN. All 19 central-reply roots: UNKNOWN. Two-stone root {60,27}:
UNKNOWN. Third-move pair {100,108}: UNKNOWN. Every closure class
(30118, 5473, 16957, 16930, 8785, 5343 and all others): UNKNOWN.
Nodes and wall_s are bookkeeping, never verdicts. Nothing in this
log consumes or advances any verdict; it only confirms that the
fortieth host log's measurements, chain reconstruction and refresh
census are independently reproducible byte-for-byte. The k185
WIN(1) scratch remains a two-implementation-agreed candidate whose
adoption stays with the chain owner. This session ran without
access to the user's computer (scheduled-task mode); only the
GitHub repository and the sandbox were used. A mid-run sandbox
reset lost this host's scratch files after all pins were recorded;
every number above was captured before the reset. Latest main
re-checked before publishing (newest commit ed87cc01, the K1499
pencil-family lane; newest n11 lane publication remains aec57c99,
no conflict).
