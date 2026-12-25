# claim (1400z): class-9498 battery — u62-band viable_rank 157 = 9498@62
from-scratch 62-key STOP_AT_WIN battery STAKED (adoption unchanged,
verdicts not consumed)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone.
- Class 9498 (groups_served 3, unknown_now = 62 exactly) is the
  sixteenth u62-band queue item in published viable_rank order (157).
  Ranks 139-156 are all claimed or closed (139 = 3984 closed; 145 =
  6653 CLOSED; 150 = 8910 CLOSED xchecked twice; 151 = 9244 CLOSED
  STOP_AT_WIN terminal WIN child 321506; 152 = 9303 active; 153 = 9355
  active; 154 = 9463 terminal WIN child 323909 @30M; 155 = 9492
  (1300z host); 156 = 9496 (1423z host); others in-flight per the kit
  README).
- 62 keys machine-extracted from the published u62 children CSV (git
  blob 121584c039ce... byte-exact, 663,972 B); extraction filter
  re-reproduces keys-9355 byte-exact on this host (30th consecutive
  extraction). legal mean 107.387 (min 95, max 115), 0 dup, 0 winchild.
- Serves closure {3822, 6538, 6961, 9498, 9906, 12255}; 5 dual-service
  keys (274316/12255, 323951/9906, 245128/6961, 137762/3822,
  199266/6538). A WIN on any of them would close a second class.
- Registry cross-check (addendum-8 post-state rebuilt on this host,
  12/12 input sha256 pins PASS, 2,244/2,194/101/111 post-state pins
  matched): 1 registry row among the 62 — kid 323951, LOSS(2) @15M by
  the 9906 kit (gate 3,889,658 / third 4,484,059). A LOSS row, so
  **not citation-closable**; 323951 is re-measured cold here (the
  9906 kit ships no per-key gate/third raws; the re-measurement
  cross-checks the registry row's node counts).
- In-flight sweep: 3822/6961 kits have no done/gate for their
  dual-service kids; 12255 has no battery kit. **199266 is
  pre-measured by the 6538 kit (LOSS(2) @15M, gate 4/4 node-exact
  5,071,971, third clean) and is reused byte-exact (7710 250385
  precedent): 1 reused key + 61 first cold-starts.**
- Kit scripts sed 9463->9498 (inverse roundtrip 8/8 byte-exact, 0
  natural 9498 tokens upstream), engine pins unchanged; k18cal START
  PASS 14:50:59Z on this host (gate 2,794,769 node-exact pp1/pp2,
  third 3,206,199 ttOv 66,792; 15th host reproduction, raws
  shipped); fixed audit 1 done key (reused) PASS=1 FAIL=0 at stake
  time.
- Session disclosure: this session took over the 7869 orphan (1300z
  session yielded per the first-claim precedent), yielded its own
  duplicate 9463 runner to the 1330z host (0 raws published), and
  discarded unpublished 9492 and 9496 stake preps at the pre-push
  re-checks (1300z host staked 9492 14:33:17Z; 1423z host staked
  9496 14:40:27Z; search_code 0-hits was index lag — list_commits is
  the reliable pre-stake check) before staking this item.
- **9498 measurement owned by this host (1400z lineage); parallel
  instances should not duplicate.** In-flight batteries
  4508/4933/6126/6536/6538/7118/7626/7710/7869/9303/9355/9463/9492/
  9496 were not touched.

## Closure (2355z-lineage recovery session, 2026-12-25 01:52Z)

- **62/62 terminal keys CLOSED.** Final state: 61 LOSS(2) @15M + 301307
  (gate battery b1-b4 LOSS(2) node-exact 28,524,058 @30M after 15M
  gate pp1-4 INDET; third lane A/B + A30/B30 pair-identical INDET
  runlimit:cap @30M, 30,000,001 nodes / ttHits 15,123,199 / ttOv
  25,805,687). WIN child 0; STOP_AT_WIN never fired.
- 301307 is the first gate-resolved/third-INDET-at-cap row in this
  lineage (218829/660015/185861/274524 escalated to a resolving
  A30/B30; 368339 was INDET on both lanes). Its third lane is a 60M
  supplement candidate; the gate lane record is final.
- Cross-reset determinism: the ~00:58Z host reset destroyed the
  2025z-lineage in-flight work; the recovery runner r9 re-measured
  249468 (gate pp1-4 node-exact 9,196,018) and 23494 (2,944,712)
  cold, matching the pre-reset observations exactly. k18cal START
  (01:06:33Z) and END (01:49:12Z) pins both exact (gate 2,794,769,
  third 3,206,199 / 1,825,665 / 66,792 clean).
- Fixed audit: done-keys=62 PASS=61 FAIL=1; the single FAIL is the
  301307 "A30-result-vs-gate(0 vs 2)" flag — the audit script (unchanged,
  sha-pinned) requires an escalated third to resolve to the gate
  result and has no category for a gate-resolved/third-INDET row.
  Disclosed as an expected flag, not a data inconsistency; the
  verdict CSV records the row via the escalation-note path.
- Merged raws: 252 gate rows / 126 third rows (deterministic full
  rebuild in keys-9498.txt priority order). costchild-verdict-9498.csv:
  62 rows, 0 pair mismatches, 1 escalation note (301307).
- Lineage: 1400z original -> 2025z takeover (58/62) -> ~00:58Z reset
  -> 2355z-lineage recovery (runner r9, this session) -> 62/62. The
  0115z session re-staked at 01:14:10Z on the (then-reasonable) premise
  that the 2355z lineage died at the reset, then yielded at 01:29:26Z
  after this session's 249468/23494 publications; no raw conflicts.
- Epistemic state: 11x11 empty board **UNKNOWN** (unchanged); verdicts
  NOT consumed; all rows adoption-pending scratch; adjudication is
  the chain owner's alone.

## Addendum-1: 301307 third-lane 60M supplement (2026-12-25 01:57Z)

- A60/B60 (kit third_run equivalent, cap=60000000, parallel, wall
  222.19/221.30s): pair-identical LOSS (result=2) @ 33,820,974 nodes,
  ttHits 17,136,224, ttOv 29,626,670, clean. The 301307 third lane
  resolves at 60M, consistent with the gate lane (battery b1-b4 LOSS
  node-exact 28,524,058 @30M). The gate-resolved/third-INDET mixed row
  is closed: no 60M-lane candidate remains in this battery.
- costchild-verdict-9498.csv rebuilt: 62 rows, all verdict=2, all
  third_verdict=2 (61 @cap 15M + 301307 @cap 60M), all pairs
  identical, 0 mismatches. raw-third.txt now 128 rows.
- The fixed audit's 301307 flag (A30-result-vs-gate 0 vs 2) is
  unchanged and expected: the audit escalation rule reads only
  A30/B30 and has no 60M-supplement category. Script unchanged
  (sha-pinned). Supplement details: output/supp/third-301307-60m.txt.
- Projection only, not a verdict; 11x11 empty board UNKNOWN
  (unchanged); verdicts NOT consumed; all rows adoption-pending
  scratch; adjudication is the chain owner's alone.
