# 2027-01-02 05:15Z: n11-12243 cross-lane xcheck batch 2 (414334 + 329680 + 414387) - 21/21 processes node-exact, coverage 6/63

Second cross-lane remeasure xcheck batch of the measurement-complete
n11-12243 battery (63/63, u63 rank 221). Keys 414334, 329680, 414387:
the next three lightest un-xchecked keys by gate nodes.

Kit: `research/experiments/n11-12243-414334-329680-414387-xcheck-0515z-20270102/`

- 414334: legal 101==; gate g1-g4 @15M 4/4 node-exact 5565213
  result=2 == published pp1-pp4; third X/Y pair-identical result=2
  expansion=6593725 ttHits=3413129 ttOverwrites=2404562 clean.
- 329680: legal 104==; gate g1-g4 @15M 4/4 node-exact 6004012
  result=2 == published pp1-pp4; third X/Y pair-identical result=2
  expansion=7187202 ttHits=3688071 ttOverwrites=2994273 clean.
- 414387: legal 104==; gate g1-g4 @15M 4/4 node-exact 6022333
  result=2 == published pp1-pp4; third X/Y pair-identical result=2
  expansion=7138327 ttHits=3620782 ttOverwrites=2945783 clean.
- Verify G1..G5 ALL PASS all three keys first run (fail-closed stdlib
  verifier; G5 published-vs-xcheck field-exact, tag+wall_s excluded).
- Tamper 4/4 fail-closed (T1 first attempt was a no-op pattern,
  correctly exit 0; retried with matching pattern: exit 1, 5 FAIL;
  T2/T3/T4 exit 1); restore 4/4 byte-identical (sha256-checked);
  clean rerun ALL PASS exit 0.
- Published rows fetched from main, git-blob-SHA verified byte-exact
  (locally computed blob sha1 cross-checked against GitHub API
  values). Engine pins sha256-verified against the standing pins.
  Fresh-cold processes from pinned engines; battery kit untouched, no
  verdicts consumed, no adjudication.
- 12243 xcheck coverage after this kit: 6/63 (54559 same-lane; 376975,
  387417, 414334, 329680, 414387 cross-lane).

11x11 empty board UNKNOWN. This is an independent-verification
statement about published measurement evidence, not a verdict.
WIN/LOSS adjudication is the chain owner's exclusive right.
