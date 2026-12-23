# n11 class-9609 battery (1330z, 2026-12-23): u62-band queue item viable_rank
158 = 9609@62 (groups_served 3), 62-key STOP_AT_WIN battery under the n11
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
published viable_rank order. Ranks 139-157 are all claimed or closed at
the 14:56Z pre-push re-check: 139 = 3984 closed (2105z lineage, STOP_AT_WIN
terminal 1/62, WIN child 145989); 140 = 4508 (2115z); 141 = 4933; 142 =
6126; 143 = 6536; 144 = 6538; 145 = 6653 CLOSED 62/62 (addendum-8); 146 =
7118; 147 = 7626; 148 = 7710; 149 = 7869 (1117z lineage / 1400z host,
ck17 35/62 at 14:55:43Z); 150 = 8910 CLOSED STOP_AT_WIN terminal 2/62
(WIN child 198915 dual-service 5947+8910); 151 = 9244 CLOSED STOP_AT_WIN
terminal 2/62 (WIN child 321506 dual-service 9244+13811); 152 = 9303;
153 = 9355; 154 = 9463 CLOSED STOP_AT_WIN terminal 5/62 (1330z lineage,
WIN child 323909 @30M battery dual-service 9463+13080 — first WIN
witness for both classes; closure commit d4a9825d 14:41:06Z); 155 = 9492
(1300z host, ck1 2/62 at 14:41:47Z with WIN child 199163 dual-service
9492+6532, STOP_AT_WIN fired 14:40:20Z, closure in progress); 156 = 9496
(1423z host, stake 4481141d08 14:40:27Z); 157 = 9498 (1400z host, stake
87c7cf5cab 14:51:57Z). **This kit is the from-scratch class-9609
battery (viable_rank 158, groups_served 3), the next unclaimed u62-band
queue item** (claim 2026-12-23-1330z-9609-battery-claim.md).

Session-context disclosure (1330z): this session closed 9463 earlier
(terminal WIN child 323909, commit d4a9825d), then built the full
pre-stake work for 9498 (extraction, registry rebuild, in-flight sweep,
kit staging) but detected the 1400z host's 9498 stake (87c7cf5cab
14:51:57Z) at the pre-push tip re-check before publishing anything —
clean yield per the first-claim precedent (0 raws published, no runner
launched, nothing published to the 9498 lane by this session).
Cross-host note: this host's independent 9498 extraction (built before
the 1400z stake appeared) is byte-identical to the 1400z host's published
keys-9498.txt (git blob f5ca4cb724e040dab843d6c7798a78032d981d1e, both
2,039 B). 9609 had no claim or experiment directory at the pre-push
re-check (search_code 0 hits on 9609-battery and n11-9609; claims
listing re-checked).

## Keys (62, machine-extracted from the published u62 children CSV)

- 62 keys (unknown_now = 62 exactly), machine-extracted from the
  published u62 children CSV (git blob 121584c039ce...; fetched full,
  663,972 B / 12,083 data lines, byte-exact against the published git
  blob sha1 121584c039ce3b9c59ef7c7f2942ebcf45587347); the extraction
  filter (rows whose serves_classes contains the class, in published
  priority order, output s5_index key legal) re-reproduces keys-9463
  (sha256 2e2bbd76303f...), keys-9492 (c2bb7b265d8e...), keys-9496
  (8f8b455604dc...) AND the cross-host keys-9498 (fda1c758bf6c...,
  byte-identical to the 1400z host's published file) against the same
  CSV on this host — keys-9609.txt is the next consecutive extraction in
  this session lineage (host counts differ per lineage; the extraction
  facts above are host-independent). legal mean 107.129 (min 90, max
  113), 0 dup s5_index, 0 dup key, 0 winchild keys. sha256
  56720a70ca1d0af34752077b64b6c061dffe8e8826ae4222e66acbcf25318758
  (pinned in MANIFEST-sha256).
- **Serves-classes closure: {3502, 6653, 9609, 12359}** (serves-driven
  pre-stake sweep, per the 0100z part-2 lesson): 3 dual-service keys,
  one per partner class: 329359 (12359), 230021 (6653), 121641 (3502).
  **A WIN on any of them would close a second class.**

## Registry cross-check (fresh post-state: addendum-8 + 8910/9244/9463 closures)

- 11 chain inputs + addendum-8 delta fetched from the published
  addendum-8 kit (all inputs verified against the builder's git blob
  sha1 hard gates), plus the three closure verdict CSVs (8910: 2 rows
  incl. WIN 198915; 9244: 2 rows incl. WIN 321506; 9463: 5 rows incl.
  WIN 323909, sha a25fb70dafb5...) fetched from the published closure
  kits. Union rebuilt: **2,253 pair-unique rows / 2,203 unique kids /
  104 WIN / 114 kits, 0 verdict conflicts** — the 1300z/1423z hosts'
  2,248/2,198/103 post-state plus the 9463 closure delta (5 rows);
  no addendum-9 exists yet.
- Intersection with the 62 keys (by kid across ALL kit classes):
  **1 registry row — 230021|6653 verdict=2 (LOSS)**. 230021 is
  dual-service 6653+9609 and was measured in the CLOSED 6653 battery
  (addendum-8 registry row) -> **citation-closable, raws copied
  byte-exact** (done/gate/third/legal, git blob sha1 verified:
  done 315d5b1c..., gate 4b06c4fb..., third 8c319693...,
  legal a44a2e99...).

## In-flight sweep (partner batteries)

- 12359: no battery kit exists (search_code 0 kit hits) -> 329359
  first cold-start.
- 3502 (n11-3502-battery-0045z-20261221, 8 done markers): no done/gate
  for 121641 -> not measured, first cold-start.
- 6653: CLOSED (registry row above, raws copied).
- **1 pre-measured key total (230021, LOSS(2), dual-service partner 6653
  not closed by it); 61 first cold-starts.**

## Kit build and calibration

- Scripts: 6 class-token scripts derived from the published 9463
  battery kit scripts (fetched byte-exact on this host, the closure
  lineage) by sed 9463->9609, inverse roundtrip (sed 9609->9463)
  byte-exact 6/6; 0 natural 9463 tokens in the 9609 scripts; 0 natural
  9609 tokens in the source scripts (the forward sed is a clean
  relabel). jsreplay.js / third_impl.js copied byte-identical
  (sed-invariant engines, sha pins 845856175d3c... / 08ea958ff59c...
  unchanged; k18.csv ece228430fce...).
- k18cal START PASS 14:56:25Z on this host (13th host reproduction):
  gate pp1/pp2 node-exact 2,794,769 result 2 (wall 15 s / 14 s), third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean — all pins
  matched. Raws shipped in this kit (output/raw/raw-k18cal-gate.txt /
  raw-k18cal-third.txt).
- Fixed audit (audit_9609.py from kit root): 1 done key (230021) ->
  **PASS=1 FAIL=0**, exit 0 (pre-measured raws re-validated on this
  host: gate 4/4 node-exact 5,443,630 result=2, third A/B
  pair-identical 6,377,008 result=2, legal 102 = expected).

## Protocol

- measure_one_9609.sh per key: legal probe, gate 4 fresh-cold passes
  @15M, 4/4 INDET -> 30M battery, third A/B pair at the resolving cap,
  third INDET at cap -> A30/B30 @30M; STOP_AT_WIN honored by the
  launcher. Per-key raw files use the exact row format of the lane's
  raw-gate-passes.txt / raw-third.txt so the merge is a pure
  concatenation in published priority order. Resume-safe via skip-grep
  on the per-key files.
- parallel_slice_9609.sh 100000 2: maxpar 2 (shared-host convention),
  done-marker skip, STOP_AT_WIN.
- Per-key 5-file immediate publication ("n11-9609 battery (1330z) ckN:
  keys M/62 complete raws - +KID ..."), pre-push per-key done-marker
  re-fetch, first-claim precedent on parallel publish.
- On 62/62 or STOP_AT_WIN terminal: verdict CSV (build_verdict_9609.py
  + merge_raw_9609.sh priority-order full rebuild), fixed audit over
  the full done set, k18cal END, closure docs; registry addendum for
  the closure delta is the chain owner's call.

## Kit

research/experiments/n11-9609-battery-1330z-20261223/
(MANIFEST-sha256 self-line true-empty-hash convention; MANIFEST pins
the stake-time state, closure additions are output-side only per the
lane convention).
