# X2 — external mutations (scratch copies, 19:43-19:45Z)

All mutations applied to scratch copies of the published
`scripts/circle70_closure.py`; the published kit was never touched.
Detection = check FAIL (allPass=False) or data mismatch vs published log.json.

| ID | mutation | detection |
|---|---|---|
| MUT-A | P(70) pin 273532060494346 -> 273532060494345 | **KILL**: CHK-CONSTS FAIL |
| MUT-B | k=4 budget numerator 27913 -> 27914 (pin assert kept) | **KILL**: CHK-CONSTS FAIL (b4=273666666666666) |
| MUT-C | det4 -> always 0 | **KILL**: CHK-ENUM70 (k=4 cyclic 4 candidates — the 4 closed sets were accepted as "cyclic") + CHK-CONTROL-NEG |
| MUT-D | closure filter -> always True | **KILL**: 2 FAILs (cyclic candidates appear among non-closed sets) |
| MUT-E | enumeration domain maxlen2 min(., 34) | **non-kill** (structural: the 24 elements of length^2 in (34,50] are never used by any admissible set — consistent with the 1910z selfcheck finding pool=72 (classes <= sqrt34); domain superset is harmless) |
| MUT-E2 | enumeration domain maxlen2 min(., 29) | **KILL**: CHK-K4-STRUCTURE FAIL (enumerated 0 — sqrt34 class is load-bearing) |
| MUT-F | t2 units += (1,1); also closure sign flip (sx-ud, sy-ud) | **non-kill** (no admissible W sums to +-unit under bound2, so the t2 closure filter carries no mass; disclosed) |
| MUT-G | bound2 = bound (drop the -10^12 for the t=2 extra length) | allPass=True at check level, **detected at data level**: t2 enumerated 476 -> 122288, t2 closed 0 -> 920 (vs published log) |

## Robustness observation (recorded, not an erratum)

CHK-ENUM70 asserts only `cyclic == 0` per k and per t2; the enumerated/closed
counts (28/4, 4740/28, 122288/184, 476/0) appear in the log data but are not
asserted, so MUT-G passes the checks and is caught only by comparing data with
the published log. The published values are correct (XR2 pins all of them
independently via the complement-side enumeration, including set-level equality
of the closed sets). Recommendation for future re-implementations: pin the
counts in asserts. Decision belongs to the chain-owner.

MUT-C detail: with det4 forced to 0 every quadruple is "concyclic", so all 4
k=4 closed sets become cyclic candidates and the positive control NEG
(non-concyclic quadruple det != 0) fails — two independent alarms.

MUT-E/MUT-F are honest non-kills: the sensitivity band of those specific
filters has no mass at n=70. They do not indicate unsoundness (the filters are
necessary conditions; unused domain elements and empty t2 closure mass are
consistent with the self-check kit's independent findings).
