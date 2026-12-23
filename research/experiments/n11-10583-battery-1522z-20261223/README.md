160 = 10583@62 (groups_served 3), 62-key STOP_AT_WIN battery under the n11
lane protocol (long-lane) — STAKED

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

The u62 band (0900z bandscan kit, band-scan-u62), queue in published
viable_rank order. Ranks 139-159 are all claimed or closed at the
15:4xZ re-check: 139 = 3984 closed; 140 = 4508 (2115z); 141 = 4933
(2350z); 142 = 6126 (0907z); 143 = 6536 (0100z); 144 = 6538
(0247z/1045z); 145 = 6653 closed (1050z); 146 = 7118 (0900z);
147 = 7626 (0510z); 148 = 7710 (1041z); 149 = 7869 (1117z lineage,
now the 1400z host); 150 = 8910 CLOSED (1219z); 151 = 9244 CLOSED
(1219z); 152 = 9303 (1243z); 153 = 9355 (1259z lineage); 154 = 9463
CLOSED (1330z); 155 = 9492 CLOSED (1300z, STOP_AT_WIN terminal 4/62,
WIN child 199163, closure f57bd59aee); 156 = 9496 (1423z, active);
157 = 9498 (1400z stake 87c7cf5cab); 158 = 9609 (1300z stake
ed8f62b7d7); 159 = 10502 (1523z stake a744683b58, ck1 4/62 at
15:39:05Z). **This kit is the from-scratch class-10583 battery
(viable_rank 160, groups_served 3), the fourteenth u62-band queue
item** (claim 2026-12-23-1522z-10583-battery-claim.md).

Session-context disclosure (1522z): this session started at 15:22Z
with the main tip re-checked before any work. The 1522z instance
first prepared rank 159 = 10502 through runner launch, then detected
the 1523z host's stake (a744683b58, 15:33:18Z) at the pre-push tip
re-check, killed its runner (22 s uptime, 0 raws published), and
yielded 10502 (yield log 2026-12-23-10502-battery-1522z.md, commit
ae0a163f20). The active batteries (9496/1423z, 9609/1300z,
7869/1400z, 9498/1400z, 10502/1523z) are foreign-owned and were not
touched. Pre-stake re-checks (15:41Z-15:52Z): search_code 0 matches
for n11-10583 and for 10583-battery anywhere; 0 mentions of 10583
in the last 20 commits; no 10583 claim or experiment directory
existed.

## Keys (62, machine-extracted from the published u62 children CSV)

- 62 keys (unknown_r6 = 62 exactly), machine-extracted from the
  published u62 children CSV (git blob 121584c039ce...); the
  extraction filter re-reproduces the 1523z-published keys-10502.txt
  byte-exact against the same CSV on this host -> **keys-10583.txt
  is the 32nd consecutive extraction** (cross-host: the 10502 keys
  were extracted byte-identically by both hosts, sha256
  fb438e3d56f7...). legal mean 105.306 (min 86, max 113), 0 dup
  s5_index, 0 dup key, 0 winchild keys. sha256
  97f38769195886e8d385b0198865f0eecc559eaaa51efba621b72dbb60069c57
  (pinned in MANIFEST-sha256).
- **Serves-classes closure: {4596, 6345, 7710, 9303, 10583, 13248,
  14620}**; 6 dual-service keys: 222332 (6345), 322347 (9303),
  348583 (13248), 272644 (7710), 166839 (4596), 372486 (14620).

## Registry cross-check (pre-measurement)

- Addendum-8 post-state rebuilt on this host from the published 11
  chain inputs (base + addendum 1450z/1500z/add3-1650z/add3-1720z/
  add4/add5/add6/add7 + costchild-verdict 16246/6653) = **2,244
  pair-unique rows / 2,194 unique kids / 111 kits, 10 in-chain dups,
  0 verdict conflicts** (104 WIN rows = 101 pair-unique WIN after
  the 10 dups; identical to the published addendum-8 post-state
  pins). Plus the four freshest closure verdict CSVs (8910: 2 rows
  1 WIN; 9244: 2 rows 1 WIN; 9463: 5 rows 1 WIN; 9492: 4 rows
  1 WIN) -> projected post-state 2,257 pairs / 2,207 kids / 105 WIN
  / 115 kits.
- Intersection with the 62 keys by kid across ALL kit classes:
  **1 registry row: 348583** (dual-service 10583+13248; LOSS(2) @15M,
  addendum-chain row, kit n11-13248-battery-0704z-20261219),
  **0 WIN rows** -> **10583 is not citation-closable**; a
  from-scratch battery is required.
- In-flight sweep of partner kits: **272644 IS measured** in the
  7710 kit (n11-7710-battery-1041z-20261223; done marker + per-key
  raws published: gate 4/4 node-exact 3,115,514 result 2 @15M,
  third A/B pair-identical, legal match) and **322347 IS measured**
  in the 9303 kit (n11-9303-battery-1243z-20261223; done marker +
  per-key raws published: gate 4/4 node-exact 5,176,413 result 2
  @15M, third A/B pair-identical, legal match) -> per-key raws
  (4 files each) copied byte-exact (git blob sha1 verified 8/8 on
  both keys). 348583 has only done+legal raws in the 13248 kit
  (0704z-20261219, pre-per-key-raw convention; no gate/third
  raws) -> NOT reusable; re-measured from scratch in this battery
  against its registry LOSS(2) row (agreement = cross-kit
  confirmation, disagreement = WIN/LOSS conflict to escalate).
  No 4596/6345/14620 battery kits exist. **2 pre-measured keys
  (both LOSS(2), raws reused byte-exact) + 60 first cold-starts
  (including the 348583 fresh re-measure).**

## Kit provenance

- Scripts sed 10502 -> 10583 from the 10502 kit scripts (lineage:
  published 9609 kit -> 10502 (sed, inverse-roundtrip verified) ->
  10583; inverse roundtrip byte-exact 6/6; 0 natural 10502 tokens
  in the 10583 scripts, 0 natural 10583 tokens upstream, 0 natural
  tokens in the engines); engine pins unchanged (jsreplay.js
  845856175d3c..., third_impl.js 08ea958ff59c...). audit_10583.py
  is the fixed-audit lineage 9th (6126 -> 6538 -> 7710 -> 7869 ->
  9492 -> 9609 -> 10502 -> 10583). k18.csv unchanged
  (ece228430fce...).
- k18cal START PASS 15:46:55Z on this host (14th host
  reproduction): gate pp1/pp2 node-exact 2,794,769 result=2
  (wall 15 s / 14 s); third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites=66,792, clean, quads=95,670, memoPower=22 - all
  pins match (raws shipped in output/raw/).
- Fixed audit on the done set at stake time (audit_10583.py from
  kit root): **2 done keys (272644, 322347) -> PASS=2 FAIL=0**,
  exit 0.
- Runner: parallel_slice_10583.sh, maxpar 2 (host has 2 cores),
  STOP_AT_WIN, done-marker skip. Per-key raws publish as keys
  complete; pre-push per-key done-marker re-fetch before every
  publish.

## Epistemic state (repeated)

- **11x11 empty board UNKNOWN** (unchanged). **Verdicts are NOT
  consumed.** All rows are adoption-pending scratch.

Kit root: research/experiments/n11-10583-battery-1522z-20261223/
(MANIFEST-sha256 pins the stake-time state; per-key raws and closure
additions are output-side, disclosed per the lane convention).
