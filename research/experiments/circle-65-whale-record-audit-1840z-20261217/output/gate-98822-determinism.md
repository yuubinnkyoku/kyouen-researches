# gate-98822 determinism

- engine: canon65.js sha256 451556e152272cab4927d44b26fcf7960b75f7e49780d7b17018cd4eddd0f48c
  (rebuilt from published blobs: grind65_precompute.js git blob e697ced8aa79fca4e6556707cf3ecf9b27f62aca lines 1-1421 + canon_section.js sha256 44dbb5fa…)
- plan: canon-plan65 71,571 orbits sha256 08ae539ac507d76317e77e52f31edf83def361a594157b9e529cddae24f4b6c3
- command: node canon65.js canon-slice65 --plan plan65.jsonl --rep 98822 --out gate-98822.jsonl --thresh 100000000 --budget-ms 240000
- run 1: complete in a single window. record 553 lines, 181,872 bytes,
  sha256 cb688492f3c9edf7584afb3f376891a57f76499e32e25af0aa4b00af4e4a49a3
- run 2 (fresh output file gate-98822b.jsonl): byte-identical (cmp: no difference),
  sha256 cb688492f3c9edf7584afb3f376891a57f76499e32e25af0aa4b00af4e4a49a3
- progress65 accounting (both runs): doneSlices=121, doneC=1,220,395,944 (=e, 100%),
  invariant OK, leaves=17,389,347, closed=176,961, closedMultSum=1,415,688, cyclic=0,
  nodes=58,139,688
- published-value match (1500z kit README): leaves/closed/closedMultSum/cyclic and
  121 slices all exact-match. The 1500z kit's own slice-val-98822.jsonl (63,855B,
  297 lines, 0 done) is a strict line-prefix of this record (297/297 lines identical),
  machine-confirming the 64KB truncation of the 1500z publication.
