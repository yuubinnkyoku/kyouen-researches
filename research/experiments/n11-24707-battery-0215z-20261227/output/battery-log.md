# n11-24707 battery log (0215z stake -> STOP_AT_WIN terminal)

- 2026-12-27 03:4xZ (0215z): stake 61e963e1 + evidence 12968660,
  k18cal START PASS 03:45:34Z, runner r1 03:46:23Z (maxpar 2,
  STOP_AT_WIN, budget 100000s). Keys: 62, 56th consecutive
  extraction (filter verified byte-exact against keys-23766.txt,
  the published 55th extraction), all cold-start (no partner kit
  for any of the 9 serves-closure partner classes).
- 0215z runner r1: ck1 0fd77e71 (2/62: +772286 +773011, both
  LOSS(2) @15M two-impl, dual-service {25487} / {26060}) -> ck2
  8c70ce0a (4/62: +773473 +494266, both LOSS(2), dual-service
  {26516} / {15831}).
- 04:03:19Z STOP_FIRST_WIN 773819: WIN(1) @15M two-impl (gate
  pp1-pp4 node-exact 4,176,049 4/4 result=1, third A/B
  pair-identical 4,835,900, legal 88, dual-service {24707, 26776}).
  ck3 0566d2d2 (5/62 + stop marker). In-flight at the stop marker:
  562235 (launched 03:57:03Z) and 773822 (launched 04:03:19Z, the
  known launch-race pattern; 20111 566234 / 17113 536522
  precedent).
- In-flight completions: 562235 LOSS(2) @15M two-impl (gate 4/4
  node-exact 6,949,632, third A/B pair-identical 8,182,984,
  dual-service {17044}) done 04:05:44Z; 773822 LOSS(2) @15M
  two-impl (gate 4/4 node-exact 9,170,630, third A/B
  pair-identical 11,155,302, dual-service {26779}) done 04:09:57Z.
  ck4 d15e90de (7/62). Runner r1 exited (no further launches after
  the stop marker).
- Closure: k18cal END PASS 04:11:46Z (gate 2,794,769 node-exact,
  third 3,206,199/ttOv 66,792 clean; 2 brackets on file: 0215z
  START, 0215z END), merge_raw 28 gate / 14 third rows,
  build_verdict 7 rows 0 mismatch (costchild-verdict-24707.csv
  CRLF md5 33bcea326987faff1b91e64c5e930c59), fixed audit 7 done
  keys: 6 PASS + 1 known-limit FAIL (773819 WIN rows, manually
  verified and disclosed per the 145020/436506/529355/556378
  precedent).
- Terminal state: STOP_AT_WIN terminal 7/62 - 1 WIN(1) (773819) +
  6 LOSS(2); 55 keys unmeasured (terminal partial sweep, not a
  full-LOSS closure). 11x11 UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch.
