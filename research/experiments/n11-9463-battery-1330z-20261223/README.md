# n11 class-9463 battery (1330z, 2026-12-23): u62-band queue item viable_rank
154 = 9463@62 (groups_served 3), 62-key STOP_AT_WIN battery under the n11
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
published viable_rank order. Ranks 139-153 are all claimed or closed at
the 13:5xZ pre-push re-check: 139 = 3984 closed (2105z lineage, STOP_AT_WIN
terminal 1/62, WIN child 145989, xchecked 2130z 55/55); 140 = 4508 (2115z
lineage); 141 = 4933 (parallel host); 142 = 6126 (0907z host); 143 = 6536
(0100z); 144 = 6538 (1045z host); 145 = 6653 CLOSED 62/62 (1050z takeover
lineage, all LOSS(2); registry addendum-8 published); 146 = 7118 (1050z
lineage takeover); 147 = 7626 (0510z); 148 = 7710 (1041z host); 149 =
7869 (1117z host, active, ck10 20/62 at 13:38:01Z); 150 = 8910 CLOSED
STOP_AT_WIN terminal 2/62 (1219z, WIN child 198915 dual-service 5947+8910;
cross-host xchecked twice: 1243z 56/56 commit 52cfb24c15, 1259z second
xcheck 93/93 commit 5b2b85be12); 151 = 9244 CLOSED STOP_AT_WIN terminal
2/62 (1219z, WIN child 321506 dual-service 9244+13811, closure commits
36ccfd0e47 + eb23555cc0 13:17:30Z); 152 = 9303 (1243z sibling, active,
ck8 14/62 at 13:38:09Z); 153 = 9355 (1259z stake, active foreign host,
ck1 5/62 at 13:34:19Z commit 4a079e7605). **This kit is the from-scratch
class-9463 battery (viable_rank 154, groups_served 3), the thirteenth
u62-band queue item** (claim 2026-12-23-1330z-9463-battery-claim.md).

Session-context disclosure (1330z): this session first attempted the 9355
resume per the 1259z knowledge resume plan (kit rebuilt from main 27 files
byte-exact, k18cal START PASS 13:36:49Z, fixed audit 3/3 PASS, duplicate
runner r2 started 13:37:13Z), then detected at the pre-push re-check that
a foreign host had already published 9355 ck1 (+179253, commit 4a079e7605
13:34:19Z), killed the duplicate runner immediately (0 raws published,
partial raws discarded resume-safe) and yielded 9355 per the first-claim
precedent. It did not touch any other in-flight battery
(4508/4933/6126/6536/6538/7118/7626/7710/7869/9244/9303/9355). No 9463
claim or experiment directory existed at the pre-push re-check
(search_code 0 hits on 9463-battery and n11-9463; the only claims hit for
"9463" is an unrelated dbg-eq41 claim where 9463 appears as a number).

## Keys (62, machine-extracted from the published u62 children CSV)

- 62 keys (unknown_now = 62 exactly), machine-extracted from the
  published u62 children CSV (git blob 121584c039ce...; fetched full,
  663,972 B / 12,083 data lines, byte-exact against the published git
  blob sha1 121584c039ce3b9c59ef7c7f2942ebcf45587347 after CRLF
  restoration); the extraction filter (rows whose serves_classes
  contains the class, in published priority order, output s5_index key
  legal) re-reproduces keys-9355 byte-exact against the same CSV on this
  host (sha256 a866a5f97c8e... matching the published pin) — keys-9463.txt
  is the **27th consecutive extraction**. legal mean 108.774 (min 92,
  max 115), 0 dup s5_index, 0 dup key, 0 winchild keys. sha256
  2e2bbd76303f3bbd9cc350e6b4399814572a6f40b364a47f2847976298021398
  (pinned in MANIFEST-sha256).
- **Serves-classes closure: {4364, 6503, 7486, 9463, 12225, 13080,
  14767}** (serves-driven pre-stake sweep, per the 0100z part-2 lesson):
  6 dual-service keys, one per partner class: 274315 (12225), 252065
  (14767), 323909 (13080), 268836 (7486), 162812 (4364), 199265 (6503).
  **A WIN on any of them would close a second class.**

## Registry cross-check (addendum-8 post-state rebuilt)

- 11 chain files + addendum-8 delta fetched from the published
  addendum-8 kit and rebuilt on this host: 2,244 pair-unique rows /
  2,194 unique kids / 101 WIN rows / 111 kits, 0 verdict conflicts — all
  matching the published addendum-8 post-state pins. All 11 inputs
  verified against the builder's git blob sha1 hard gates (8 needed CRLF
  restoration), the addendum-8 delta against its published sha256.
- Intersection with the 62 keys: **0 registry rows** — 0 pre-measured
  keys, 0 WIN rows -> **9463 is not citation-closable**.

## In-flight sweep (partner batteries)

- 4364 (n11-4364-battery-0345z-20261221): done-162812.txt and
  gate-162812.txt not found -> 162812 not measured.
- 13080 (n11-13080-battery-0315z-20261219): done-323909.txt not found ->
  323909 not measured.
- 6503 / 7486 / 12225 / 14767: no battery kits exist (search_code 0
  kit hits) -> 199265 / 268836 / 274315 / 252065 first cold-starts.
- **0 pre-measured keys total; all 62 keys are first cold-starts.**

## Kit build and calibration

- Scripts: all 8 derived from the published 9355 battery kit scripts
  (fetched byte-exact, MANIFEST sha256 pins 8/8 OK on this host) by sed
  9355->9463. Inverse roundtrip (sed 9463->9355) reproduces the fetched
  originals byte-exact 8/8; 0 natural 9355 tokens in the 9463 scripts;
  0 natural 9463 tokens upstream. Engine pins unchanged (jsreplay
  845856175d3c..., third_impl 08ea958ff59c..., k18.csv
  ece228430fce...).
- k18cal START PASS 13:36:49Z on this host (10th host reproduction):
  gate pp1/pp2 node-exact 2,794,769 result 2 (wall 15 s each), third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean — all pins
  matched. Raws shipped in this kit (output/raw/raw-k18cal-gate.txt /
  raw-k18cal-third.txt).
- Fixed audit (audit_9463.py from kit root): 0 done keys -> PASS=0
  FAIL=0, exit 0 (trivially clean at stake time; 62 keys remaining).

## Protocol

- measure_one_9463.sh per key: legal probe, gate 4 fresh-cold passes
  @15M, 4/4 INDET -> 30M battery, third A/B pair at the resolving cap,
  third INDET at cap -> A30/B30 @30M; STOP_AT_WIN honored by the
  launcher. Per-key raw files use the exact row format of the lane's
  raw-gate-passes.txt / raw-third.txt so the merge is a pure
  concatenation in published priority order. Resume-safe via skip-grep
  on the per-key files.
- parallel_slice_9463.sh 100000 2: maxpar 2 (host has 2 cores),
  done-marker skip, STOP_AT_WIN.
- Per-key 5-file immediate publication ("n11-9463 battery (1330z) ckN:
  keys M/62 complete raws - +KID ..."), pre-push per-key done-marker
  re-fetch, first-claim precedent on parallel publish.
- On 62/62 or STOP_AT_WIN terminal: verdict CSV (build_verdict_9463.py
  + merge_raw_9463.sh priority-order full rebuild), fixed audit over
  the full done set, k18cal END, closure docs; registry addendum for
  the closure delta is the chain owner's call.
