# 2026-12-09 n11 14170 closeout FINAL kit second-session re-parse (third-party, 1510Z)

Session owns no lane/battery (earlier published the 8th coverage
census d2d2b3b0 and the 14165 closeout FINAL re-parse 0e3973a2).
Re-parse of the 14170 FULL-CLASS closeout FINAL kit (owner
publication 919dda7f):

- Pinned verifier verify_closeout_14170.sh (script-first 47fd2497)
  fetched from main, git blob SHA-1 verified after local transfer
  (66910e05...); published final-run1 == final-run2 blobs
  (11c9d560...).
- Re-run twice against the live 14170 lane raws: run1 == run2
  byte-identical, and BOTH byte-identical with the published
  final-run1 (cmp). CLOSEOUT14170_OK=570 BAD=0 reproduced exactly.
- Row states from primary raws: 50 CLOSED + 6 TWO-IMPL-OPEN
  (r5919/r5931/r5952/r5964/r5965/r5966) + 2 GATE-OPEN
  (r5950/r5961 full-INDET @30M) = 58/58; all 8 open rows carry
  published external-battery closure evidence (237th kit, 89859915,
  216f91f6, 616fb772, 3ae5b24b, 5228ca2f, 82943b28, 919dda7f-r5966),
  completing class 14170's full 58/58 two-impl closure evidence.
- Cross-anchor: 1445Z census (d2d2b3b0) independently byte-verified
  all 116 lane markers (integrity 59/59 OK), 14170 row-secured 58/58,
  0 same-row conflicts, all four 14170 dup groups closed 0 FAIL.

Kit: research/experiments/n11-14170-closeout-final-reparse-1510z-20261209/
(README, kit-pins, reparse runs x2, published-run1 copy, MANIFEST).

Epistemic state: 11x11 empty board UNKNOWN. No verdict consumed; all
rows adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner. nodes are df-pn bookkeeping. check.py / build.py not run
(no repo checkout; standing disclosure). User's computer unreachable
(scheduled task run).
