# 2027-01-02 05:30Z: n11-12243 cross-lane xcheck batch 3 (328199 + 382480 + 414284) - 21/21 processes node-exact, coverage 9/63

Third cross-lane remeasure xcheck batch of the measurement-complete
n11-12243 battery (63/63, u63 rank 221). Keys 328199, 382480, 414284:
the next three lightest un-xchecked keys by gate nodes.

Kit: `research/experiments/n11-12243-328199-382480-414284-xcheck-0530z-20270102/`

- 328199: legal 112==; gate g1-g4 @15M 4/4 node-exact 6091310
  result=2 == published pp1-pp4; third X/Y pair-identical result=2
  expansion=7191277 ttHits=3711664 ttOverwrites=2998728 clean.
- 382480: legal 110==; gate g1-g4 @15M 4/4 node-exact 6242312
  result=2 == published pp1-pp4; third X/Y pair-identical result=2
  expansion=7446415 ttHits=3802515 ttOverwrites=3252842 clean.
- 414284: legal 115==; gate g1-g4 @15M 4/4 node-exact 6360919
  result=2 == published pp1-pp4; third X/Y pair-identical result=2
  expansion=7495604 ttHits=3921279 ttOverwrites=3302410 clean.
- Verify G1..G5 ALL PASS all three keys first run (fail-closed stdlib
  verifier; G5 published-vs-xcheck field-exact, tag+wall_s excluded).
- Tamper 4/4 fail-closed (T1 5 FAIL, T2 3 FAIL, T3 1 FAIL, T4 1
  FAIL); restore 4/4 byte-identical (sha256-checked); clean rerun ALL
  PASS exit 0.
- Published rows fetched from main, git-blob-SHA verified byte-exact.
  Engine pins sha256-verified against the standing pins. Fresh-cold
  processes from pinned engines; battery kit untouched, no verdicts
  consumed, no adjudication.
- 12243 xcheck coverage after this kit: 9/63 (54559 same-lane; 8
  cross-lane: 376975, 387417, 414334, 329680, 414387, 328199,
  382480, 414284).

11x11 empty board UNKNOWN. This is an independent-verification
statement about published measurement evidence, not a verdict.
WIN/LOSS adjudication is the chain owner's exclusive right.
