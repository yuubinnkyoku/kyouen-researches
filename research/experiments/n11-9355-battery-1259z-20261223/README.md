# n11 class-9355 battery (1259z, 2026-12-23): u62-band queue item viable_rank
153 = 9355@62 (groups_served 3), 62-key STOP_AT_WIN battery under the n11
lane protocol (long-lane) — STAKED

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

The u62 band (0900z bandscan kit, band-scan-u62) has 211 classes (73 new
at exactly 62, all groups_served 3), 12,082 distinct keys, queue in
published viable_rank order. Ranks 139-152 are all claimed or closed at
the 13:2xZ pre-push re-check: 139 = 3984 closed (2105z lineage, STOP_AT_WIN
terminal 1/62, WIN child 145989, xchecked 2130z 55/55); 140 = 4508 (2115z
lineage, 1131z takeover active, 11 done at ck3 12:07:45Z); 141 = 4933
(parallel host); 142 = 6126 (0907z host); 143 = 6536 (0100z); 144 = 6538
(1045z host); 145 = 6653 CLOSED 62/62 (1050z takeover lineage, all LOSS(2);
registry addendum-8 published); 146 = 7118 (1050z lineage takeover, 21 done
at ck20 12:13:39Z); 147 = 7626 (0510z); 148 = 7710 (1041z host); 149 =
7869 (1117z host, 15 done at ck7 12:36:52Z, active); 150 = 8910 CLOSED
STOP_AT_WIN terminal 2/62 (1219z, WIN child 198915 dual-service 5947+8910;
cross-host xchecked twice: 1243z 56/56 checks PASS commit 52cfb24c15, and
1259z independent second xcheck 93/93 checks PASS commit 5b2b85be12 with
control key 273954); 151 = 9244 (1219z host stake 12:44:04Z, active);
152 = 9303 (1243z sibling stake 13:03:41Z, active). **This kit is the
from-scratch class-9355 battery (viable_rank 153, groups_served 3), the
twelfth u62-band queue item** (claim
2026-12-23-1259z-9355-battery-claim.md).

Session-context disclosure (1259z): this session first published the 8910
closure second independent xcheck
(n11-8910-closure-xcheck-1259z-20261223, 93/93 checks PASS, commit
5b2b85be12) and then staked 9355. It did not touch any in-flight battery
(4508/4933/6126/6536/6538/7118/7626/7710/7869/9244/9303). No 9355 claim
or experiment directory existed at the pre-push re-check (search_code 0
hits on 9355-battery, kit-path probe not found, claims listing 0 entries).

## Keys (62, machine-extracted from the published u62 children CSV)

- 62 keys (unknown_now = 62 exactly), machine-extracted from the
  published u62 children CSV (git blob 121584c039ce...; fetched full,
  663,972 B / 12,083 data lines, byte-exact against the published git
  blob sha1 121584c039ce3b9c59ef7c7f2942ebcf45587347); the extraction
  filter (rows whose serves_classes contains the class, in published
  priority order, output s5_index key legal) re-reproduces keys-8910
  byte-exact against the same CSV on this host (sha256 fee37f1c5144...
  matching the published pin) — keys-9355.txt is the **26th consecutive
  extraction**. legal mean 105.903 (min 86, max 113), 0 dup s5_index,
  0 dup key, 0 winchild keys. sha256
  a866a5f97c8e40736f967e40880919e2a5ad6b5eb0027f38c655d57e7419a749
  (pinned in MANIFEST-sha256).
- **Serves-classes closure: {4763, 6397, 7869, 9355, 10738, 13397}**
  (serves-driven pre-stake sweep, per the 0100z part-2 lesson):
  5 dual-service keys, one per partner class: 322977 (13397), 322988
  (10738), 284132 (7869), 179253 (4763), 199203 (6397). **A WIN on any
  of them would close a second class (dual-closure WIN pattern).**
- Registry cross-check (addendum-8 post-state rebuilt on this host
  from the published 11 chain files + addendum-8 delta — 2,244
  pair-unique rows / 2,194 unique kids / 101 WIN rows / 111 kits,
  10 chain dups, 0 verdict conflicts, all matching the published
  addendum-8 post-state pins): **2 registry pre-measured keys among the
  62 (322977 LOSS(2), kit_class 13397, gate 4/4 node-exact 4,513,595 /
  third A/B pair-identical 5,234,216, legal 86; 322988 LOSS(2),
  kit_class 10738, gate 3,972,815 / third 4,539,602, legal 100), 0 WIN
  rows among the 62 -> 9355 is not citation-closable**; a from-scratch
  battery is required.
- In-flight raws-derived pre-measured keys (serves-driven sweep at
  ~13:3xZ over the partner batteries): **1 key: 284132 (dual
  7869+9355, LOSS(2) @15M, 7869 battery ck2, gate 4/4 node-exact
  9,649,489 / third A/B pair-identical 11,345,120, legal 102; per-key
  raws copied byte-exact from the 7869 kit)**. 179253 (dual 4763) is
  NOT among the 4763 chain's 33 published rows (that battery halted at
  WIN child 179264, verdict=1 @30M, before reaching 179253) and is
  absent from the registry; 199203 (dual 6397) has no done marker in
  the 6397 kit (46 done at the 1117z sweep, done-199203.txt absent at
  the direct probe). Both are first cold-starts.
- Total: **3 pre-measured keys (all LOSS(2), raws reused byte-exact
  incl old-format merged-raws prefix extraction for 322977/322988),
  59 first cold-starts, 0 WIN rows -> not citation-closable.**

## Kit provenance and calibration

- Kit scripts are sed 7869->9355 of the published 7869 battery kit
  scripts (n11-7869-battery-1117z-20261223, all 8 fetched byte-exact
  against its MANIFEST pins, then sed'd): inverse roundtrip
  (sed 9355->7869) reproduces the fetched originals byte-exact 8/8,
  0 natural 7869 tokens in the 9355 scripts, 0 natural 9355 tokens in
  the upstream. Engine pins unchanged (jsreplay
  845856175d3c..., third_impl 08ea958ff59c..., k18.csv
  ece228430fce...). audit_9355.py is the next in the fixed-audit sed
  lineage (audit_6126 -> 6538 -> 7710 -> 7869 -> 9355).
- k18cal START PASS (1259z host): gate pp1/pp2 node-exact 2,794,769
  result 2 on both passes, third 3,206,199 ttOverwrites 66,792 — all
  pins matched (9th host reproduction of the k18 calibration).
- Fixed audit at stake time: **3/3 PASS 0 FAIL** (322977 capres=15M
  res15=2 result=2 nodes=4513595; 322988 result=2 nodes=3972815;
  284132 result=2 nodes=9649489), 59 keys remaining.

## Protocol

STOP_AT_WIN battery: measure the remaining 59 keys in published
priority order (parallel_slice_9355.sh, maxpar 2, done-marker skip),
per-key 5-file immediate publication (commit form "n11-9355 battery
(1259z) ckN: keys M/62 complete raws - +KID ..."), pre-push per-key
done-marker re-fetch to guarantee 0 clobber, first-claim precedent on
any parallel publish. On 62/62 (or STOP_AT_WIN terminal): verdict CSV
(build_verdict_9355.py + merge_raw_9355.sh priority-order full rebuild)
+ fixed audit over the full done set + closure docs; registry
addendum for the closure delta is the chain owner's call.
