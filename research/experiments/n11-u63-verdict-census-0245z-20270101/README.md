# n11 u63 battery-campaign verdict census + WIN/LOSS conflict check (0245z lane, 2027-01-01)

Updated snapshot census of the u63-band battery campaign verdicts as of
2027-01-01 ~02:45Z, extending the 0005z census
(n11-u63-verdict-census-0005z-20270101): adds the COMPLETE 12016
battery (63/63 done keys, the campaign's first fully-complete 63-key
u63-band battery, closed this session at 33b8da16/41176839), the new
31764 battery (first 10 done keys, audit-ck9-0211z.log), the 23769
ck29 audit (44 keys, was 36 at the 0005z snapshot, including the
760030 WIN-candidate tripwire remeasure published by the 0045z lane),
and the newer 12243 (48, takeover-1626z), 14711 (24, ck19-1939z),
30645 (14, ck8-2128z) and 31762 (5, ck5-2348z) audit snapshots.
Built from the latest published cumulative audit log of each battery
kit, all fetched byte-exact from main this session (12016's closure
audit-closure-0210z.log was produced locally this session from the
re-bridged kit and published in the closure commits). Purpose
unchanged: cross-battery WIN/LOSS conflict detection (the "merge
worker caches, detect WIN/LOSS conflicts immediately" discipline) and
a campaign progress snapshot.

## Source audit logs (latest published per kit at fetch time)

- 12016: n11-12016-battery-0510z-20261229 output/raw/audit-closure-0210z.log (63 keys, COMPLETE)
- 12166: n11-12166-battery-1552z-20261229 output/raw/audit-recover-1722z.log (38)
- 12243: n11-12243-battery-1913z-20261229 output/raw/audit-takeover-1626z.log (48, UPDATED from takeover6-1258z's 45)
- 14711: n11-14711-battery-2025z-20261230 output/raw/audit-ck19-1939z.log (24)
- 14783: n11-14783-battery-0420z-20261231 output/raw/audit-takeover3-1455z.log (7)
- 15540: n11-15540-battery-1010z-20261231 output/raw/audit-ck2-1350z.log (3)
- 16081: n11-16081-battery-1610z-20261231 output/raw/audit-ck2-1645z.log (3)
- 17118: n11-17118-battery-1610z-20261231 output/raw/audit-ck1-17118.log (1)
- 20116: n11-20116-battery-1700z-20261231 output/raw/audit-ck2-1713z.log (3)
- 23769: n11-23769-battery-1735z-20261231 output/raw/audit-ck29-0132z.log (44, UPDATED from ck23's 36)
- 28405: n11-28405-battery-1810z-20261231 output/raw/audit-r2b-1856z.txt (3)
- 29198: n11-29198-battery-1820z-20261231 output/audit-29198-recovery.log (3)
- 30625: n11-30625-battery-1850z-20261231 output/audit-30625-ck3.log (6)
- 30635: n11-30635-battery-1846z-20261231 output/raw/audit-ck2-1936z.log (3)
- 30645: n11-30645-battery-1950z-20261231 output/raw/audit-ck8-2128z.log (14)
- 30653: n11-30653-battery-2100z-20261231 output/raw/audit-ck2-2149z.log (2)
- 30688: n11-30688-battery-2100z-20261231 output/raw/audit-ck5-2251z.log (7)
- 31762: n11-31762-battery-2300z-20261231 output/raw/audit-ck5-2348z.log (5)
- 31764: n11-31764-battery-0030z-20270101 output/raw/audit-ck9-0211z.log (10, NEW battery)
- 33673: n11-33673-battery-2230z-20261231 output/raw/audit-ck2-2255z.log (3)

Same coverage caveats as the 0005z census: batteries still running have
progressed past some snapshots; the census is a lower bound on campaign
progress, exact as of each source log.

## Result (output/census-0245z.log)

- 285 unique kids measured, 290 total measurements across 20 batteries
  (was 259 / 262 across 19 at the 0005z snapshot).
- Duplicate-measured kids: 5, all CONCORDANT and NODE-EXACT:
  349728 (12166 + 14711, LOSS(2), 9,715,371 both), 349939 (12243 +
  14783, LOSS(2), 7,110,618 both), 904996 (30688 + 31762, LOSS(2),
  9,121,104 both), and NEW 905001 (30688 + 31764, LOSS(2),
  10,026,449 both) and 926832 (31762 + 31764, LOSS(2), 7,917,738
  both) - the 31764 overlap adds a fourth and fifth independent
  same-engine determinism confirmation to the campaign set.
- WIN/LOSS conflicts: 0.
- LOSS(2)-only kids: 272. WIN(1) candidates: 13 (144692, 524576,
  542699, 556400, 556436, 556613, 561681, 634916, 760030, 897056,
  903423, 903566, 916580), all adjudication-pending; NEW since the
  0005z snapshot: 760030 (23769 ck29 remeasure, 0045z lane).
- 12016 is the first battery with a full 63/63 done set: 63 LOSS(2),
  0 WIN, STOP_AT_WIN never triggered.

## Epistemic state

Census note, NOT a stake claim, NOT an adjudication. 11x11 empty board
UNKNOWN. Verdicts NOT consumed. WIN/LOSS adjudication is the chain
owner's exclusive right. All rows adoption-pending scratch.
