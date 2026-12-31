# MANIFEST — three-row-q4-frontier-cofactor-20261231

Scripts (this kit):

- scripts/verify_fo_frontier.js — sha256 187efb3309f6017e4a32184bd544cc280fd1cf142ed944f2b02118f7ec09a675
  (parameterized constructive verifier; gates G1-G4 + combo gates; usage
  `node verify_fo_frontier.js <s> '<facs>' <mult>`; smoke-tested on the
  published mult=105 winner)
- scripts/make_extract.sh — sha256 d684cd9ed290aae12164c07abc1d2c6e0b85a01b45c9ddca095ac916b3771c79
  (excerpt builder: header/GROUP/RESULT/STATS lines + first N HIT lines +
  HIT count + full-file sha256)

External (published, unmodified, not republished here):

- engine.js — three-row-q4-cofactor-filter-20261231/scripts/engine.js,
  sha256 3f4183c32b551711e03dba1f3b6639669bc215e156df000aaae25a738ab218cc
  (selftest 35 PASS; local execution copy verified byte-identical)
- combo_verify.js / first_occurrence.js —
  three-row-q4-mult-first-occurrence-20261231/scripts/
  (rolling-hash verified against the published blobs:
  first_occurrence.js len 18105 h1 130791669 h2 937311279442461;
  combo_verify.js len 7105 h1 3620282093 h2 454138900542529;
  combo_verify selftest ALL VERIFIED 9 spans)

Output files:

- output/control_neg_21mult.txt — sha256 b10c3b58edf5d9973c775381a1ebe7f91b01fe70e71da98efa048fa81d6efb36 (full file)
- output/control_pos_s0only_extract.txt — excerpt; full file
  control_pos_s0only.txt sha256 2a9f24e9f06b878fb106100eea3b3b2637cdc146625752cc1beefa02c4db7957
  (not republished in full; reproduction command:
  `node engine.js run "22:1e14,26:1e16,33:1e17,35:1e15,42:1e12,56:1e10,70:1e15,126:1e14" out.txt s0only`)

Production outputs:

- output/prod_g1_98_196_55_77_65_91.txt — sha256 aea46142f586d456563a1629d8ec6454de65902cf77ccbec83695587bb552be2 (full file, 285 HIT lines)
  reproduction: `node engine.js run "98:1e20,196:1e20,55:1e21,77:1e24,65:1e23,91:1e27" out.txt`
- output/verify_fo_g1.txt — constructive verification of the six new first
  occurrences (sha256 f48f388608b1551691915313e71b8fb22e42734676c419cd048b6e438b0bad29)
- output/verify_sympy_g1.txt — sympy factorint independent verification
  (sha256 306ca5761f5b49c121b0a4285d09f4a3c28b32baf5acceae0855888df89c3105)