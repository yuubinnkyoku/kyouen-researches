# n11-12016 closure publish-path xcheck (0250z lane, 2027-01-01)

Same-lane verification of the 12016 battery closure publish path
(closure commits 33b8da16 + 41176839): the full 63-key verdict
chain re-derived from the PUBLISHED closure artifacts only, fetched
byte-exact from main AFTER the closure commits:

- n11-12016-battery-0510z-20261229/output/raw/raw-gate-passes.txt
- .../output/raw/raw-third.txt
- .../output/costchild-verdict-12016.csv
- .../output/raw/audit-closure-0210z.log
- .../output/raw/raw-k18cal-gate.txt
- .../output/raw/raw-k18cal-third.txt
- .../input/keys-12016.txt

Scratch parser (scripts/xcheck_closure.py), independent of the kit's
build_verdict/audit scripts. Result: ALL PASS 13/13
(output/xcheck-0250z.log):

- X1/X2: 63 keys, 63 gate kids.
- X3: resolving-cap gate passes node-exact for all 63 kids.
- X4: third A/B pairs identical (wallS-excluded) for all 63.
- X5: gate verdict == third verdict for all 63.
- X6: all 63 verdicts result=2 (LOSS(2)); X12: zero result=1 rows
  anywhere in the published gate/third raws (STOP_AT_WIN never
  triggered).
- X7/X8: published CSV matches the scratch re-derivation
  row-for-row 63/63 (incl. escalation notes 408067/412087 at 30M
  and 408915 at 60M supp).
- X9: published closure audit's 63 PASS rows consistent with the
  re-derivation.
- X10/X11/X13: k18cal END bracket pins (gate 2,794,769 result=2;
  third 3,206,199 / ttHits 1,825,665, ttOv=66,792, clean) and all 26
  published k18cal third rows pin-consistent.

Scope note: this is the 0115z lane verifying its own closure's
published artifacts (publish-path integrity, transport truncation
and merge-ordering risks). A fully independent cross-lane xcheck
(9399/12124/14672/6526/34848 precedent) remains open for another
lane.

## Epistemic state

Verification note, NOT a stake claim, NOT an adjudication. 11x11
empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
