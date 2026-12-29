# 2026-12-29 15:16Z - u62/u63 active-fleet dual-key xcheck (1516z lane)

Independent third-party xcheck of the active battery fleet's keyset
structure and of the two realized cross-kit determinism witnesses.
Kit: research/experiments/n11-u63-fleet-dualkey-xcheck-1516z-20261229/
(scratch parser xcheck_u63_fleet_dualkey.py; NO kit scripts imported
or executed; 25 published artifacts re-parsed from scratch, git-blob
SHA-1 verified locally with hashlib, spot-checked against the API
status SHA 6/6).

## Result: ALL PASS 375/375, 0 FAIL

- X1-X2: the 9 active/terminal batteries (u63: 6526, 9399, 10897
  TERMINAL, 11868, 12016, 12124; u62: 34070, 34848, 34849 COMPLETE)
  hold 564 key-slots with 562 unique kids: pairwise key-disjoint
  except exactly 2 dual-service kids, 383887 (serves 10897 + 11868)
  and 962312 (serves 34848 + 34849). Zero remaining-remaining and
  zero done-remaining cross-battery overlap: no citation/skip savings
  are available across the active fleet and none were missed.
- X3-X8: both dual kids are REALIZED cross-kit determinism
  witnesses, verified node-exact across kit lineages, hosts and
  takeover generations; only wall times differ. 383887: gate pp1-pp4
  9,223,315 nodes result=2 in both kits (walls 141-147s vs 130-137s),
  third A/B 10,981,986 / ttHits 5,497,685 / quads 95,670 /
  ttOverwrites 6,787,683 clean pair-identical in both kits; legal
  probe byte-identical. 962312: gate pp1-pp4 7,247,656 result=2
  (walls 189-214s vs 88-93s), third A/B 8,560,363 / 4,473,107 /
  95,670 / 4,366,118 clean pair-identical; two-impl concordant
  (gate result == third result == 2) in all 4 kits; done markers
  KEY_DONE capres=15000000 res15=2 in both kits of each kid.
- X9: done-snapshot consistency at ~15:38Z: 260 done measurements,
  per-battery 27/14/29/14/26/13/29/46/62, all in-keyset; both dual
  kids done in BOTH of their batteries.

## Fleet progress snapshot (~15:38Z)

- 260/564 key-slots measured across the 9 kits (46.1%); 270 key
  measurements remain in the 7 in-flight batteries (6526: 36, 9399:
  49, 11868: 49, 12016: 37, 12124: 50, 34070: 33, 34848: 16);
  10897 STOP_AT_WIN terminal (34 unmeasured); 34849 COMPLETE 62/62.
- Scan-level context (1450z bandscan per-class CSV): 281 viable
  classes, 16,984 unknown r6 key-slots; 7 citation-closable classes
  pending chain-owner adjudication; 8816 excluded (winchild).

This is the first published cross-kit witness verification of the
u62/u63 wave (the 12124 prior-measurement disclosure verified
within-kit warm keys; earlier closure xchecks verified within-kit
consistency). It strengthens independent verifiability of the
battery-chain evidence: the pinned engines reproduce node-exact
across different kit lineages and takeover generations.

Epistemic note: artifact-structure and cross-kit reproducibility
verification only; no engine re-run; no verdict adjudication.
11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.
