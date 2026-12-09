# n11 dup-group supplement C: 25 census-closed dup groups upgraded to from-primary-raws verification (0730Z, third-party)

Session: 2026-12-09 ~07:30Z long-term-lane session (third party; all
lanes were measured by earlier owner sessions; this kit only reads
primary on-disk outputs and consumes no verdicts).

## Background and gap

The 0545Z coverage census edition
(`n11-coverage-census-0545z-42-row-secured-20261209`) counts **35
closed dup-key groups**, all "PASS node-exact" at **marker level**
(snapshot `r*.done` / `r*.third.done` contents). A stricter,
from-primary-raws standard exists (gate per-pass replay lines + third
A/B raw fields re-derived, not just markers): before this supplement
only **9 groups** had it on record:

- `r6378==r1694`, `r6379==r1780`, `r5929==r1278` (dup-group machine
  verification kit `de8a7c1f`) and `r6409==r1898` (its 0655Z re-parse),
- `r5755==r1272`, `r5871==r1275` (preverify kit `09560f3b`),
- `r5947==r597` (supplement A, `2b696763`), `r3058==r1175`,
  `r5911==r2777` (supplement B, `7b446c90`).

Of the census's 35, that leaves 30 marker-level-only groups. A host
scan (pinned worklist, 63,758 rows / 3,597 dup groups; both-sides
`.done` present on this host's lane mounts) found **34 both-measured
groups on this host, 0 gate-value conflicts**, and showed that **25**
of the 30 have complete primary raws on this host. This kit verifies
those 25 from primary raws.

## Scope (25 groups, three categories)

**C-FULL (17 groups)** - both sides have gate 4-pass raws AND third
A/B raws. Per group: worklist key + legal pin; `input.csv` sha256
identity across lanes; gate 4/4 node-exact within each row and
identical across lanes; gate `.done` equality + pin; third `.done`
equality + pin; third A/B pair-identity within each lane; third A-side
and B-side cross-lane raw-field identity (row id and wall excluded by
design - the two lanes number the same key differently and wall is
not a semantic field).

- r5786(14161)==r5902(14168) key 1152921504606847008:67108930
- r1717(5535)==r1895(14338) key 1152921504606847008:672
- r2771(14171)==r5793(14161) key 1152921504606847008:70368744177730
- r1285(12857)==r5813(14165) key 1152921504607895584:65538
- r1280(12857)==r2742(14171) key 1152921504607895584:70368744177666
- r2047(22637)==r2086(23960) key 1152921504675004416:66560
- r2054(22637)==r2142(23966) key 1152921504675004416:68719477760
- r1174(34263)==r3054(34197) key 1152921505680592897:67108864
- r945(23482)==r2040(22637) key 1152921573594763264:16
- r1298(8956)==r1841(14295) key 1152921779484753952:1040
- r968(23482)==r2099(23960) key 1152922604185583616:66560
- r659(16513)==r3013(34197) key 1153202980657299457:67108864
- r668(16513)==r1136(34263) key 1153202980657303552:67108864
- r1732(6040)==r1893(14338) key 1153484454560268320:544
- r1703(5535)==r1751(6040) key 1155876991862308864:128
- r961(23482)==r2153(23966) key 1157425104234221568:269484032
- r2108(23960)==r2161(23966) key 1157425172953698304:268435456

**C-1THIRD (7 groups)** - one side is a 143rd-gate-lane row (class
13758 or 14103) with gate raws only; the other side has full third
raws. Checks: key pin, input sha identity, gate 4/4 node-exact both
rows, gate `.done` equality + pin, third `.done` pin + A/B
pair-identity on the measured side. No cross-lane third comparison is
possible by design (the gate lane produced no third raws).

- r583(13758)==r5772(14161) key 1152922604118474784:66
- r593(13758)==r5889(14168) key 1152922604118474784:67108866
- r585(13758)==r2759(14171) key 1152922604118474784:70368744177666
- r636(14103)==r5779(14161) key 1154047404513689632:66
- r646(14103)==r5896(14168) key 1154047404513689632:67108866
- r638(14103)==r2766(14171) key 1154047404513689632:70368744177666
- r613(14103)==r1271(12857) key 1189231776602525728:0

**C-GATEONLY (1 group)** - both rows live inside the 143rd gate lane
(classes 13758/14103), gate raws only:

- r580(13758)==r628(14103) key 1189231845321998368:0

All expected values are pinned in the script from the census
closed-groups.csv (0545Z edition) and were independently re-read from
the lane `.done` markers by the host scan before pinning; the two
sources agree on every field. Excluded from scope: `r5755==r1272` and
`r5871==r1275` (already at this standard, kit `09560f3b`).

## Results (output/verify-run1.txt, verify-run2.txt)

- **208/208 PASS, SUPPC_BAD=0**, exit 0.
- Determinism: 2-run byte-identical (`cmp`), plus one extra run after
  a sandbox environment reset: byte-identical again (cross-env
  determinism).
- 17 groups upgraded to FULLY-VERIFIED (the supplement-B bar), 7 to
  VERIFIED-GATE-1THIRD, 1 to VERIFIED-GATE-ONLY.
- No WIN/LOSS conflict, no node mismatch, no marker/raw discrepancy
  was found in any of the 25 groups.

## Census effect (for the next census gather)

The 0545Z census snapshot predates four closures that are now
verified from primary raws: `r3058==r1175`, `r5911==r2777`,
`r5947==r597`, `r6409==r1898`. The next census gather should therefore
count **39 closed groups (35 + 4)**, of which **34 now carry the
from-primary-raws standard** (9 prior + 25 here). The remaining 5
census-closed groups whose partner raws are NOT present on this host
(r560==r1264, r696==r3014, r703==r1137, r845==r1998, r870==r1980;
the 13758/16513/16686-side markers are absent from this host's mounts)
stay at census marker level until a host holding their raws extends
this standard. No closeout-queue reordering is claimed here; the
census parser decides queue effects.

## Reproduction

- `supplement-dupgroups-0730z-c.py`: read-only, self-contained pinned
  verifier; needs only the lane mounts listed in its LANES table and
  the pinned `probe-worklist.csv` (fleet pin sha256
  `202992f5434aeeaa...`, checked at run start).
- Expected output: `output/verify-run1.txt` (209 lines, summary line
  `SUPPC_OK=208 SUPPC_BAD=0`).

## Epistemic status

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third moves {100,108}, S2 and every closure class remain UNKNOWN at
all times. Verdicts are NOT consumed; all rows are adoption-pending
scratch; WIN/LOSS adjudication belongs to the chain owner only.
Nodes/wall_s are df-pn bookkeeping, not game outcomes or distances.

(check.py/build.py not run; no repo checkout; computer unreachable.)
