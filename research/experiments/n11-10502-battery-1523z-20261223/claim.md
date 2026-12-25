claim (1523z): class-10502 battery — u62-band viable_rank 159 = 10502@62
from-scratch 62-key STOP_AT_WIN battery STAKED (adoption unchanged,
verdicts not consumed)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone.
- Class 10502 (groups_served 3, unknown_now = 62 exactly) is the next
  unclaimed u62-band queue item in published viable_rank order (159).
  Ranks 139-158 are all claimed or closed (139 = 3984 closed; 145 =
  6653 CLOSED; 150 = 8910 CLOSED xchecked twice; 151 = 9244 CLOSED
  STOP_AT_WIN terminal WIN child 321506; 154 = 9463 CLOSED STOP_AT_WIN
  terminal WIN child 323909 dual-service 9463+13080; 155 = 9492
  CLOSED STOP_AT_WIN terminal WIN child 199163 dual-service 9492+6532;
  156 = 9496 active 1423z host; 157 = 9498 active 1400z host; 158 =
  9609 active 1300z host; others in-flight per the kit README).
- 62 keys machine-extracted from the published u62 children CSV (git
  blob 121584c039ce... byte-exact, 663,972 B); extraction filter
  re-reproduces keys-9609 AND keys-9496 (both cross-host published)
  byte-exact on this host. legal mean 106.161 (min 82, max 113), 0
  dup, 0 winchild. sha256 fb438e3d56f7cc6e...
- Serves closure {4508, 7626, 9274, 10502, 13170}; 4 dual-service keys
  (321947/9274, 348522/13170, 272612/7626, 166805/4508). A WIN on any
  of them would close a second class.
- Registry cross-check (fresh post-state 2,257/2,207/105/115 rebuilt:
  addendum-8 chain pins reproduce exactly, then the 8910/9244/9463/
  9492 closure CSVs extend it, 0 conflicts): 1 registry row among the
  62 (by kid across all kit classes) — 166805 (4508 kit, LOSS(2)),
  row_raw node counts identical to the reused per-key raws -> **not
  citation-closable**.
- In-flight sweep: **272612 IS pre-measured** in the active 7626 kit
  (LOSS(2) @15M, done 05:28:19Z, gate 4/4 node-exact 5,283,919, third
  A/B pair-identical 6,227,358; 4 per-key raws copied byte-exact, all
  git blob sha1 verified). **166805 IS pre-measured** in the active
  4508 kit (LOSS(2) @15M, done 21:38:11Z 12-22, gate 4/4 node-exact
  4,018,500, third A/B pair-identical 4,692,869; 4 per-key raws copied
  byte-exact, all git blob sha1 verified; registry row_raw
  cross-check exact). 321947 is in the u58-band 9274 kit's 58 keys but
  NOT among its 5 measured keys (that battery HALTED at first WIN
  0430z; its WIN children do not serve 10502). 13170 has no battery
  kit. **2 pre-measured keys (both LOSS(2)); 60 first cold-starts.**
- Kit scripts sed 9609->10502 (6 scripts inverse roundtrip
  byte-exact; 0 natural 10502 tokens in the engine files; jsreplay.js
  / third_impl.js / k18.csv byte-identical, engine pins unchanged);
  k18cal START PASS 15:30:33Z on this host (gate 2,794,769 node-exact
  pp1/pp2, third 3,206,199 ttOv 66,792; independent host reproduction,
  raws shipped); fixed audit 2 done keys PASS=2 FAIL=0 at stake time.
- Session disclosure: this session re-checked main at start and
  confirmed 9496 (1423z host, 10/62), 9609 (1300z host, 2/62), 9498
  (1400z host, 2/62) and 7869 (1400z host) all active — none touched;
  9463/9492/9244/8910/6653 are CLOSED and untouched. No 10502 claim
  or experiment directory existed at the pre-push re-check.
- **10502 measurement owned by this host (1523z lineage); parallel
  instances should not duplicate.** In-flight batteries
  4508/4933/6126/6536/6538/7118/7626/7710/7869/9303/9355/9496/9498/
  9609 were not touched.

## Closure (1330z takeover lineage, 2026-12-25)

- The 0950z measurement host went silent 110+ min past ck29
  (e90cf51f 11:42:38Z); the 1330z session staked the
  measurement takeover (bf53ea2f 13:31:46Z), bridged the kit
  (65 core + 98 raw files git-blob-sha1 exact), and ran
  runners r11/r12 through a 14:27Z env reset (disclosed
  d21b189c) to the STOP_AT_WIN terminal. Closure is a scope
  extension of the measurement takeover, disclosed here.
- Terminal state: 56/62 measured - 55 LOSS(2) + 53162
  WIN(1) @30M battery (gate @15M INDET, b1-b4 WIN node-exact
  18,069,983, third A/B pair-identical WIN 21,670,264 /
  11,648,128 clean) - the first WIN witness for class 10502.
  6 keys unmeasured, moot per stop-first-win.txt
  (STOP_FIRST_WIN 15:09:56Z).
- Closure pipeline on the full done set: merge_raw 240 gate /
  118 third rows (priority-order full rebuild); build_verdict
  56 rows, exactly 1 flagged row = the documented 369389
  gate-INDET@30M / third-LOSS@60M supp case (Addendum-1,
  0405z); fixed audit 55 PASS + 53162 WIN-flags only
  (WIN-gate-row / WIN-third-row, the 8910/14204 convention;
  all other 53162 invariants hold); k18cal START 14:32:55Z +
  END 15:19:50Z PASS (all brackets gate 2,794,769 /
  third 3,206,199 / ttOv 66,792 node-exact).
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's alone.
