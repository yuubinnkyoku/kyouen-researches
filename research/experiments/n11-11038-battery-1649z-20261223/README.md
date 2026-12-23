# n11 class-11038 battery (1649z, 2026-12-23): u62-band queue item viable_rank
161 = 11038@62 (groups_served 3), 62-key STOP_AT_WIN battery under the n11
lane protocol (long-lane) — STAKED

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

The u62 band (0900z bandscan kit, band-scan-u62), queue in published
viable_rank order. Ranks 139-160 are all claimed or closed at the
17:2xZ re-check: 139 = 3984 closed; 140 = 4508 (2115z); 141 = 4933
(2350z); 142 = 6126 (0907z); 143 = 6536 (0100z); 144 = 6538
(0247z/1045z); 145 = 6653 closed (1050z); 146 = 7118 (0900z);
147 = 7626 (0510z); 148 = 7710 (1041z); 149 = 7869 (1117z lineage,
now the 1551z host); 150 = 8910 CLOSED (1219z); 151 = 9244 CLOSED
(1219z); 152 = 9303 (1243z); 153 = 9355 (foreign host); 154 = 9463
CLOSED (1330z); 155 = 9492 CLOSED (1300z); 156 = 9496 (1423z lineage,
now the 1651z host); 157 = 9498 (1400z stake, now the 1551z host);
158 = 9609 (1300z lineage, now the 1651z host); 159 = 10502 (1523z);
160 = 10583 (1522z). **This kit is the from-scratch class-11038
battery (viable_rank 161, groups_served 3), the thirteenth u62-band
queue item** (claim 2026-12-23-1649z-11038-battery-claim.md).

Session-context disclosure (1649z): this session earlier rebuilt the
9609 kit and took it over (2ee4c97f79), then detected the 1651z
session's takeover 9a1b7671de (k18cal 16:55:51Z, runner 16:56:10Z,
push 16:56:59Z - preceding this session on every marker) and
**yielded 9609 to the 1651z lineage** (b28823d442; duplicate runner
killed, 0 additional raws published; the 4 keys the duplicate runner
completed match the 1651z ck2 node-exact - a 4-key cross-host
consistency record). This session also rebuilt the 9496 kit locally
(unpublished) and detected the 1651z takeover 8b0ddfe3e6 at the
pre-launch tip re-check -> discarded with 0 files published and no
runner launched. It now stakes the next unclaimed queue item.

## Keys (62, machine-extracted from the published u62 children CSV)

- 62 keys (unknown_r6 = 62 exactly), machine-extracted from the
  published u62 children CSV (git blob 121584c039ce...; fetched
  full, 12,083 data lines); the extraction filter re-reproduces
  keys-9609.txt byte-exact against the same CSV on this host ->
  **keys-11038.txt is the 27th consecutive extraction**. legal mean
  107.355 (min 92, max 115), 0 dup s5_index, 0 dup key, 0 winchild
  keys. sha256 23aefc45c67bcda12ca35fa2233c8bc98ad55fea8c49c47c7c10d
  85d095d57b2 (pinned in MANIFEST-sha256).
- **Serves-classes closure: {8176, 9176, 11038, 11941, 14497}**;
  4 dual-service keys: 320430 (9176), 273111 (8176), 388543 (11941),
  388535 (14497).

## Registry cross-check (pre-measurement)

- Registry rebuilt on this host from the published chain (base
  published-verdict-rows.csv + addenda 1-8 + costchild-verdict
  16246/6653 + closure CSVs 8910/9244/9463/9492): **2,207 unique
  kids / 105 WIN rows, 0 verdict conflicts** (matches the published
  post-state pins 2,257 pair-unique / 2,207 kids / 105 WIN / 115
  kits on kids and WIN; this host's quick rebuild attributes the
  6653 closure rows to a synthetic kit label, so its pair-unique
  row count is not comparable - the kid set is).
- Intersection with the 62 keys: **1 pre-measured key: 273111**
  (dual-service 8176+11038; LOSS(2) @15M, gate 5,007,438 / third
  5,802,745, from n11-8176-battery-1050z-20261219, base registry
  row), **0 WIN rows** -> **11038 is not citation-closable**; a
  from-scratch battery is required.
- 273111 is re-measured by this battery as a cross-host
  reproduction. The 8176 kit is an old-format kit (2026-12-19) that
  ships no per-key gate/third raws, so the re-measurement is a
  first cold start whose node counts cross-check against the
  registry row. **61 first cold-starts + 1 cross-host
  re-measurement.**
- In-flight sweep: partner classes 8176 (battery closed 12-19, not
  in flight), 9176 / 11941 / 14497 (no batteries exist) -> no
  in-flight overlap; the per-key pre-push done-marker re-fetch
  before every publish prevents any clobber.

## Kit provenance

- Scripts sed 9609 -> 11038 from the published 9609 kit (6 files,
  inverse roundtrip byte-exact 6/6, 0 natural 11038 tokens in the
  engines; engine pins unchanged: jsreplay.js 845856175d3c...,
  third_impl.js 08ea958ff59c...). audit_11038.py is the fixed-audit
  lineage 8th (6126 -> 6538 -> 7710 -> 7869 -> 9492 -> 9498 ->
  9609 -> 11038).
- k18cal START PASS on this host at stake time: gate pp1/pp2
  node-exact 2,794,769 result=2; third 3,206,199 ttHits 1,825,665
  ttOverwrites=66,792, clean, quads=95,670, memoPower=22 - all pins
  match (raws shipped in output/raw/).
- Fixed audit on the done set at stake time: **0 done keys,
  trivially 0/0**.
- Runner: parallel_slice_11038.sh, maxpar 2 (host has 2 cores),
  STOP_AT_WIN, no done-marker skips. Per-key raws publish as keys
  complete; pre-push per-key done-marker re-fetch before every
  publish.

## Epistemic state (repeated)

- **11x11 empty board UNKNOWN** (unchanged). **Verdicts are NOT
  consumed.** All rows are adoption-pending scratch.

Kit root: research/experiments/n11-11038-battery-1649z-20261223/
(MANIFEST-sha256 pins the stake-time state; per-key raws and closure
additions are output-side, disclosed per the lane convention).
