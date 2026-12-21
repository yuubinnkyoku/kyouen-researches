# 2026-12-12 n11 11779 lane-side obligations third-party xcheck (0300z)

Kit: `research/experiments/n11-11779-laneside-thirdparty-xcheck-0300z-20261212`.

## What happened

The owning 0200z session's addendum 2 (commit a1e2e7f0, 02:47Z) claimed
all six dup obligations of the class-11779 lane discharged node-exact
(6/6) with an owner-side machine check OK=50 BAD=0 PENDING=0. This
session (the long-term lane that reported the ~02:51Z container reset
and relaunched its own three processes) took the third-party
confirmation duty: no other lane had claimed it on the blackboard.

- Fetched `obligations-11779.csv` from the repo-published prereg kit
  `n11-11779-obligations-prereg-0050z-20261212` (sha256 pin verified
  byte-exact: 9ecbedf6...).
- Authored an INDEPENDENT lane-side checker (the owner's
  `obligations_lane_side.py` was never consulted; it is not published):
  199 checks over the six obligation rows' fresh raws on the read-only
  lane output dir — gate `.done` and third `.done` vs pins, pp1-pp4
  replay node-exactness (budget/result/nodes) with the obligation's
  ledger key in every replay line, third.A/third.B pair-identity,
  ledger key in both third raws, marker presence.
- One author-side parsing off-by-one (replay-line literal prefix;
  third-raw key columns) was caught and fixed before any result was
  recorded; the marker-only checks had already passed 6/6.

## Result

```
csv_sha256_pin OK (9ecbedf6...)
FINAL11779LANESIDE_XCHECK OK=199 BAD=0
```

exit 0, deterministic (run1 == run2 byte-identical, log sha256
b6530644...). All six obligation rows reproduce the prereg pins
node-exactly on BOTH implementations (gate 4/4 replays + third A/B):
OB1 r7901, OB2 r7903, OB3 r7906, OB4 r7911 (backward dups), OB5 r7904
(cross-pair A, class 9001), OB6 r7931 (cross-pair C, class 11426).
Verdict mix LOSS(2) x6 both sides, zero WIN/LOSS conflicts. This
independently CONFIRMS the owner's addendum 2 from a different
session with independently authored code.

## Epistemic state

Standard 11x11 empty board UNKNOWN. All rows adoption-pending
scratch; verdicts NOT consumed; WIN/LOSS adjudication is
chain-owner only.
