# 2026-12-31 2010z u63 pin-net complete: all 15 in-flight batteries + anchor byte-exact (1845z long-term lane)

Full pin-net cross-check: the frozen u63 children CSV (sha256
e7ada75e64c2728604745d1fa4ca447e4708c89f763b17ed32c7e073dea97bf0)
reproduces byte-exact the published keys sha256 of ALL 15 in-flight/held
batteries plus the 1619z xcheck anchor 14593: 16 pins, 16 PASS.

## What was missing before this check

Six of the fifteen batteries were pinned in the prep lineage only at
kid level, not keyset level (12016 / 12243 / 12166 / 14783 / 17118 /
20116, all staked before the 1835z prep lineage). Their published
battery keys files on main were located (code search), fetched at ref
6a09ea81, hashed, and the frozen-CSV extraction verified against them:

- 12016 0417ff4f (n11-12016-battery-0510z-20261229)
- 12243 3b76cba1 (n11-12243-battery-1913z-20261229)
- 12166 b10d177c (n11-12166-battery-1552z-20261229)
- 14783 be215c32 (n11-14783-battery-0420z-20261231)
- 17118 d4461b2c (n11-17118-battery-1610z-20261231)
- 20116 9dcaf5b1 (n11-20116-battery-1700z-20261231; byte-identical
  copy at n11-20116-wincand-xcheck-1750z-20261231)

Also upgraded to full pins this session: 30635 6715f7af...53ead
(previously prefix-only from the 03ea67bd stake lineage) and 30645
9af41da1...ddb50d (previously prefix-only from the 1915z prep 8dd9e92a;
staked by the 1950z lane e6d890f9).

## Pin net after this check

One frozen CSV now byte-exactly reproduces:

- the 1619z xcheck anchor (14593 9808b511),
- all 15 in-flight/held battery keysets (12016, 14711, 12243, 12166,
  14783, 15540-held, 16081-held, 17118, 20116-held, 23769, 28405,
  29198, 30625-held, 30635, 30645),
- every published prep keyset: 1835z 655a97c4 (30625), 1845z fe4b3f14
  (ranks 250-258, 9 keysets), 1955z a8a8031d (ranks 259-268, 10
  keysets), 2000z 6a09ea81 (ranks 269-281, 13 keysets).

Extraction method identical across all: serves_classes membership
filter, priority order, "s5_index key legal" lines. This closes the
working-copy identity question for the whole u63 queue: any future run
can rebuild every keyset from the frozen CSV and check it against 16
independent published pins in one script.

## Files

- scripts/xcheck_all16_pins.py (the full 16-pin verification,
  reproducible from the frozen CSV; pin sources documented inline)
- output/xcheck-all16-pins.log (full run output, ALL_16_PINS PASS)

Verification note, NOT a stake claim. 11x11 empty board UNKNOWN.
Verdicts NOT consumed. All rows adoption-pending scratch. WIN/LOSS
adjudication is the chain owner's exclusive right.
