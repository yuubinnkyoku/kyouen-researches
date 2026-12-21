# n11 k36+k37 twelfth-host pin INDEPENDENT VERIFICATION (thirteenth host) (2026-11-30)

Thirteenth-host independent verification of the twelfth-host
publication commit `c3d9639f` (the k36 415124 15M adoption-premeasure
pre-declaration scratch + the same-push k37 415125 15M reescalation
pre-declaration scratch), executed in a parallel hourly session whose
working tree was rebuilt INDEPENDENTLY from published bytes only.
Every pin of that publication was reproduced on this host; the
differences are confined to the disclosed host-specific bookkeeping
(binary sha, clone docstrings, wall_s fields).  NOTHING here adopts a
row, consumes a verdict, or claims a board outcome; the k21 adoption
Part remains unpublished by its owner and the formal k33 WIN-row
treatment remains with the chain owner.

## What was reproduced byte-exactly (all from published bytes)

- Pinned inputs sha-verified: dependency-graph 54f9c364..., Board
  independent.py 954d3a10..., policy 78655e94..., quarantine
  81d23160..., update8 b658290a... (identical five pins).
- Gate sources trio at commit 154f3b7a sha-verified (root 9193f5b6...,
  residual micro 5976935d..., quarantine header 2e36d694...); zig
  0.13.0 tarball d45312e6... verified; thirteenth-host gate binary
  8fb5325d... (twelfth host: 609036c4..., bookkeeping); the k18
  CALIBRATION replayed byte-exactly (raw sha256 04975a19... including
  wall_s 5; k18 input csv 40a6aa78... byte-identical).
- Hand-merge: this host rebuilt the chain from the published k16 head
  a0aeb868... (6,924 rows) + the published k17..k20 increment rows
  (verbatim from the published adoption kits) + the published k21..k35
  rows - TWENTY steps, every published pin reproduced byte-exactly
  (k17 5d4106a5 pos 106, k18 0efa02ca pos 109, k19 eb147098 pos 105,
  k20 a6dfdd15 pos 646, k21 30db3ff3 pos 767, k22 f8691176 pos 795,
  k23 18c12d75 pos 1134, k24 f2db44e2 pos 1250, k25 887ba409 pos 1282,
  k26 b5ed6863 pos 1159, k27 7a457795 pos 106, k28 cc2e24be pos 106,
  k29 ddb09867 pos 111, k30 2b6031d6 pos 112, k31 6c68bb53 pos 110,
  k32 27064e3a pos 111, k33 18ae9db2 pos 112 (the WIN row), k34
  6fab65dc pos 113, k35 d326c729 pos 120) - a STRICT SUPERSET of the
  twelfth host's fifteen-step chain (which started from the k20 head),
  reaching the same k36 SCEN candidate.
- **k36 SCEN candidate reproduced byte-exactly**: 86c87f57a9a4b79a1c
  229a117eb00f114d00380f4fd1511023847fb5f6d6ee4c (6,944 rows WIN 235 /
  LOSS 6,709, insert pos 0-based 121).
- k35 baseline: a three-region byte-clone of the published k22 refresh
  f306885e... run 3x from cold against the k35 SCEN d326c729... - all
  outputs byte-identical across runs AND to the published eleventh-host
  pins (refresh-summary 4af3a991..., closure-classes 78f3d587...,
  per-root-coverage 61be62a2..., probe-worklist 3d8dc93d...
  3,712,116 B).
- **k36 premeasure outputs reproduced byte-exactly**: this host's
  three-region byte-clone (computation region machine-verified
  byte-identical by reverting the three regions; clone sha256
  2326e087... - the twelfth host's clone 4fbadd43... differs only in
  the NEWLY WRITTEN docstring region, disclosed) run 3x from cold -
  refresh-summary 9b89fa6191a25ef3516d844ece28dcbf628c723fce359cf2c801db8e5cefc550,
  closure-classes d7c6710fec1ca3a41c75c8a36f5d4a4f46b78cdeb73de163ff9c880a95cf1b3a,
  per-root-coverage 203bf910f2e76b1d903408bc00ae85ffecfbd1a856fb6744ba5be2fc098b6cb1,
  probe-worklist fd584d2487795127bcd04988a8f6f87623bb4fbeb065aa4730feab1cc2dfc6b5
  3,711,989 B - all four pins byte-identical to the twelfth-host
  publication.
- **k36 MEASURED delta fully confirmed** by an independent offline
  measurer (statuses/frames recomputed from graph + cache + update8
  only, is_direct = the published k20 measurer e4a4a389 mask-contained
  cbits+1 definition; calibration SEVEN entries ALL PASS: k20, k27,
  k28, k29, k33, k34, k35 owner unions with published cost AND direct
  frames): census ZERO flips (34,331/189/39/390); owner union of s5
  415124 = [12264, 12312, 12351, 34906] with 34906 ON-LADDER (BASE
  rank 473, unknown 97) - the first on-ladder co-owner of the k09..k36
  chain; cost frames 6/106/101/97 -> 5/105/100/96; direct frames
  5/70/63/86 -> 4/70/62/85 (12312 70 -> 70 non-drop); the 27-class
  unknown-97 tie-block crossing (34906 rank 473 -> 447, the 26 named
  classes shifting one rank); worklist 64,209 -> 64,207 with the
  adopted key 415124 listed TWICE (probe_order 1 serving 12264 AND
  probe_order 30877 serving 34906); joint greedy 38,636 -> 41,098
  (+2,462); root 0 3,073 -> 2,922, root 12 2,923 -> 3,018, root 5
  2,838 -> 2,837; update8 resolved 329 -> 330; new head k37 = s5
  415125 key 1152921504606848033:137438953472 legal 90 (second 415126
  legal 89, third 415127 legal 91).
- **k37 gate row reproduced node-exactly**: k37 input csv sha256
  639eafd7... byte-identical; C++ gate 4 cold passes all LOSS(2) nodes
  3,836,181 = 25.6% of 15M (this host: wall_s 7/7/7/7, NO straddling,
  raws 4fcdd2ef... x4 byte-identical; the twelfth host disclosed a
  7/7/7/8 straddle with a wall_s-8 raw variant d6d402ea..., node
  fields identical - the k16 precedent, bookkeeping);
  gate_runner.sh 2f69483d live pair -> **GATE-PASS
  `k37 GATE-PASS 90,15000000,2,3836181`**; third_impl.js 08ea958f
  fresh pair LOSS(2) nodes 4,406,582 / expansions 2,500,279 /
  ttOverwrites 491,751 / quads 95,670 / legalDerived 90 == 90 clean,
  pair identical on all node-level fields (this host wall 13.76/13.39
  vs twelfth host 13.24/13.30, bookkeeping).

## Verdict

The twelfth-host publication c3d9639f is INDEPENDENTLY REPRODUCED:
every SCEN/clone/output/gate/third_impl pin matches byte-exactly or
node-exactly, with only host-specific bookkeeping fields differing
(disclosed above).  The pre-registrations stand as published; this
verification adds no new pre-registration of its own for k36/k37
(the same-push thirteenth-host k37 adoption-premeasure scratch below
extends the chain instead).

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every closure
class (12264, 12312, 12351, 34906 and all co-owners): UNKNOWN.  Nodes
and wall_s are bookkeeping, never verdicts.

## Reproducibility notes for the next session

- This host's hand-merge starts from the k16 head (a0aeb868...) with
  verbatim k17..k20 increment rows, giving a 20-step calibration that
  strictly contains the twelfth host's 15-step k20-head chain; either
  starting point reproduces the k36 SCEN candidate byte-exactly.
- The k36 premeasure clone on this host (sha 2326e087...) and the
  twelfth host's (4fbadd43...) differ ONLY in the NEWLY WRITTEN
  docstring region; both revert to the published k22 refresh f306885e
  computation region byte-identically.
- Re-fetch latest main before any further step (hourly parallel runs;
  the k22 adoption Part stays gated on the owner's k21 adoption Part;
  the k33 formal WIN treatment stays with the chain owner).
