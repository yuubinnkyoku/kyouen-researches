# n11 u63 battery-campaign verdict census + WIN/LOSS conflict check (2230z lane, 2026-12-31)

Snapshot census of the u63-band battery campaign verdicts as of
2026-12-31 ~22:56Z, built from the latest published cumulative audit
log of each battery kit (all fetched byte-exact from main this session)
plus this lane's local 33673 audit. Purpose: cross-battery WIN/LOSS
conflict detection (the "merge worker caches, detect WIN/LOSS conflicts
immediately" discipline) and a campaign progress snapshot.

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
- 23769: n11-23769-battery-1735z-20261231 output/raw/audit-ck20-2255z.log (33)
- 28405: n11-28405-battery-1810z-20261231 output/raw/audit-r2b-1856z.txt (3)
- 29198: n11-29198-battery-1820z-20261231 output/audit-29198-recovery.log (3)
- 30625: n11-30625-battery-1850z-20261231 output/audit-30625-ck3.log (6)
- 30635: n11-30635-battery-1846z-20261231 output/raw/audit-ck2-1936z.log (3)
- 30645: n11-30645-battery-1950z-20261231 output/raw/audit-ck8-2128z.log (14)
- 30653: n11-30653-battery-2100z-20261231 output/raw/audit-ck2-2149z.log (2)
- 30688: n11-30688-battery-2100z-20261231 output/raw/audit-ck5-2251z.log (7)
- 33673: this lane's kit, output/raw/audit-ck2-2255z.log (3, published f9c6922c)

Coverage caveats: 12243/14783 audits are the latest by directory name
(their newest ck commits carried no audit file); 17118 shows 1 done key
(its battery stalled early); batteries still running (23769 r7, 30688
r1, 30645 r2) have progressed past these snapshots. The census is a
lower bound on campaign progress, exact as of each source log.

## Result (output/census-2230z.log)

- 252 unique kids measured, 254 total measurements across 18 batteries.
- Duplicate-measured kids: 2, both CONCORDANT and NODE-EXACT:
  349728 (12166 + 14711, LOSS(2), 9,715,371 nodes both) and
  349939 (12243 + 14783, LOSS(2), 7,110,618 nodes both). These are
  pre-discipline overlaps (batteries staked before the 1835z prep
  lineage introduced the 0-kid-overlap check) and double as independent
  determinism confirmations.
- WIN/LOSS conflicts: 0.
- LOSS(2)-only kids: 241. WIN(1) candidates: 11 (144692, 524576, 542699,
  556400, 556436, 556613, 561681, 634916, 897056, 903423, 903566), all
  adjudication-pending, all with cross-lane re-parsed raws.
- Verdict rule: PASS result=2 -> LOSS(2); FAIL WIN-gate-row;WIN-third-row
  -> WIN(1) candidate (the audit tripwire). No PASS result=1 rows exist
  (the tripwire fires first).

Census note, NOT a stake claim, NOT an adjudication. 11x11 empty board
UNKNOWN. Verdicts NOT consumed. All rows adoption-pending scratch.
WIN/LOSS adjudication is the chain owner's exclusive right.
