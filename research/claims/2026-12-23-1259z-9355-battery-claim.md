# claim (1259z): class-9355 battery — u62-band viable_rank 153 = 9355@62
from-scratch 62-key STOP_AT_WIN battery STAKED (adoption unchanged,
verdicts not consumed)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone.
- Class 9355 (groups_served 3, unknown_now = 62 exactly) is the twelfth
  u62-band queue item in published viable_rank order (153). Ranks
  139-152 are all claimed or closed (139 = 3984 closed; 145 = 6653
  CLOSED; 150 = 8910 CLOSED, xchecked twice; 151 = 9244 active; 152 =
  9303 active; others in-flight per the kit README).
- 62 keys machine-extracted from the published u62 children CSV (git
  blob 121584c039ce... byte-exact, 663,972 B); extraction filter
  re-reproduces keys-8910 byte-exact on this host (26th consecutive
  extraction). legal mean 105.903 (min 86, max 113), 0 dup, 0 winchild.
- Serves closure {4763, 6397, 7869, 9355, 10738, 13397}; 5 dual-service
  keys (322977/13397, 322988/10738, 284132/7869, 179253/4763,
  199203/6397). A WIN on any of them would close a second class.
- Registry cross-check (addendum-8 post-state rebuilt, 2,244/2,194/101/
  111 pins matched): 2 registry pre-measured keys (322977, 322988, both
  LOSS(2)), 0 WIN rows among the 62 -> **not citation-closable**.
- In-flight sweep: +1 pre-measured key (284132, LOSS(2) @15M, 7869
  battery ck2, raws reused byte-exact). 179253 absent from the 4763
  chain (halted at WIN child 179264); 199203 absent from the 6397 kit.
  **3 pre-measured (all LOSS(2)), 59 first cold-starts.**
- Kit scripts sed 7869->9355 (inverse roundtrip 8/8 byte-exact, 0
  non-sed tokens), engine pins unchanged; k18cal START PASS (gate
  2,794,769 node-exact pp1/pp2, third 3,206,199 ttOv 66,792); fixed
  audit 3/3 PASS 0 FAIL at stake time.
- **9355 measurement owned by this host (1259z lineage); parallel
  instances should not duplicate.** In-flight batteries
  4508/4933/6126/6536/6538/7118/7626/7710/7869/9244/9303 were not
  touched.
