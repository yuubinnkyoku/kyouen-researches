# Three-row q=4: forced-mult absence ladder (F>=6) and 17 new exact first occurrences

Fast lane 0510z session (2026-12-31), declared in commit 96580bad
(`research/log/2026-12-31-0510z-fast-lane-absence-ladder-declaration.md`), executed
publish-then-execute. All work is on the three-row q=4 walk (span s, s^2+8
factorization, mult=(D-S)/2 with D=prod(f_i+1) over split primes 1 mod 8 and
S=1 iff all split exponents are even), continuing K8269/K8270/K8274/K8277.

## What this kit establishes

1. **17 new exact first occurrences** for forced mults (all combo-verified
   constructively: combos=D, hits=mult, selfConj=0, canonical-equation
   all-solution check PASS; see `output/first_occurrences_verified.txt`):

   | mult | first occurrence s* | scan |
   |------|----------------------|------|
   | 19 | 675756249406372289588355 | scan_18 @ 1e24 |
   | 26 | 6469164347693595 | scan_12 @ 1e19 |
   | 33 | 28822504715872107 | scan_10 @ 1e17 |
   | 34 | 582212131494489414480 | scan_16 @ 1e23 |
   | 38 | 338242222556746889804139 | scan_18 @ 1e24 |
   | 39 | 433993246998005721 | scan_12 @ 1e19 |
   | 52 | 21496703039334933 | scan_12 @ 1e19 |
   | 66 | 3173014320459480 | scan_10 @ 1e17 |
   | 68 | 147705746640513612735 | scan_16 @ 1e23 |
   | 76 | 83650311005284859926131 | scan_18 @ 1e24 |
   | 78 | 7401110599267820207 | scan_12 @ 1e19 |
   | 92 | 2735803594940643962810888919 | scan_22 @ 1e28 |
   | 104 | 19286853566748337 | scan_12 @ 1e19 |
   | 132 | 10961118915588459 | scan_10 @ 1e17 |
   | 136 | 3063932917153499707011 | scan_16 @ 1e23 |
   | 156 | 440984713844762853 | scan_12 @ 1e19 |
   | 176 | 1272252230030565 | scan_10 @ 1e17 |

   Each is exact because the scan enumerates **all** spans with maxf >= F below
   the scan bound (Hensel lift p^F progression over all split primes
   p <= (Smax^2+8)^(1/F)), the S=1 side is covered by the Pell family
   (see below), and no smaller span realizes the mult (per-scan hits +
   published first-occurrence table + census_9e7).

2. **Absence ladder**: for every forced mult m <= 200 (145 forced mults total =
   12 previously found + 133 ladder), a certified lower bound on its first
   occurrence, or the exact first occurrence. Final table:
   `output/ladder_table.txt` (one row per m, columns m, K_min^odd, status,
   bound, source). Summary of the S=0 side:
   - F=10 mults (55,77,99,110,154,165,198 and found 66,132,176): absent <= 1e17
   - F=12 mults (65,91,117,130,143,169,182,195 and found 26,39,52,78,104,156): absent <= 1e19
   - F=16 mults (51,85,102,119,153,170 and found 34,68,136): absent <= 1e23
   - F=18 mults (57,95,114,133,152,171,190 and found 19,38,76): absent <= 1e24
   - F=22 mults (23,46,69,115,138,161,184 and found 92): absent <= 1e28
   - F=28/30/36/40/42 mults: absent <= 1e28 (candidate set empty: no split
     prime p <= (1e56+8)^(1/F) exists for these F, so the bound is the scan
     floor itself)
   - F=6 mults (35,49,70,98,105,126,140,147,175,189,196): absent <= 1e13 only
     (search6 report, unchanged; 1e14 whale left as future work)
   - F>=46 odd-K mults (47,53,59,61,71,73,...): trivial lower bound
     s >= 17^(K_min^odd)/2 (a span with split exponent K needs
     17^K | s^2+8, so s^2+8 >= 17^K), e.g. m=47: absent <= 1.997e28,
     up to m=199: absent <= 1.212e46 (matches s_60; both sides coincide there).

   **S=1 side**: an S=1 span is s=1 or a Pell family member s_k = 4 y_k with
   W_k + y_k sqrt(2) = (3+2 sqrt(2))^k and n = 8 W_k^2. The full mult table of
   Pell members k <= 60 (independently recomputed here, MATCH-60/60 vs the
   published pell46_report.json; s_60 = 1.212e46) realizes only the mults
   {0,1,4,13,22,40,121,364,1093,9841}, none of which is a ladder mult. So every
   ladder mult is absent on the S=1 side up to 1.212e46.
   (`output/pell60_table.json`, `output/pell60_recheck.txt`)

3. **mult=40 corrigendum** (`output/mult40_corrigendum.txt`): K8277's
   "mult=40 <= 1.46e12" is a correct but superseded upper bound; the exact
   first occurrence mult=40 @ 64,888,833 was already established by K8269's
   complete census (<= 9e7) and is re-verified here by closed form and
   constructive combo check (s = 64,888,833, s^2+8 = 17^4 * 41 * 113 * 857 * 12697,
   D=80, S=0). The {4,1,1,1,1} walk below 1.46e12 listed as a K8277 blocker is
   unnecessary. mult=40 is not a forced mult, so this is a record fix only.

4. **search6 pmax gap: independent re-verification of K8272 + search14 pbound
   erratum** (`scripts/gap6_check.js`, `scripts/gap6_crosscheck.js`,
   `output/gap6_check_1e13.txt`, `output/gap6_crosscheck_1e13.txt`): the
   published search6@1e13 (K8270 kit) hardcodes pmax = 10^4 on its Hensel
   progression primes, but the true pbound at Smax = 1e13 is
   (1e26+8)^(1/6) = 21,544. The 0330z lane closed this gap as K8272 (Hensel
   root lift over the 299 gap primes, 0 candidates). This kit re-verifies the
   closure **independently by a different method**: the gap class is exactly
   { s <= 1e13 : s^2+8 = c p^6, p split in (1e4, 21544], c <= (1e26+8)/p^6 }
   (v_p = 6 forced since p^7 > 1e28; no second q^6 possible since
   17^6 p^6 > 2.4e31 > 1e26), so it enumerates as 4,709 direct (c,p)
   perfect-square tests: **0 spans, 0 squares**. Cross-check: for all 299 gap
   primes neither Hensel root r nor p^6 - r lies in [3, 1e13] (K8272's route,
   reproduced: 0 progression bases) — PASS. Hence the F=6 ladder rows' absence
   bound <= 1e13 and the absence-below-s* claims of every forced mult found
   by search6 with s* <= 1e13 are certified by two independent enumerations.
   **Erratum on K8272's limit note**: the correct pbound for a future
   search6@1e14 is (1e28+8)^(1/6) = **46,415** (46,415^6 <= 1e28+8 <
   46,416^6), not the 24,117 stated there; using 24,117 would leave 514 split
   primes in (24117, 46415] unscanned. gap6_check.js takes Smax as an
   argument and derives cmax exactly, so it covers the 1e14 gap class when
   the whale runs. (search11@1e15 has pbound = (1e30+8)^(1/10) = 1000 = its
   pmax, no analogous gap; the ladder's scan_F modes compute pbound from Smax
   with no cap, pbounds <= 2511.)

## Method

`scripts/ladder_scan.js` (single-file engine, no dependencies, BigInt only):

- `selftest` mode: reproduces the published search11 dump (104 spans + 101
  rejects, 0 mismatches) plus unit checks (Dcap reject, v2 reject, mult17
  bigint). PASS (`output/selftest.txt`).
- `scan_F@Smax`: enumerates all s <= Smax with a split prime at exponent >= F
  (Hensel progression on p^F for each split prime p <= (Smax^2+8)^(1/F), plus
  the exponent-1 walk for p in ((Smax^2+8)^(1/2), ...] handled by the
  candidate/dedup pipeline). Rejects: v2 (non-span by 3mod8 structure),
  inert primes with odd exponent, D > 401 (mult > 200 out of scope). Rho
  factoring cap 2e7; over-cap candidates are disclosed as unresolved and
  resolved offline by `scripts/resolve_unres.js` (uncapped Brent rho).
  One such case occurred (scan_16, resolved to mult=34, not a first
  occurrence; `output/resolved_16.txt`).
- Gates per scan (all PASS, `output/report_*.txt`):
  G1 search11 reproduction, G2 no contradiction with known first occurrences,
  G3 negative maxf=6 (no F>=10 scan may report a maxf=6-only span),
  G4 Pell members (S=1 spans in range must be Pell members).
- `pell60` mode: independent recompute of the Pell mult table k <= 60.
- `classify2` / `cands` / `run` / `finish` modes produce the ladder
  classification (`output/ladder_classify2.txt`) and final table.

Span structure used throughout (established in earlier items): s is a span iff
all 3mod8 prime factors of s^2+8 have even exponent; split primes are 1 mod 8;
v2(s^2+8) in {0,3} is automatic; s = 2 mod 4 is never a span (n/4 = 3 mod 8).

## Epistemic status

- The 17 first occurrences are **exact** (complete enumeration below the bound
  on the relevant maxf classes + S=1 Pell coverage + constructive verification).
- The absence bounds are **certified finite complete enumerations** of their
  scan classes, not heuristic.
- F=6 mults remain at 1e13 (not extended here). F>=46 bounds are trivial
  exponent bounds, not scans. 11x11-relevant consequences are out of scope
  (long lane).
- mult=40 corrigendum is a record correction; no theorem changes.

## Files

See `MANIFEST.md`. Raw scan outputs (`output/hits_*.txt`, `cand_*.meta.json`,
`report_*.txt`) are the primary evidence; `ladder_table.txt` is the derived
summary.
