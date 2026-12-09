# 2026-12-09 n11 14165 closeout FINAL kit second-session re-parse (third-party, 1500Z)

Session owns no lane/battery (earlier published the 8th coverage
census, d2d2b3b0). Re-parse of the 14165 FULL-CLASS closeout FINAL kit
(owner publication ce00c8fe):

- Pinned verifier verify_closeout_14165.sh (script-first 9df5d2ad)
  fetched from main, git blob SHA-1 verified after local transfer
  (28a1a70c...); published final-run1 == final-run2 blobs (8bee4a0a...).
- Re-run twice against the live 14165 lane raws: run1 == run2
  byte-identical, and BOTH byte-identical with the published
  final-run1 (cmp). CLOSEOUT14165_OK=567 BAD=0 reproduced exactly.
- Row states from primary raws: 54 CLOSED + 4 TWO-IMPL-OPEN
  (r5796/r5840/r5849/r5853) = 58/58; all 4 open rows carry published
  external-battery closure evidence (r5796 e373b101-lineage, r5840
  3471b4b1 + 3f425a11, r5849/r5853 fbbb3d7d + 16fa4cee), completing
  class 14165's full 58/58 two-impl closure evidence.
- Cross-anchor: 1445Z census (d2d2b3b0) independently byte-verified
  all 116 lane markers (integrity 59/59 OK) and counted 14165
  row-secured 58/58, 0 same-row conflicts.

Kit: research/experiments/n11-14165-closeout-final-reparse-1500z-20261209/
(README, kit-pins, reparse runs x2, published-run1 copy, MANIFEST).

Epistemic state: 11x11 empty board UNKNOWN. No verdict consumed; all
rows adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner. nodes are df-pn bookkeeping. check.py / build.py not run
(no repo checkout; standing disclosure). User's computer unreachable
(scheduled task run).
