# n11 u63 battery-campaign verdict census + WIN/LOSS conflict check (0005z lane, 2027-01-01)

Updated snapshot census of the u63-band battery campaign verdicts as of
2027-01-01 ~00:05Z, extending the 2230z census
(n11-u63-verdict-census-2230z-20261231, 7557a8ff): adds the 31762
battery (first 5 done keys) and the 23769 ck23 audit (36 keys, was 33
at the 2230z snapshot). Built from the latest published cumulative
audit log of each battery kit, all fetched byte-exact from main this
session (the 31762 audit was re-produced byte-identical in this
session's 916580 cross-remeasure kit, sha256 15f956d4...). Purpose
unchanged: cross-battery WIN/LOSS conflict detection (the "merge
worker caches, detect WIN/LOSS conflicts immediately" discipline) and
a campaign progress snapshot.

## Source audit logs (latest published per kit at fetch time)

- 12016: n11-12016-battery-0510z-20261229 output/raw/audit-takeover19-1455z.log (56 keys)
- 12166: n11-12166-battery-1552z-20261229 output/raw/audit-recover-1722z.log (38)
- 12243: n11-12243-battery-1913z-20261229 output/raw/audit-takeover6-1258z.log (45)
- 14711: n11-14711-battery-2025z-20261230 output/raw/audit-ck19-1939z.log (24)
- 14783: n11-14783-battery-0420z-20261231 output/raw/audit-takeover3-1455z.log (7)
- 15540: n11-15540-battery-1010z-20261231 output/raw/audit-ck2-1350z.log (3)
- 16081: n11-16081-battery-1610z-20261231 output/raw/audit-ck2-1645z.log (3)
- 17118: n11-17118-battery-1610z-20261231 output/raw/audit-ck1-17118.log (1)
- 20116: n11-20116-battery-1700z-20261231 output/raw/audit-ck2-1713z.log (3)
- 23769: n11-23769-battery-1735z-20261231 output/raw/audit-ck23-2310z.log (36, UPDATED from ck20's 33)
- 28405: n11-28405-battery-1810z-20261231 output/raw/audit-r2b-1856z.txt (3)
- 29198: n11-29198-battery-1820z-20261231 output/audit-29198-recovery.log (3)
- 30625: n11-30625-battery-1850z-20261231 output/audit-30625-ck3.log (6)
- 30635: n11-30635-battery-1846z-20261231 output/raw/audit-ck2-1936z.log (3)
- 30645: n11-30645-battery-1950z-20261231 output/raw/audit-ck8-2128z.log (14)
- 30653: n11-30653-battery-2100z-20261231 output/raw/audit-ck2-2149z.log (2)
- 30688: n11-30688-battery-2100z-20261231 output/raw/audit-ck5-2251z.log (7)
- 31762: n11-31762-battery-2300z-20261231 output/raw/audit-ck5-2348z.log (5, NEW battery)
- 33673: n11-33673-battery-2230z-20261231 output/raw/audit-ck2-2255z.log (3)

Same coverage caveats as the 2230z census: batteries still running have
progressed past some snapshots; the census is a lower bound on campaign
progress, exact as of each source log.

## Result (output/census-0005z.log)

- 259 unique kids measured, 262 total measurements across 19 batteries
  (was 252 / 254 across 18 at the 2230z snapshot).
- Duplicate-measured kids: 3, all CONCORDANT and NODE-EXACT:
  349728 (12166 + 14711, LOSS(2), 9,715,371 both), 349939 (12243 +
  14783, LOSS(2), 7,110,618 both), and NEW 904996 (30688 + 31762,
  LOSS(2), 9,121,104 both) - the 17025 same-engine-prior cross-kit
  protocol confirmation (31762 ck4, d2ba6eac) now doubles as the
  campaign's third independent determinism confirmation.
- WIN/LOSS conflicts: 0.
- LOSS(2)-only kids: 247. WIN(1) candidates: 12 (144692, 524576,
  542699, 556400, 556436, 556613, 561681, 634916, 897056, 903423,
  903566, 916580), all adjudication-pending, all with cross-lane
  independent verification (916580 verified this session, 5083e015).
- 23769 progressed 33 -> 36 done keys since the 2230z snapshot.

## Epistemic state

Census note, NOT a stake claim, NOT an adjudication. 11x11 empty board
UNKNOWN. Verdicts NOT consumed. WIN/LOSS adjudication is the chain
owner's exclusive right. All rows adoption-pending scratch.
