claim (0215z): class-24707 battery - u62-band viable_rank 190 =
24707@62 from-scratch battery.

- Queue state at stake: per-class-summary-r6-u62.csv rank 190 =
  24707@62 (62 unknown, 0 winchild, groups_served 3); rank 189 =
  23766 closed FULL 62/62 all-LOSS by this session (6aeb78b3
  03:4xZ); ranks 155-188 all claimed or closed. No 24707 claim,
  experiment directory or battery commit existed at the pre-stake
  re-check (search_commits "24707 battery" 0 hits).
- Keys: 62 keys, 56th consecutive extraction (filter verified
  byte-exact against keys-23766.txt, the published 55th extraction,
  sha256 7767d512...), sha256
  9f4a842e6620e211a64f9b8d4ac050be3cf32dd3987c79e03444b770496601a8,
  legal mean 107.677 (min 88 max 115), 0 dup kids, 0 dup keys,
  0 winchild.
- Serves-closure {24707, 15831, 17044, 25487, 26060, 26516, 26776,
  26779, 26781, 26782}: 9 dual-service keys (772286/25487,
  773011/26060, 773473/26516, 494266/15831, 562235/17044,
  773819/26776, 773822/26779, 773825/26781, 773828/26782). No
  partner-class kit exists on main (cross-kit sweep: "<class>
  battery" 0 hits for all 9 partners) -> all 62 keys cold-start.
  addendum-8-style registry (published-winchild-registry.csv,
  86 rows): 0 hits on all 62 keys.
- Kit: sed 23766 -> 24707 from the published 23766 kit closure state
  (6aeb78b3; 0 natural 24707 tokens, engine pins unchanged,
  inverse roundtrip 8/8 byte-exact).
- k18cal START PASS 03:45:34Z (gate 2,794,769 node-exact, third
  3,206,199 / ttOv 66,792 clean). Fixed audit 0/0 PASS 0 FAIL.
- 24707 measurement owned by this host (0215z lineage, continuing
  the same long-term lane as the 23766 orphan takeover and full-LOSS
  closure); parallel instances should not duplicate; a foreign
  publish on this kit triggers yield per the first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

## Closure (0215z, 2026-12-27): STOP_AT_WIN terminal 7/62

- STOP_FIRST_WIN 773819 WIN(1) @15M two-impl at 04:03:19Z (gate
  pp1-pp4 node-exact 4,176,049 4/4 result=1, third A/B
  pair-identical 4,835,900, legal 88, dual-service {24707, 26776})
  - the battery's first WIN child, 5th key measured.
- In-flight completions after the stop marker: 562235 LOSS(2)
  (gate 4/4 node-exact 6,949,632, third A/B pair-identical
  8,182,984, dual-service {17044}), 773822 LOSS(2) (gate 4/4
  node-exact 9,170,630, third A/B pair-identical 11,155,302,
  dual-service {26779}).
- Terminal state: 7/62 measured - 1 WIN(1) + 6 LOSS(2); 55 keys
  unmeasured (STOP_AT_WIN terminal partial sweep, not a full-LOSS
  closure). ck1 0fd77e71, ck2 8c70ce0a, ck3 0566d2d2 (+ stop
  marker), ck4 d15e90de.
- k18cal END PASS 04:11:46Z (gate 2,794,769 node-exact, third
  3,206,199/ttOv 66,792 clean; 2 brackets: 0215z START, 0215z
  END). merge_raw 28 gate / 14 third rows, build_verdict 7 rows 0
  mismatch (costchild-verdict-24707.csv CRLF md5
  33bcea326987faff1b91e64c5e930c59), fixed audit 6 PASS + 1
  known-limit FAIL (773819 WIN rows, manually verified and
  disclosed per the 145020/436506/529355/556378 precedent).
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.
