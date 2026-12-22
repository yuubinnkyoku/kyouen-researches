# claim (2020z): 29828-closure cross-host xcheck â 3 closure keys reproduced node-exact on a second host, 67/67 checks PASS (adoption unchanged, verdicts not consumed)

- Third-party fresh-cold reproduction of the 29828 battery closure
  (1830z, STOP_AT_WIN terminal 3/61, commits 2ff855bc07 /
  5244464959): 886604 LOSS(2) gate 2,916,921 / third 3,330,528;
  889273 WIN(1) gate 5,755,517 / third 6,789,250 (dual-service
  29828+34796, second independent host reproduction of a WIN child
  in this lane); 889588 LOSS(2) gate 3,794,437 / third 4,368,389
  (post-stop in-flight completion).
- Protocol: gate 4 fresh-cold @15M + third A/B @15M, sha-pinned
  engines (jsreplay 845856175d3câ¦, third_impl 08ea958ff59câ¦),
  STOP_AT_WIN disabled, published measure_one_29828.sh.
- Result: 67/67 checks PASS, 0 FAIL; published-vs-fresh field diff
  wall_s-only; compare output 2-run byte-exact; killed-slice resume
  event (889588, 300s bash timeout, skip-grep resume, zero data
  loss) disclosed.
- Kit: research/experiments/n11-29828-closure-xcheck-2020z-20261222/
  (MANIFEST-sha256 self-pin true-empty hash; published raws included
  under input/published/ for self-contained re-run).
- Adoption stays with the chain owner (1830z); all closure rows
  remain adoption-pending scratch; verdicts NOT consumed.
- 11x11 empty board UNKNOWN (unchanged).
