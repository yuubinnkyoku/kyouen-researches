# n11 class-7710 battery (1041z, 2026-12-23): u62-band queue item viable_rank
148 = 7710@62 (groups_served 3), 62-key STOP_AT_WIN battery under the n11
lane protocol (long-lane) — STAKED

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone. A WIN child
  found here is a projection input under ifadopted_r6, not an
  adjudicated verdict.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

The u62 band (0900z bandscan kit, band-scan-u62) has 211 classes (73 new
at exactly 62, all groups_served 3), 12,082 distinct keys, queue in
published viable_rank order. Ranks 139-147 are all claimed or closed at
the 11:02Z re-check: 139 = 3984 closed (2105z lineage, STOP_AT_WIN
terminal 1/62, WIN child 145989, adoption-pending projection); 140 =
4508 (2115z, 8 done, last publish 22:09Z 12/22); 141 = 4933 (parallel
host, 18 done); 142 = 6126 (0907z host, 8 done); 143 = 6536 (0100z, 32
done at ck18 10:50:52Z); 144 = 6538 (1045z host after the 1041z yield,
2 done at ck1 10:57:06Z); 145 = 6653 (0800z publisher, 57 done); 146 =
7118 (0900z sibling, 19 done); 147 = 7626 (0510z, 19 done). **This kit
is the from-scratch class-7710 battery (viable_rank 148, groups_served
3), the eighth u62-band queue item** (claim
2026-12-23-1041z-7710-battery-claim.md).

The 4 citation-closable u62 classes (12253 rank 166 / 26779 rank 193 /
29201 rank 195 / 31765 rank 203) sit behind 7710 in the published
viable_rank order and remain adjudication-pending.

Session-context disclosure (1041z): this session first took over the
orphaned 6538 stake (kit rebuilt 12/12 MANIFEST OK, k18cal START PASS
10:47:04Z, fixed audit 1/1, runner r1 launched 10:47:35Z), then
detected the 1045z takeover (log commit 6a20ae2cad 10:46:20Z, first
claim) and **yielded per the 0310z/0907z first-claim precedent**
(duplicate runner stopped before any key completed; yield published,
commit 9289cd3c58). This 7710 stake is the next unclaimed queue item.
No 7710 claim or experiment directory existed at the pre-push
re-check (search_code 0 matches for 7710 in claims paths, for
7710-battery and for n11-7710 anywhere; claims listing re-checked).

## Keys (62, machine-extracted from the published u62 children CSV)

- 62 keys (unknown_now = 62 exactly), machine-extracted from the
  published u62 children CSV (git blob 121584c039ce...; fetched full,
  663,972 B / 12,083 lines); the extraction filter (rows whose
  serves_classes contains the class, in published priority order,
  output s5_index key legal) re-reproduces keys-6538 and keys-6653
  byte-exact against the same CSV on this host (sha256 52a4f9b4a11e...
  and c681e71acabc... both matching the published pins) —
  keys-7710.txt is the **22nd consecutive extraction**. legal mean
  105.581 (min 86, max 113), 0 dup s5_index, 0 dup key, 0 winchild
  keys. sha256 b9fe62aa9d4eaeb7ceefb0611a36c445d1253e527635480a9488f97
  34da19081 (pinned in MANIFEST-sha256).
- **Serves-classes closure: {7710, 9303, 6345, 4596, 14620, 13248,
  10583}** (serves-driven pre-stake sweep, per the 0100z part-2
  lesson): 6 dual-service keys, one per partner class.
- Registry cross-check (addendum-7 post-state rebuilt on this host
  from the published 9 chain files — published-verdict-rows.csv +
  addendum outputs 1450z/1500z/1650z/1720z/1750z-b/1720z-add5/2020z-
  add6 + costchild-verdict-16246.csv + addendum-7 delta — = **2,132
  unique kids, matching the published post-state pin**): **1 registry
  pre-measured key — 250385 (dual 7710+13248, LOSS(2), published
  verdict row, source kit n11-13248-battery-0704z-20261219: gate 4/4
  node-exact 2,717,854 result=2 @15M, third A/B pair-identical
  3,108,872).** 0 WIN rows among the 62 -> **7710 is not
  citation-closable**; a from-scratch battery is required.
- In-flight raws-derived pre-measured keys (serves-driven sweep: 13248
  battery 57 done incl. 250385 / 6345 battery 3 done (144838, 200350,
  222318) / 4596 battery 5 done / 14620 battery 3 done (144838,
  484269, 485358); no batteries for 9303/10583): **0 additional
  keys.** Total pre-measured = 1 (250385). Its per-key raws
  (done/gate/legal/third; gate 16 lines and third 2 lines extracted
  from the 13248 kit's merged raw-gate-passes.txt / raw-third.txt,
  format identical to the per-key convention) are copied into this
  kit byte-exact. Cache-reuse convention: 250385 is NOT re-measured;
  **61 first cold-starts.**
- Dual-service 6 keys: 172837 (partner 4596), 221540 (partner 6345),
  250385 (partner 13248), 272644 (partner 10583), 278280 (partner
  14620), 278289 (partner 9303). The pre-measured dual key 250385 is
  LOSS(2) (adoption-pending), so no dual-closure WIN opportunity
  remains via it; a WIN on 172837/221540/272644/278280/278289 would
  close a second class (dual-closure WIN pattern).

## Kit staging (disclosed sed lineage)

- 8 scripts staged from the published 6538 kit (0247z) by machine sed
  (6538 -> 7710) with **0 non-sed tokens** (the done counter already
  reads /62; 0 natural 7710 tokens in the source scripts); the
  inverse transform (7710 -> 6538) reproduces the published 6538
  scripts byte-exact **8/8**.
- **audit_7710.py carries the fixed-audit lineage** (published fixed
  audit_6126.py, 0057z closure-side third-escalation fix -> audit_6538.py
  -> audit_7710.py by sed; inverse roundtrip byte-exact) — third
  u62-band stake with the fixed audit from stake time.
- Engines sha-pinned byte-exact (jsreplay 845856175d3c...,
  third_impl 08ea958ff59c..., k18.csv ece228430fce...). Protocol
  unchanged: gate 4 fresh-cold @15M, 4/4 INDET -> 30M battery, third
  A/B at resolving cap, A30/B30 escalation, STOP_AT_WIN.

## k18cal START bracket

PASS at 11:00:40Z (local, fail-closed engine sha pins): gate pp1/pp2
both node-exact `replay,0,5,88,0,15000000,2,2794769`; third nodes
3,206,199 ttHits 1,825,665 ttOverwrites=66792, clean, quads=95670,
memoPower=22. Host: 2 cores, gate pass ~15 s @15M (host-local wall_s
field; node counts deterministic).

## Kit

research/experiments/n11-7710-battery-1041z-20261223/
(MANIFEST-sha256 13 lines, self-line true-empty-hash convention;
MANIFEST pins the stake-time state, closure additions are
output-side only per the lane convention).
