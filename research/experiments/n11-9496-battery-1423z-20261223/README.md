# n11 class-9496 battery (1423z, 2026-12-23): u62-band queue item viable_rank
156 = 9496@62 (groups_served 3), 62-key STOP_AT_WIN battery under the n11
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
published viable_rank order. Ranks 139-155 are all claimed or closed at
the 14:4xZ pre-push re-check: 139 = 3984 closed (2105z lineage, STOP_AT_WIN
terminal 1/62, WIN child 145989, xchecked 2130z 55/55); 140 = 4508 (2115z
lineage); 141 = 4933 (parallel host); 142 = 6126 (0907z host); 143 = 6536
(0100z, active, 36 done); 144 = 6538 (1045z host); 145 = 6653 CLOSED 62/62
(1050z takeover lineage, all LOSS(2); registry addendum-8 published);
146 = 7118 (1050z lineage takeover); 147 = 7626 (0510z); 148 = 7710 (1041z
host); 149 = 7869 (1400z takeover at 14:22:34Z commit afffcbfbb6, active,
ck14 29/62 at 14:26:08Z); 150 = 8910 CLOSED STOP_AT_WIN terminal 2/62
(1219z, WIN child 198915 dual-service 5947+8910; cross-host xchecked
twice: 1243z 56/56 commit 52cfb24c15, 1259z second xcheck 93/93 commit
5b2b85be12); 151 = 9244 CLOSED STOP_AT_WIN terminal 2/62 (1219z, WIN
child 321506 dual-service 9244+13811; 1300z xcheck 62/62 commit
4d76fc30b5); 152 = 9303 (1243z sibling, active, ck9 16/62 at 13:55:53Z);
153 = 9355 (foreign host, active, ck2 7/62 at 13:39:26Z); 154 = 9463
(1330z lineage, active, ck3 5/62 at 14:30:30Z with **WIN child 323909
@30M battery, dual-service 9463+13080 — the band's third STOP_AT_WIN
terminal WIN child**, closure in progress by the 1330z owner); 155 =
9492 (1300z host stake 2695f5776e 14:33:17Z, active). **This kit is the
from-scratch class-9496 battery (viable_rank 156, groups_served 3), the
fifteenth u62-band queue item** (claim 2026-12-23-1423z-9496-battery-claim.md).

Session-context disclosure (1423z): this session started as the next
long-lane instance, re-checked main before any work, and confirmed 7869
(1400z host) and 9463 (1330z host) both active — neither was touched.
It first staked 9492 (kit built, k18cal START PASS 14:31:35Z, runner r1
started 14:32:03Z), but the pre-push re-check detected the 1300z host's
9492 stake (commit 2695f5776e 14:33:17Z, published inside this session's
runner-launch-to-push window). Per the first-claim precedent this session
killed its duplicate runner immediately (0 raws published, partial raws
discarded resume-safe) and yielded 9492. Cross-host note: this host's
keys-9492 extraction is byte-identical to the 1300z host's published
keys-9492.txt (sha256 c2bb7b265d... both). The next unclaimed item (rank
156 = 9496) was then staked; no 9496 claim or experiment directory
existed at the pre-push re-check (search_code 0 hits on 9496-battery and
n11-9496; claims listing has no 9496 entry).

## Keys (62, machine-extracted from the published u62 children CSV)

- 62 keys (unknown_now = 62 exactly), machine-extracted from the
  published u62 children CSV (git blob 121584c039ce...; fetched full,
  663,972 B / 12,083 data lines, byte-exact against the published git
  blob sha1 121584c039ce3b9c59ef7c7f2942ebcf45587347 after CRLF
  restoration); the extraction filter (rows whose serves_classes
  contains the class, in published priority order, output s5_index key
  legal) re-reproduces keys-9463 (sha256 2e2bbd76303f...), keys-9355
  (sha256 a866a5f97c8e...) AND the cross-host published keys-9492
  (sha256 c2bb7b265d..., 1300z host kit) byte-exact against the same
  CSV on this host — keys-9496.txt is the **29th consecutive extraction**
  in this session lineage (the 1300z host counts its own lineage
  differently; the extraction facts above are host-independent). legal
  mean 109.726 (min 96, max 115), 0 dup s5_index, 0 dup key, 0 winchild
  keys. sha256
  8f8b455604dcdf9ed0a4ceeaf71fea0dd591c9e558be4ad613c96057f3fa1870
  (pinned in MANIFEST-sha256).
- **Serves-classes closure: {3717, 6536, 6860, 9496, 9809, 12253,
  12549, 14791}** (serves-driven pre-stake sweep, per the 0100z part-2
  lesson): 7 dual-service keys, one per partner class: 274282 (12253),
  252032 (14791), 324035 (12549), 323949 (9809), 240236 (6860), 132542
  (3717), 199231 (6536). **A WIN on any of them would close a second
  class.**

## Registry cross-check (fresh post-state: addendum-8 + 8910/9244 closures)

- 11 chain inputs + addendum-8 delta fetched from the published
  addendum-8 kit (all inputs verified against the builder's git blob
  sha1 hard gates, 8 needed CRLF restoration; delta sha256
  aa70a47a79f7...), plus the two closure verdict CSVs (8910: 2 rows
  incl. WIN 198915; 9244: 2 rows incl. WIN 321506) fetched from the
  published closure kits. Union rebuilt: **2,248 pair-unique rows /
  2,198 unique kids / 103 WIN / 113 kits, 0 verdict conflicts** — the
  same post-state the 1300z host used for its 9492 stake (2,248/2,198/
  103), i.e. the freshest published state; no addendum-9 exists yet.
- Intersection with the 62 keys (by kid across ALL kit classes):
  **0 registry rows** — 0 registry pre-measured keys, 0 WIN rows ->
  **9496 is not citation-closable**.

## In-flight sweep (partner batteries)

- **6536 (n11-6536-battery-0100z-20261223, active, 36 done markers):
  199231 IS measured** — done-199231.txt (KEY_DONE capres=15000000
  res15=2 at 02:11:04Z), gate-199231.txt (pp1-pp4 @15M 4/4 node-exact
  5,619,248 result 2), third-199231.txt (A/B pair-identical @15M,
  6,592,231 / ttHits 3,533,304 / ttOv 2,404,006 clean), legal 108 =
  expected. Per-key raws copied byte-exact into this kit; fixed audit
  PASS=1 on this host. **1 pre-measured key (LOSS(2), dual-service
  partner 6536 not closed by it).**
- 3717 (n11-3717-battery-2250z-20261221, 35 done): no done/gate for
  132542 -> not measured.
- 6860 (n11-6860-battery-1300z-20261222, 16 done): no done/gate for
  240236 -> not measured.
- 9809 (n11-9809-battery-1450z-20261222, 16 done): no done/gate for
  323949 -> not measured.
- 12549 (n11-12549-battery-0100z-20261220, 33 done): no done/gate for
  324035 -> not measured.
- 12253 / 14791: no battery kits exist (search_code 0 kit hits) ->
  274282 / 252032 first cold-starts.
- **1 pre-measured key total; 61 first cold-starts.**

## Kit build and calibration

- Scripts: 6 scripts derived from the published 9463 battery kit
  scripts (fetched byte-exact, MANIFEST sha256 pins 10/10 OK on this
  host) by sed 9463->9496, inverse roundtrip (sed 9496->9463)
  byte-exact 6/6; 0 natural 9463 tokens in the 9496 scripts; 0
  natural 9496 tokens upstream outside jsreplay.js. **jsreplay.js is
  copied byte-identical (sed no-op)**: it contains 5 natural "9496"
  tokens which are substrings of the 2^32 constant 4294967296 — the
  forward sed does not touch them (engine sha pin 845856175d3c...
  unchanged proves the no-op) and the inverse sed is NOT applicable to
  jsreplay.js (it would corrupt 4294967296). third_impl.js unchanged
  (pin 08ea958ff59c...). Engine pins unchanged (k18.csv
  ece228430fce...).
- k18cal START PASS 14:39:03Z on this host (12th host reproduction):
  gate pp1/pp2 node-exact 2,794,769 result 2 (wall 14 s / 15 s), third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean — all pins
  matched. Raws shipped in this kit (output/raw/raw-k18cal-gate.txt /
  raw-k18cal-third.txt).
- Fixed audit (audit_9496.py from kit root): 1 done key (199231) ->
  **PASS=1 FAIL=0**, exit 0.

## Protocol

- measure_one_9496.sh per key: legal probe, gate 4 fresh-cold passes
  @15M, 4/4 INDET -> 30M battery, third A/B pair at the resolving cap,
  third INDET at cap -> A30/B30 @30M; STOP_AT_WIN honored by the
  launcher. Per-key raw files use the exact row format of the lane's
  raw-gate-passes.txt / raw-third.txt so the merge is a pure
  concatenation in published priority order. Resume-safe via skip-grep
  on the per-key files.
- parallel_slice_9496.sh 100000 2: maxpar 2 (host has 2 cores),
  done-marker skip, STOP_AT_WIN.
- Per-key 5-file immediate publication ("n11-9496 battery (1423z) ckN:
  keys M/62 complete raws - +KID ..."), pre-push per-key done-marker
  re-fetch, first-claim precedent on parallel publish.
- On 62/62 or STOP_AT_WIN terminal: verdict CSV (build_verdict_9496.py
  + merge_raw_9496.sh priority-order full rebuild), fixed audit over
  the full done set, k18cal END, closure docs; registry addendum for
  the closure delta is the chain owner's call.

## Closure (1643z, 2026-12-25) - 62/62 full completion

- Takeover #2 (orphan basis: 1235z host silent 127 min since ck38
  3bf92c4e 14:38:34Z): stake 089896d3 pushed before any
  measurement, kit bridge (MANIFEST sha256 10/10 + 54-key raw
  bridge blob-sha1 verified), k18cal START PASS 16:54:17Z, runner
  r13 maxpar 2 up 16:54:23Z.
- 8 remaining cold keys all LOSS(2) @15M (186806, 310111, 301162,
  289229, 272038, 249354, 18148, 86769; ck39-ck42, fetch-back
  blob-sha1 verified 44/44 files), runner r13 END 17:27:54Z
  done=62/62 elapsed=2011s, STOP_AT_WIN not fired.
- Closure: merge_raw 256 gate / 130 third rows; verdict CSV 62
  rows 0 mismatches (LF-normalized before push, csv.writer CRLF
  disclosed); fixed audit 61 PASS + 1 FAIL (298991 60m-supp,
  documented exception, script unmodified); k18cal END PASS
  17:31:39Z pins node-exact.
- Battery outcome: 62/62 all LOSS(2), WIN witness 0. 11x11
  UNKNOWN; verdicts NOT consumed; WIN/LOSS adjudication is the
  chain owner's alone.
