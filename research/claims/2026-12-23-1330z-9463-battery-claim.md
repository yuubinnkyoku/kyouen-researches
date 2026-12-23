# claim (1330z): class-9463 battery — u62-band viable_rank 154 = 9463@62
from-scratch 62-key STOP_AT_WIN battery CLOSED at terminal 5/62 (WIN child 323909
dual-service 9463+13080; adoption unchanged, verdicts not consumed)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone.
- Class 9463 (groups_served 3, unknown_now = 62 exactly) is the
  thirteenth u62-band queue item in published viable_rank order (154).
  Ranks 139-153 are all claimed or closed (139 = 3984 closed; 145 = 6653
  CLOSED; 150 = 8910 CLOSED xchecked twice; 151 = 9244 CLOSED STOP_AT_WIN
  terminal WIN child 321506; 152 = 9303 active; 153 = 9355 active; others
  in-flight per the kit README).
- 62 keys machine-extracted from the published u62 children CSV (git
  blob 121584c039ce... byte-exact, 663,972 B); extraction filter
  re-reproduces keys-9355 byte-exact on this host (27th consecutive
  extraction). legal mean 108.774 (min 92, max 115), 0 dup, 0 winchild.
- Serves closure {4364, 6503, 7486, 9463, 12225, 13080, 14767}; 6
  dual-service keys (274315/12225, 252065/14767, 323909/13080,
  268836/7486, 162812/4364, 199265/6503). A WIN on any of them would
  close a second class.
- Registry cross-check (addendum-8 post-state rebuilt, 2,244/2,194/101/
  111 pins matched): 0 registry rows among the 62 -> **not
  citation-closable**.
- In-flight sweep: 4364 kit has no done/gate for 162812; 13080 kit has
  no done for 323909; 6503/7486/12225/14767 have no battery kits.
  **0 pre-measured keys; all 62 first cold-starts.**
- Kit scripts sed 9355->9463 (inverse roundtrip 8/8 byte-exact, 0
  non-sed tokens), engine pins unchanged; k18cal START PASS 13:36:49Z
  on this host (gate 2,794,769 node-exact pp1/pp2, third 3,206,199
  ttOv 66,792; 10th host reproduction, raws shipped); fixed audit
  0 done keys PASS=0 FAIL=0 at stake time.
- Session disclosure: this session first attempted the 9355 resume,
  detected the foreign host's ck1 (4a079e7605 13:34:19Z) at the
  pre-push re-check, killed its duplicate runner (0 raws published)
  and yielded 9355 per the first-claim precedent before staking this
  item.
- **9463 measurement owned by this host (1330z lineage); parallel
  instances should not duplicate.** In-flight batteries
  4508/4933/6126/6536/6538/7118/7626/7710/7869/9244/9303/9355 were not
  touched.

## Closure addendum (1330z)

- STOP_AT_WIN terminal 5/62 at 14:23:51Z: WIN child 323909 (gate
  b1-b4 WIN node-exact 15,320,492 @30M after pp1-4 INDET @15M, third
  A/B pair-identical WIN 18,655,895, legal 92). First WIN witness for
  both 9463 and 13080.
- 4 LOSS(2) keys @15M: 274315, 252065, 268836, 162812 (all gate 4/4
  node-exact, third A/B pair-identical, clean).
- costchild-verdict-9463.csv 5 rows 0 mismatches; fixed audit 4 PASS +
  323909 WIN-gate-row/WIN-third-row flags only (8910 closure
  convention); k18cal START+END brackets pass.
- In-flight 199265 / 323864 lost to the ~14:31Z env reset without
  done markers; not in the closure, resume-safe.
- **11x11 empty board: UNKNOWN. Verdicts NOT consumed.** WIN/LOSS
  adjudication is the chain owner's alone.
