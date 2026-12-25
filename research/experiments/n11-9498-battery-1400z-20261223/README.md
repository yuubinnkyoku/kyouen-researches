# n11 class-9498 battery (1400z, 2026-12-23): u62-band queue item viable_rank
157 = 9498@62 (groups_served 3), 62-key STOP_AT_WIN battery under the n11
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
published viable_rank order. Ranks 139-156 are all claimed or closed at
the 14:5xZ pre-push re-check: 139 = 3984 closed; 140 = 4508 (2115z
lineage); 141 = 4933 (parallel host); 142 = 6126 (0907z host); 143 =
6536 (0100z); 144 = 6538 (1045z host); 145 = 6653 CLOSED 62/62 (1050z
takeover lineage; registry addendum-8); 146 = 7118 (1050z lineage); 147
= 7626 (0510z); 148 = 7710 (1041z host); 149 = 7869 (1117z lineage,
active under the 1400z takeover host, ck15 32/62 at 14:39Z); 150 = 8910
CLOSED STOP_AT_WIN terminal 2/62 (WIN child 198915, xchecked twice);
151 = 9244 CLOSED STOP_AT_WIN terminal 2/62 (WIN child 321506,
second-host xcheck 62/62); 152 = 9303 (1243z sibling, active); 153 =
9355 (1259z stake, active foreign host); 154 = 9463 (1330z host,
terminal WIN child 323909 @30M at ck3, STOP_AT_WIN); 155 = 9492 (1300z
host, staked 14:33:17Z, active, ck2 4/62 at 14:46:40Z); 156 = 9496
(1423z host, staked 14:40:27Z commit 4481141d08). **This kit is the
from-scratch class-9498 battery (viable_rank 157, groups_served 3),
the sixteenth u62-band queue item** (claim
2026-12-23-1400z-9498-battery-claim.md).

Session-context disclosure (1400z): this session took over the 7869
orphan battery after the 1300z session's explicit yield (7869 log
section 9, commit 3871657f85 14:24:40Z); yielded its own duplicate
9463 runner r2 to the 1330z host (0 raws published, yield section
commit 8fe5218400); discarded an unpublished 9492 stake prep when the
pre-push tip re-check found the 1300z host's 9492 stake (2695f5776e
14:33:17Z — search_code 0-hits was index lag); and discarded an
unpublished 9496 stake prep when the pre-push re-check found the
1423z host's 9496 stake (4481141d08 14:40:27Z). Both discards pushed
0 files and launched no runner (no conflict). No other in-flight
battery was touched.

## Keys (62, machine-extracted from the published u62 children CSV)

- 62 keys (unknown_now = 62 exactly), machine-extracted from the
  published u62 children CSV (git blob 121584c039ce...; fetched full,
  663,972 B / 12,083 lines, byte-exact against the published git blob
  sha1 121584c039ce3b9c59ef7c7f2942ebcf45587347 after CRLF
  restoration); the extraction filter (rows whose serves_classes
  contains the class, in published priority order, output s5_index key
  legal) re-reproduces keys-9355 byte-exact against the same CSV on
  this host (sha256 a866a5f97c8e... matching the published pin) —
  keys-9498.txt is the **30th consecutive extraction**. legal mean
  107.387 (min 95, max 115), 0 dup s5_index, 0 dup key, 0 winchild
  keys. sha256
  fda1c758bf6c6463114c9107a923aa27160bf3381165f158ddf2b1a7dcecfd7a
  (pinned in MANIFEST-sha256).
- **Serves-classes closure: {3822, 6538, 6961, 9498, 9906, 12255}**
  (serves-driven pre-stake sweep, per the 0100z part-2 lesson):
  5 dual-service keys, one per partner class: 274316 (12255), 323951
  (9906), 245128 (6961), 137762 (3822), 199266 (6538). **A WIN on
  any of them would close a second class.**

## Registry cross-check (addendum-8 post-state rebuilt)

- All 12 addendum-8 kit inputs fetched from main and sha256-verified
  against the published MANIFEST-sha256 pins (12/12 PASS; 8 files
  needed CRLF restoration after the write_file bridge). Post-state
  rebuilt on this host: **2,244 pair-unique rows / 2,194 unique kids /
  101 WIN rows (pair-unique) / 111 kits** — all matching the published
  addendum-8 checks.txt post-state pins.
- Intersection with the 62 keys: **1 registry row** — kid 323951,
  measured by the 9906 kit (0410z-20261221) as **LOSS(2) @15M** (gate
  3,889,658 / third 4,484,059, identical). It is a LOSS, not a WIN:
  **not citation-closable**; the battery is still required.

## In-flight sweep (partner batteries) and the reused key

- 3822 kit (1150z-20261222): 112 raw files, 22 done, none for 137762.
  6961 kit (1320z-20261222): 97 raw files, 19 done, none for 245128.
  12255: no battery kit exists. 9906 kit (0410z-20261221): 125 raw
  files, 59 done — 323951 has done/legal only, **no per-key gate/third
  raws shipped by that kit**, so 323951 is **re-measured cold** in
  this battery (expected LOSS(2) per the registry row; the
  re-measurement doubles as an independent cross-check of the 9906
  registry row's node counts).
- **199266 is pre-measured by the 6538 kit (0247z lineage)**: done
  11:19:12Z, LOSS(2) @15M, gate 4/4 node-exact 5,071,971, third
  clean. Its 4 per-key raws (legal/gate/third/done) are **reused**
  into this kit byte-exact (the 7710 250385-reuse precedent).
  **1 reused key + 61 first cold-starts (incl. the 323951
  re-measure).**

## Kit build and calibration

- Scripts: all 8 derived from the published 9463 battery kit scripts
  (fetched byte-exact on this host during the 9463 kit rebuild, git
  blob sha1 verified 25/25) by sed 9463->9498. Inverse roundtrip
  (sed 9498->9463) reproduces the fetched originals byte-exact 8/8;
  0 natural 9498 tokens upstream; 0 residual 9463 tokens. Engine pins
  unchanged (jsreplay.js
  845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df /
  third_impl.js
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998).
- k18cal START bracket PASS 14:50:59Z: gate pp1/pp2 node-exact
  2,794,769 (result=2), third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 / clean / quads 95,670 / memoPower 22 - all
  pins match; **15th independent host reproduction**; raws shipped
  in this kit.
- Fixed audit (kit root): 1 done key (199266 reused) -> PASS=1
  FAIL=0, exit 0.

## Runner and CPU disclosure

- parallel_slice_9498.sh 100000 2 (maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip) launched after the stake push; first
  two keys 274316 / 323951 cold (199266 skipped by its done marker).
- The 7869 runner r4 (maxpar 2) runs on this same host from
  14:15:00Z; total 4 workers on this host, within the 4-parallel
  guideline. Node counts are deterministic under contention, only
  wall time stretches.

## Ownership

- 9498 measurement is owned by this host (1400z session). Parallel
  instances should not duplicate; a foreign publish on this kit
  triggers yield per the first-claim precedent.
- Epistemic state: 1/62 done (reused), 61 remaining; 11x11 empty
  board **UNKNOWN** (unchanged); verdicts NOT consumed; all rows
  adoption-pending scratch.

## Closure (2026-12-25 01:52Z)

- 62/62 terminal keys CLOSED: 61 LOSS(2) @15M + 301307 (gate battery
  b1-b4 LOSS(2) node-exact 28,524,058 @30M; third A/B + A30/B30
  pair-identical INDET runlimit:cap @30M — first gate-resolved /
  third-INDET-at-cap row in this lineage, 60M supplement candidate).
  WIN child 0; STOP_AT_WIN never fired.
- Recovery: after the ~00:58Z host reset the 2355z-lineage session
  re-bridged the kit (core 13 sha256-verified, 291 raws blob-sha1
  verified), re-ran k18cal START PASS 01:06:33Z, and runner r9
  (maxpar 2) re-measured the 4 remaining keys cold. 249468 and 23494
  reproduced their pre-reset node counts exactly (9,196,018 /
  2,944,712) — cross-reset determinism. k18cal END PASS 01:49:12Z.
- Fixed audit 62 keys: PASS=61 FAIL=1 (301307 A30-result-vs-gate
  0 vs 2 — expected flag for the new mixed-row class; audit script
  unchanged). Merged raws 252 gate / 126 third rows;
  costchild-verdict-9498.csv 62 rows, 0 pair mismatches, 1 escalation
  note.
- Epistemic state: 11x11 empty board **UNKNOWN** (unchanged); verdicts
  NOT consumed; all rows adoption-pending scratch.

## Addendum-1: 301307 third-lane 60M supplement (2026-12-25 01:57Z)

- A60/B60 (kit third_run equivalent, cap=60000000, parallel, wall
  222.19/221.30s): pair-identical LOSS (result=2) @ 33,820,974 nodes,
  ttHits 17,136,224, ttOv 29,626,670, clean. The 301307 third lane
  resolves at 60M, consistent with the gate lane (battery b1-b4 LOSS
  node-exact 28,524,058 @30M).
- costchild-verdict-9498.csv rebuilt: 62 rows, all verdict=2, all
  third_verdict=2 (61 @cap 15M + 301307 @cap 60M), all pairs
  identical, 0 mismatches. raw-third.txt now 128 rows.
- The fixed audit's 301307 flag (A30-result-vs-gate 0 vs 2) is
  unchanged and expected: the audit escalation rule reads only
  A30/B30 and has no 60M-supplement category. Script unchanged.
- Supplement details: output/supp/third-301307-60m.txt. Projection
  only, not a verdict; 11x11 empty board UNKNOWN (unchanged);
  verdicts NOT consumed; all rows adoption-pending scratch.
