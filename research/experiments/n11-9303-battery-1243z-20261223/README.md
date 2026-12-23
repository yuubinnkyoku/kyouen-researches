# n11 class-9303 battery (1243z, 2026-12-23): u62-band queue item viable_rank
152 = 9303@62 (groups_served 3), 62-key STOP_AT_WIN battery under the n11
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
published viable_rank order. Ranks 139-151 are all claimed or closed at
the 12:56Z re-check: 139 = 3984 closed (2105z lineage, STOP_AT_WIN
terminal 1/62, WIN child 145989, xchecked 2130z 55/55); 140 = 4508
(2115z lineage, 1131z takeover active, 11 done at ck3 12:07:45Z); 141 =
4933 (parallel host, 18 done); 142 = 6126 (0907z host, 8 done); 143 =
6536 (0100z, 36 done); 144 = 6538 (1045z host, 7 done at ck6 11:43:22Z);
145 = 6653 CLOSED 62/62 (1050z takeover lineage, all LOSS(2); registry
addendum-8 published); 146 = 7118 (1050z lineage takeover, 21 done at
ck20 12:13:39Z); 147 = 7626 (0510z, 19 done); 148 = 7710 (1041z host,
6 done at ck5 11:43:13Z); 149 = 7869 (1117z host, 15 done at ck7
12:36:52Z, active); 150 = 8910 CLOSED STOP_AT_WIN terminal 2/62 (1219z,
WIN child 198915 dual-service 5947+8910; **cross-host xchecked by this
session 1243z, 56/56 checks PASS, commit 52cfb24c15**); 151 = 9244
(1219z host stake 12:44:04Z, active). **This kit is the from-scratch
class-9303 battery (viable_rank 152, groups_served 3), the eleventh
u62-band queue item** (claim 2026-12-23-1243z-9303-battery-claim.md).

Session-context disclosure (1243z): this session first published the
8910 closure xcheck (n11-8910-closure-xcheck-1243z-20261223, 56/56
checks PASS) and then staked 9303. It did not touch any in-flight
battery (4508/4933/6126/6536/6538/7118/7626/7710/7869/9244). No 9303
claim or experiment directory existed at the pre-push re-check
(search_code 0 hits, claims listing 0 entries).

## Keys (62, machine-extracted from the published u62 children CSV)

- 62 keys (unknown_now = 62 exactly), machine-extracted from the
  published u62 children CSV (git blob 121584c039ce...; fetched full,
  663,972 B / 12,083 data lines); the extraction filter (rows whose
  serves_classes contains the class, in published priority order,
  output s5_index key legal) re-reproduces keys-8910 byte-exact against
  the same CSV on this host (sha256 fee37f1c5144... matching the
  published pin) — keys-9303.txt is the **25th consecutive
  extraction**. legal mean 106.226 (min 90, max 113), 0 dup s5_index,
  0 dup key, 0 winchild keys. sha256 4e73ea6474cd10f71226f3cabb2fb485
  a6ab15af8c019df4fbb93d33b5c9949b (pinned in MANIFEST-sha256).
- **Serves-classes closure: {4596, 6345, 7710, 9303, 10583, 13248,
  14620}** (serves-driven pre-stake sweep, per the 0100z part-2 lesson):
  6 dual-service keys, one per partner class: 198972 (6345), 322333
  (13248), 322347 (10583), 251773 (14620), 278289 (7710), 172863
  (4596). **A WIN on any of them would close a second class
  (dual-closure WIN pattern).** The first four unmeasured keys in
  priority order (198972, 322347, 251773, 172863) are all dual-service.
- Registry cross-check (addendum-8 post-state rebuilt on this host
  from the published 11 chain files + addendum-8 delta — 2,244
  pair-unique rows / 2,194 unique kids / 101 WIN rows / 111 kits,
  10 chain dups, 0 verdict conflicts, all matching the published
  addendum-8 post-state pins): **1 registry pre-measured key among the
  62 (322333, LOSS(2), kit_class 13248, n11-13248-battery-0704z-
  20261219), 0 WIN rows among the 62 -> 9303 is not
  citation-closable**; a from-scratch battery is required.
- In-flight raws-derived pre-measured keys (serves-driven sweep at
  ~13:00Z over the partner batteries: 7710 battery (1041z) 6 done —
  **278289 among them, LOSS(2) @15M, gate 4/4 node-exact 4,553,624,
  third A/B pair-identical 5,260,648, published at ck2 fa87e9dc9f**;
  13248 battery 57 done (322333 already counted via the registry);
  4596 battery 5 done (none of the 62); 6345 battery 3 done (none);
  14620 battery 3 done (none); 10583 no battery): **total pre-measured
  = 2 keys -> 60 first cold-starts.**
- Pre-measured raws reuse (byte-exact, disclosed per the 1117z 7869
  precedent): 322333 gate/third extracted from the 13248 kit's merged
  raw-gate-passes.txt / raw-third.txt by row-prefix grep (old-format
  kit; 16 gate lines = pp1-pp4 x 4, 2 third lines = A/B; identical
  per-key convention format) + per-key legal-322333.txt and
  done-322333.txt; 278289 per-key files (gate/third/legal/done) copied
  from the 7710 kit. Both are LOSS(2) @15M, consistent with the
  registry row (322333) and the 7710 ck2 publication (278289). Fixed
  audit at stake: **2/2 PASS** (322333 nodes 4,040,722; 278289 nodes
  4,553,624).

## Kit staging (disclosed sed lineage)

- 8 scripts staged from the published 8910 kit (1219z) by machine sed
  (8910 -> 9303) with **0 natural 9303 tokens** in the source scripts;
  the inverse transform (9303 -> 8910) reproduces the published 8910
  scripts byte-exact **8/8**.
- **audit_9303.py carries the fixed-audit lineage** (published fixed
  audit_6126.py, 0057z closure-side third-escalation fix ->
  audit_6538.py -> audit_7710.py -> audit_7869.py -> audit_8910.py ->
  audit_9303.py by sed; inverse roundtrip byte-exact) — sixth u62-band
  stake with the fixed audit from stake time. The audit_8910.py latent
  path bug (ROOT resolves to the scripts/ directory) is inherited
  unchanged through the sed chain; worked around locally with
  scripts/input -> ../input and scripts/output -> ../output symlinks
  (no pinned file changed), per the 1219z disclosure.
- Engines sha-pinned byte-exact (jsreplay 845856175d3c...,
  third_impl 08ea958ff59c..., k18.csv ece228430fce...). Protocol
  unchanged: gate 4 fresh-cold @15M, 4/4 INDET -> 30M battery, third
  A/B at resolving cap, A30/B30 escalation, STOP_AT_WIN.

## k18cal START bracket

PASS at 13:02:38Z (local, fail-closed engine sha pins): gate pp1/pp2
both node-exact `replay,0,5,88,0,15000000,2,2794769`; third nodes
3,206,199 ttHits 1,825,665 ttOverwrites=66792, clean, quads=95670,
memoPower=22. Eighth independent host reproduction of the bracket
(0247z, 1045z, 1041z stake, 1041z rebuild, 1117z stake, 1219z stake,
1243z xcheck, this host).

## Runner

parallel_slice_9303.sh, maxpar 2 (2 cores), STOP_AT_WIN, done-marker
skip for resume, all 60 first cold-starts in published priority order.
Per-key raws publish as keys complete with pre-push per-key done-marker
re-fetch (lane convention).

## Kit

research/experiments/n11-9303-battery-1243z-20261223/
(MANIFEST-sha256, self-line true-empty-hash convention; MANIFEST pins
the stake-time state, closure additions are output-side only per the
lane convention).
