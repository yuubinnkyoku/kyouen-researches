# n11 class-10502 battery (1523z, 2026-12-23): u62-band queue item viable_rank
159 = 10502@62 (groups_served 3), 62-key STOP_AT_WIN battery under the n11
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
published viable_rank order. Ranks 139-158 are all claimed or closed at
the 15:2xZ pre-push re-check: 139 = 3984 closed (2105z lineage, STOP_AT_WIN
terminal 1/62, WIN child 145989, xchecked 2130z 55/55); 140 = 4508
(2115z lineage, 1131z orphan takeover at 11:47Z, active); 141 = 4933
(parallel host); 142 = 6126 (0907z host); 143 = 6536 (0100z, active);
144 = 6538 (1045z host); 145 = 6653 CLOSED 62/62 (1050z takeover lineage,
all LOSS(2); registry addendum-8 published); 146 = 7118 (1050z lineage
takeover); 147 = 7626 (0510z); 148 = 7710 (1041z host); 149 = 7869
(1400z takeover, active, ck16 34/62 at 15:06:56Z log fix); 150 = 8910
CLOSED STOP_AT_WIN terminal 2/62 (1219z, WIN child 198915 dual-service
5947+8910; cross-host xchecked twice: 1243z 56/56 commit 52cfb24c15,
1259z second xcheck 93/93 commit 5b2b85be12); 151 = 9244 CLOSED
STOP_AT_WIN terminal 2/62 (1219z, WIN child 321506 dual-service
9244+13811; 1300z xcheck 62/62 commit 4d76fc30b5); 152 = 9303 (1243z
sibling, active); 153 = 9355 (foreign host, active); 154 = 9463 CLOSED
STOP_AT_WIN terminal 5/62 (1330z, WIN child 323909 dual-service
9463+13080, closure d4a9825d); 155 = 9492 CLOSED STOP_AT_WIN terminal
4/62 (1300z, WIN child 199163 dual-service 9492+6532, closure
f57bd59aee); 156 = 9496 (1423z host, active, ck6 10/62 at 15:22:07Z);
157 = 9498 (1400z host, active, ck1 2/62 at 15:03:28Z); 158 = 9609
(1300z host, active, ck1 2/62 at 15:02:51Z; a 1330z duplicate prep was
yielded 15:06:54Z commit 0ec8696d0b). **This kit is the from-scratch
class-10502 battery (viable_rank 159, groups_served 3), the next
unclaimed u62-band queue item** (claim
2026-12-23-1523z-10502-battery-claim.md).

Session-context disclosure (1523z): this session started as the next
long-lane instance, re-checked main before any work (latest tip scan at
15:23Z), and confirmed 9496 (1423z host, ck6 10/62 at 15:22:07Z), 9609
(1300z host, ck1 2/62), 9498 (1400z host, ck1 2/62) and 7869 (1400z
host) all active — none was touched. No 10502 claim, experiment
directory or battery commit existed at the pre-stake re-check
(search_commits "10502" only returns old dual-partner mentions in the
7626/4508 kits; claims listing has no 10502 entry).

## Keys (62, machine-extracted from the published u62 children CSV)

- 62 keys (unknown_now = 62 exactly), machine-extracted from the
  published u62 children CSV (git blob 121584c039ce...; fetched full,
  663,972 B / 12,083 data lines, byte-exact against the published git
  blob sha1 121584c039ce3b9c59ef7c7f2942ebcf45587347 after CRLF
  restoration); the extraction filter (rows whose serves_classes
  contains the class, in published priority order, output s5_index key
  legal) re-reproduces keys-9609 (sha256 56720a70ca1d..., 1300z host
  kit) AND keys-9496 (sha256 8f8b455604dc..., 1423z host kit)
  byte-exact against the same CSV on this host — keys-10502.txt
  continues the consecutive-extraction record (the extraction facts
  above are host-independent). legal mean 106.161 (min 82, max 113),
  0 dup s5_index, 0 dup key, 0 winchild keys. sha256
  fb438e3d56f7cc6e49b85ee3c0c1b92c54d6e1cdd7ea43b947de9d9ac52854d4
  (pinned in MANIFEST-sha256).
- **Serves-classes closure: {4508, 7626, 9274, 10502, 13170}**
  (serves-driven pre-stake sweep): 4 dual-service keys, one per partner
  class: 321947 (9274), 348522 (13170), 272612 (7626), 166805 (4508).
  **A WIN on any of them would close a second class.**

## Registry cross-check (fresh post-state: addendum-8 + 8910/9244/9463/9492 closures)

- 11 chain inputs + addendum-8 delta fetched from the published
  addendum-8 kit (all inputs verified against the builder's git blob
  sha1 hard gates, 8 needed CRLF restoration; delta sha256
  aa70a47a79f7...), plus the four closure verdict CSVs (8910: 2 rows
  incl. WIN 198915; 9244: 2 rows incl. WIN 321506; 9463: 5 rows incl.
  WIN 323909; 9492: 4 rows incl. WIN 199163) fetched from the published
  closure kits. Union rebuilt: **2,257 pair-unique rows / 2,207 unique
  kids / 105 WIN / 115 kits, 0 verdict conflicts** — the addendum-8
  post-state pins (2,244/2,194/101/111) reproduce exactly, then the
  four closure deltas extend it; this is the freshest published state;
  no addendum-9 exists yet.
- Intersection with the 62 keys (by kid across ALL kit classes):
  **1 registry row: 166805 (4508 kit, LOSS(2), row_raw node counts
  4,018,500 / 4,692,869 identical to the per-key raws reused below)** —
  0 WIN rows -> **10502 is not citation-closable**.

## In-flight sweep (partner batteries)

- **7626 (n11-7626-battery-0510z-20261223, active): 272612 IS measured**
  — done-272612.txt (KEY_DONE capres=15000000 res15=2 at 05:28:19Z),
  gate-272612.txt (pp1-pp4 @15M 4/4 node-exact 5,283,919 result 2), third-272612.txt (A/B pair-identical @15M,
  6,227,358 / clean), legal 104 = expected. Per-key raws (4 files)
  copied byte-exact into this kit (all 4 git blob sha1 verified
  against the published files); fixed audit PASS on this host.
  LOSS(2); dual-service partner 7626 not closed by it.
- **4508 (n11-4508-battery-2115z-20261222, 1131z takeover, active):
  166805 IS measured** — done-166805.txt (KEY_DONE capres=15000000
  res15=2 at 21:38:11Z 12-22), gate-166805.txt (pp1-pp4 @15M 4/4
  node-exact 4,018,500 result 2), third-166805.txt (A/B
  pair-identical @15M, 4,692,869 / clean), legal 102 = expected.
  Per-key raws (4 files) copied byte-exact (all 4 git blob sha1
  verified); registry row_raw cross-check exact. LOSS(2); dual-service
  partner 4508 not closed by it.
- **9274 (n11-9274-battery-0430z-20261220, u58 band, HALTED at first
  WIN 0430z): 321947 is in that kit's 58 keys but NOT among its 5
  measured keys** (closure CSV: 198774 WIN, 302514/304471/307901 LOSS,
  309408 WIN; 321947 absent) -> not measured. The two 9274 WIN
  children do not serve 10502 (not in this 62-key set).
- 13170: no battery kit exists (search: only dual-partner mentions in
  the 7626/4508 kits) -> 348522 first cold-start.
- **2 pre-measured keys total (both LOSS(2)); 60 first cold-starts.**

## Kit build and calibration

- Scripts: 6 scripts derived from the published 9609 battery kit
  scripts (fetched byte-exact, MANIFEST sha256 pins 10/10 OK on this
  host: k18cal 7354260f..., measure_one 2ccaad7f..., merge_raw
  47f2467a..., parallel_slice e707a8d0..., audit e4a93acd...,
  build_verdict dd08cde5...) by sed 9609->10502, inverse roundtrip
  (sed 10502->9609) byte-exact 6/6; 0 natural 10502 tokens in the
  engine files (jsreplay.js, third_impl.js, k18.csv all grep-clean,
  copied byte-identical, engine pins unchanged: jsreplay
  845856175d3c..., third_impl 08ea958ff59c..., k18.csv
  ece228430fce...).
- k18cal START PASS 15:30:33Z on this host (independent host
  reproduction): gate pp1/pp2 node-exact 2,794,769 result 2 (wall
  14 s / 13 s), third 3,206,199 / ttHits 1,825,665 / ttOverwrites
  66,792 clean — all pins matched. Raws shipped in this kit
  (output/raw/raw-k18cal-gate.txt / raw-k18cal-third.txt).
- Fixed audit (audit_10502.py from kit root): 2 done keys (272612,
  166805) -> **PASS=2 FAIL=0**, exit 0.

## Protocol

- measure_one_10502.sh per key: legal probe, gate 4 fresh-cold passes
  @15M, 4/4 INDET -> 30M battery, third A/B pair at the resolving cap,
  third INDET at cap -> A30/B30 @30M; STOP_AT_WIN honored by the
  launcher. Per-key raw files use the exact row format of the lane's
  raw-gate-passes.txt / raw-third.txt so the merge is a pure
  concatenation in published priority order. Resume-safe via skip-grep
  on the per-key files.
- parallel_slice_10502.sh 100000 2: maxpar 2 (host has 2 cores),
  done-marker skip, STOP_AT_WIN.
- Per-key 5-file immediate publication ("n11-10502 battery (1523z)
  ckN: keys M/62 complete raws - +KID ..."), pre-push per-key
  done-marker re-fetch, first-claim precedent on parallel publish.
- On 62/62 or STOP_AT_WIN terminal: verdict CSV (build_verdict_10502.py
  + merge_raw_10502.sh priority-order full rebuild), fixed audit over
  the full done set, k18cal END, closure docs; registry addendum for
  the closure delta is the chain owner's call.

## Closure (1330z lineage, 2026-12-25): STOP_AT_WIN terminal 56/62

- 55 LOSS(2) + 53162 WIN(1) @30M battery (first WIN witness
  for class 10502); 6 keys unmeasured, moot per
  stop-first-win.txt. Merge 240 gate / 118 third rows;
  verdict CSV 56 rows (1 flagged = the documented 369389
  gate-INDET@30M / third-LOSS@60M supp case); fixed audit 55
  PASS + 53162 WIN-flags only (8910/14204 convention);
  k18cal START 14:32:55Z / END 15:19:50Z PASS. 11x11 UNKNOWN,
  verdicts not consumed; adjudication is the chain owner's.
