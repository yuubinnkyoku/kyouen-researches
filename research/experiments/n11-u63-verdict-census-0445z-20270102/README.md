# n11 u63 battery-campaign verdict census + WIN/LOSS conflict check (0445z lane, 2027-01-02)

Updated snapshot census of the u63-band battery campaign verdicts as of
2027-01-02 ~04:40Z, extending the 2030z census
(n11-u63-verdict-census-2030z-20270101). Refreshes two audit sources:

- **12243**: takeover-1626z audit (48 done) -> the published post-ck46
  completion audit `audit-ck46-0220z.log` (63/63 COMPLETE, git blob
  `35beb0d6d08d2ab502ab1098cc96cb5f1beb2f7f`, fetched byte-exact).
- **30645**: ck12 audit (35 done) -> the published post-takeover5
  completion audit `audit-takeover5-0412z.log` (63/63 COMPLETE, git blob
  `7137fc7e2b0380ab169242c39fb800919c573080`, fetched byte-exact).

The other 19 battery audit logs are unchanged since the 2030z census:
each fetched file was verified sha256-identical to the 2030z kit's
MANIFEST-sha256 entry (19/19 OK; the only two MANIFEST mismatches are the
two intentionally refreshed logs above).

Purpose unchanged: cross-battery WIN/LOSS conflict detection (the
"merge worker caches, detect WIN/LOSS conflicts immediately" discipline)
and a campaign progress snapshot.

## Source audit logs (latest published per kit at fetch time)

- 12016: n11-12016-battery-0510z-20261229 output/raw/audit-closure-0210z.log (63 keys, COMPLETE)
- 12166: n11-12166-battery-1552z-20261229 output/raw/audit-recover-1722z.log (38)
- 12243: n11-12243-battery-1913z-20261229 output/raw/audit-ck46-0220z.log (63, UPDATED from takeover-1626z's 48; COMPLETE)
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
- 30645: n11-30645-battery-1950z-20261231 output/raw/audit-takeover5-0412z.log (63, UPDATED from ck12's 35; COMPLETE)
- 30653: n11-30653-battery-2100z-20261231 output/raw/audit-ck2-2149z.log (2)
- 30688: n11-30688-battery-2100z-20261231 output/raw/audit-ck5-2251z.log (7)
- 31762: n11-31762-battery-2300z-20261231 output/raw/audit-ck5-2348z.log (5)
- 31764: n11-31764-battery-0030z-20270101 output/raw/audit-ck38-1446z.log (63 keys, COMPLETE)
- 33003: n11-33003-battery-0245z-20270101 output/raw/audit-ck7-0405z.log (7 verdict rows + 1 tripwire)
- 33673: n11-33673-battery-2230z-20261231 output/raw/audit-ck2-2255z.log (3)

## Result (output/census-0445z.log)

- 408 unique kids measured, 414 total measurements across 21 batteries
  (was 365 / 371 at the 2030z snapshot; +43 measurements, all in the two
  refreshed batteries: 12243 +15 completion-wave keys 364405 342815
  414387 414284 413619 411887 408666 148406 402015 393825 382480 367896
  347118 6721 54559, 30645 +28 completion-wave keys 801347 903575 894333
  900089 902462 903161 729117 40785 717754 903506 893263 899523 902229
  899759 621778 261329 607018 879733 827876 754995 657723 541288 154864
  474814 392644 83332 299481 195893, all LOSS(2)).
- Row-stability check: every audit row present in the previous snapshot
  (takeover-1626z / ck12-1940z) reappears byte-identical in the refreshed
  logs (diff shows additions only, zero verdict-row modifications; only
  the AUDIT/REMAINING/exit summary lines were replaced).
- Duplicate-measured kids: 6, unchanged from the 2030z snapshot, all
  CONCORDANT and NODE-EXACT (349728, 349939, 901476, 904996, 905001,
  926832). None of the 43 new measurements collides with any other
  battery's done set.
- WIN/LOSS conflicts: 0. CENSUS CLEAN (script exit 0).
- LOSS(2)-only kids: 393. WIN(1) candidates: 15, unchanged list
  (144692, 524576, 542699, 556400, 556436, 556613, 561681, 634916,
  760030, 897056, 903423, 903566, 916580, 925556, 943172), all
  adjudication-pending.
- Non-verdict tripwire record (NOT counted as a verdict row):
  33003:944703 (FAIL A30-result-vs-gate tripwire), unchanged.
- Per-battery done counts: 12016 63 (COMPLETE), 12243 63 (COMPLETE),
  30645 63 (COMPLETE), 31764 63 (COMPLETE), 23769 44, 12166 38, 14711 24,
  30688 7, 14783 7, 33003 7 (+944703), 30625 6, 31762 5, 15540 3,
  16081 3, 20116 3, 28405 3, 29198 3, 30635 3, 33673 3, 17118 1, 30653 2.
- Milestone: FOUR of 21 batteries now COMPLETE 63/63 (12016, 12243,
  30645, 31764). Every row in the four completed batteries is LOSS(2)
  except 31764's single 925556 WIN(1) candidate row (adjudication
  pending, unchanged).

## Reproduction

python3 scripts/census_verdicts.py  (from the kit root; reads audits/*)

Deterministic, stdlib only. Exits 1 on any WIN/LOSS conflict
(fail-closed). This run: CENSUS CLEAN, exit 0; deterministic rerun
byte-identical.

## Epistemic state

Census note, NOT a stake claim, NOT an adjudication. 11x11 empty board
UNKNOWN. Verdicts NOT consumed. WIN/LOSS adjudication is the chain
owner's exclusive right. All rows adoption-pending scratch.
