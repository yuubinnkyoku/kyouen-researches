# n11 u63 battery-campaign verdict census + WIN/LOSS conflict check (1330z lane, 2027-01-01)

Updated snapshot census of the u63-band battery campaign verdicts as of
2027-01-01 ~13:30Z, extending the 0245z census
(n11-u63-verdict-census-0245z-20270101): adds the 31764 ck36 audit
(57 done keys, was 10 at the 0245z snapshot, including the 925556
WIN(1) decided tier published at ck25 833ccdc2 and xchecked by the
0720z lane) and the NEW 33003 battery (audit-ck7-0405z: 7 verdict
rows + 1 non-verdict tripwire record). Built from the latest published
cumulative audit log of each battery kit, all fetched byte-exact from
main this session via the get_file_contents -> write_file bridge
(transcription-free). Purpose unchanged: cross-battery WIN/LOSS
conflict detection (the "merge worker caches, detect WIN/LOSS
conflicts immediately" discipline) and a campaign progress snapshot.

## Source audit logs (latest published per kit at fetch time)

- 12016: n11-12016-battery-0510z-20261229 output/raw/audit-closure-0210z.log (63 keys, COMPLETE)
- 12166: n11-12166-battery-1552z-20261229 output/raw/audit-recover-1722z.log (38)
- 12243: n11-12243-battery-1913z-20261229 output/raw/audit-takeover-1626z.log (48)
- 14711: n11-14711-battery-2025z-20261230 output/raw/audit-ck19-1939z.log (24)
- 14783: n11-14783-battery-0420z-20261231 output/raw/audit-takeover3-1455z.log (7)
- 15540: n11-15540-battery-1010z-20261231 output/raw/audit-ck2-1350z.log (3)
- 16081: n11-16081-battery-1610z-20261231 output/raw/audit-ck2-1645z.log (3)
- 17118: n11-17118-battery-1610z-20261231 output/raw/audit-ck1-17118.log (1)
- 20116: n11-20116-battery-1700z-20261231 output/raw/audit-ck2-1713z.log (3)
- 23769: n11-23769-battery-1735z-20261231 output/raw/audit-ck29-0132z.log (44)
- 28405: n11-28405-battery-1810z-20261231 output/raw/audit-r2b-1856z.txt (3)
- 29198: n11-29198-battery-1820z-20261231 output/audit-29198-recovery.log (3)
- 30625: n11-30625-battery-1850z-20261231 output/audit-30625-ck3.log (6)
- 30635: n11-30635-battery-1846z-20261231 output/raw/audit-ck2-1936z.log (3)
- 30645: n11-30645-battery-1950z-20261231 output/raw/audit-ck8-2128z.log (14)
- 30653: n11-30653-battery-2100z-20261231 output/raw/audit-ck2-2149z.log (2)
- 30688: n11-30688-battery-2100z-20261231 output/raw/audit-ck5-2251z.log (7)
- 31762: n11-31762-battery-2300z-20261231 output/raw/audit-ck5-2348z.log (5)
- 31764: n11-31764-battery-0030z-20270101 output/raw/audit-ck36-1320z.log (57, UPDATED from ck9's 10 at the 0245z snapshot; ck36 b3efde89 also repaired by ck36b 5c215d4e)
- 33003: n11-33003-battery-0245z-20270101 output/raw/audit-ck7-0405z.log (7 verdict rows + 1 tripwire, NEW battery since the 0245z census)
- 33673: n11-33673-battery-2230z-20261231 output/raw/audit-ck2-2255z.log (3)

Same coverage caveats as the earlier censuses: batteries still running
have progressed past some snapshots (31764 is actively driven by the
1245z lane's r11 under takeover2 stake f0b7a0f6; its ck36 audit is the
latest published at fetch time); the census is a lower bound on
campaign progress, exact as of each source log.

## Result (output/census-1330z.log)

- 338 unique kids measured, 344 total measurements across 21 batteries
  (was 285 / 290 across 20 at the 0245z snapshot).
- Duplicate-measured kids: 6, all CONCORDANT and NODE-EXACT:
  349728 (12166 + 14711, LOSS(2), 9,715,371 both), 349939 (12243 +
  14783, LOSS(2), 7,110,618 both), 904996 (30688 + 31762, LOSS(2),
  9,121,104 both), 905001 (30688 + 31764, LOSS(2), 10,026,449 both),
  926832 (31762 + 31764, LOSS(2), 7,917,738 both), and NEW 901476
  (30625 + 33003, LOSS(2), 12,997,264 both) - the 33003 battery's
  re-measurement of the 30625 ck3 key adds a SIXTH independent
  same-engine determinism confirmation to the campaign set.
- WIN/LOSS conflicts: 0.
- LOSS(2)-only kids: 323. WIN(1) candidates: 15 (144692, 524576,
  542699, 556400, 556436, 556613, 561681, 634916, 760030, 897056,
  903423, 903566, 916580, 925556, 943172), all adjudication-pending;
  NEW since the 0245z snapshot: 925556 (31764 ck25, WIN(1) decided
  tier @60M, third-party xchecked 0ea3cf75) and 943172 (33003 ck5
  WIN candidate, remeasure-xchecked 711eff1c).
- Non-verdict tripwire record (NOT counted as a verdict row):
  33003:944703 (FAIL A30-result-vs-gate tripwire; its deciding
  evidence is the gate@30M b1-b4 LOSS(2) plus the third60 addendum
  41243b40, published outside the standard audit row form).
- Per-battery done counts: 12016 63 (COMPLETE), 31764 57, 12243 48,
  23769 44, 12166 38, 14711 24, 30645 14, 30688 7, 14783 7, 33003 8
  (7 verdict rows + 944703), 30625 6, 31762 5, 15540 3, 16081 3,
  20116 3, 28405 3, 29198 3, 30635 3, 33673 3, 17118 1, 30653 2.

## Reproduction

python3 scripts/census_verdicts.py  (from the kit root; reads audits/*)

Deterministic, stdlib only. Exits 1 on any WIN/LOSS conflict
(fail-closed). This run: CENSUS CLEAN, exit 0.

## Epistemic state

Census note, NOT a stake claim, NOT an adjudication. 11x11 empty board
UNKNOWN. Verdicts NOT consumed. WIN/LOSS adjudication is the chain
owner's exclusive right. All rows adoption-pending scratch.
