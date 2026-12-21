# e9: Lemma K (2-adic parity lock) + Corollaries L/M/N (soft-2-unit forcing)

Date: 2026-12-09 (UTC). Lane: s11 fast lane. Predecessor: e8 (K2012/K2013).

## What this kit proves / computes

This kit closes the two gaps e8/K2012 left open: the status of the 4,864
F''-soft MIXED classes (whose soft side is a lone 2-unit with j = t-1) and
the cap-open PURE classes (K2012 Corollary I(iii) was a finite observation).
Both are closed by one new lemma, proved on paper (item K2022) and
machine-verified here against the full 95-branch class census, reusing the
e8 pipeline verbatim (same pinned inputs plus e8.log, byte-checked).

### Lemma K (2-adic parity lock)

For a branch with pq odd and 2^t || C (t >= 1), and a z-class with
j = v2(g) = t-1:

- v2(M) = 3 (M = |N'|/g^2; aL is odd and v2(cL) = 1+2t, so v2(N') = 1+2t),
  and z is odd (z^2 = D mod M with D odd: an even z would force 4 | D).
- The class congruence X1 = z*r1 (mod M), reduced mod 2, gives X1 = r1
  (mod 2); with min(v2(X1), v2(r1)) = 0 both are odd, so at EVERY
  realization point v2(w) = v2(r) = t-1 exactly.
- Hence s+- = 2^(t-1) * (r/2^(t-1) +- 3w/2^(t-1)) with both quotients odd,
  so v2(s+), v2(s-) >= t: the soft 2-unit divides BOTH sides at every
  realization point. It never blocks; escape always succeeds.

This upgrades K2012's finite observation (blocked side = t exactly at
j = t-1) to a theorem, and pins the t = 1 case (K2012's "automatic" remark)
to the same parity-lock mechanism.

### Corollary L (soft MIXED forcing)

A MIXED class whose soft side is the sigma=+1 side (its sole sigma=+1
decided unit is the soft 2-unit) has every realization point EXACTLY main:
the 2-unit covers both sides (Lemma K), every sigma=-1 unit covers s+, so
C | s+; and the sigma=-1 side is all-odd, hence cap-hard (Lemma J), and
blocks s-. Symmetrically a soft sigma=-1 side forces EXACTLY flip. Neither,
both, and the opposite side never occur.

### Corollary M (trichotomy; neither-orbit bound)

Every MIXED class of a scooped branch is exactly one of: hard-neither
(F'', 39,390), main-forced (2,432), flip-forced (2,432). Consequently
neither points can only be realized in hard-neither classes:

- #neither orbits <= #hardF'' classes: 39,390 globally (sharpened from
  44,254 = #MIXED); per-branch bounds tighten on 55 of 95 branches.
- pos(89,17): 2 <= #neither orbits <= 24 (was 36; the 12 soft classes are
  6 main-forced + 6 flip-forced, never neither).
- A branch with hardF'' = 0 would be unconditionally globally neither-free
  (given scooped); none exists among the 95 branches (minimum hardF'' = 6).

### Corollary N (cap-open PURE forcing)

A PURE+-1 class whose sole decided unit is the soft 2-unit (cap-open) has
every realization point EXACTLY both: the 2-unit covers both sides (Lemma K)
and all other units are neutral (cover both sides). K2012 Corollary I(iii)'s
finite observation (292/292 points both) is promoted to a theorem.

## Census results (S8c/S9b/S9c/S10b, this kit, item K2023)

Over the 95 T4' branches (117,170 classes; census 412, brute 124, walk 2,236
points; all inputs sha256-pinned, byte-identical to e8; e8.log additionally
pinned and cross-checked: hardFpp per branch 95/95, totals, contingency rows,
cap-open counts, direct-check line):

- Lemma K class-level: 24,216 classes with j = t-1, all with z odd, v2(M) = 3,
  the 2-unit decided and soft (0 violations). j2 histogram over classes of
  2-unit branches: 0:24216 1:23334 2:15708 3:11800 4:3932 5:368.
- Lemma K point-level: 704 census/brute/walked points in j = t-1 classes,
  all with v2(w) = v2(r) = t-1 and v2(s+-) >= t (0 violations).
- Lemma J 2-unit point check (new, hard case j <= t-2): 632 points with a
  hard decided 2-unit, blocked side v2 < t on all (0 violations).
- Trichotomy: hard-neither 39,390 / main-forced 2,432 / flip-forced 2,432
  (= 44,254 MIXED, complete; flavor symmetry by the (g,z) <-> (g,-z)
  pairing). Point cross-tab: hard -> neither 56, softMain -> main 164,
  softFlip -> flip 164, all other cells 0, violations 0 (matches e8's
  MIXED contingency row exactly).
- Cap-open PURE: 692 PURE+1 / 692 PURE-1 classes (realized 9 + 9
  in-window), 292 points checked exactly-both, violations 0.
- Neither-orbit bounds: global #neither orbits <= 39,390; tightening on 55
  branches (largest: pos(301729,60817) 6180->5604, pos(5473,1) 1956->1716,
  pos(577,145) 1728->1296); pos(89,17) 36 -> 24; hardF''=0 branches: 0.

## Epistemic status

Lemma K and Corollaries L/M/N are proved on paper (K2022, citing K2012
Lemma A/B/A'/J and Corollary I); the census numbers are finite computations
over the pinned 95-branch universe (K2023). No claim about the 11x11 empty
board (still UNKNOWN); no verdicts consumed; WIN/LOSS rulings stay with the
chain owner. All-hard branches remain reductions; realization decisions
stay with the long-term lane. The per-branch bounds are class-count bounds
on neither ORBITS, not proofs of neither-freedom.

## Reproduction

```
node --no-warnings scripts/e9_soft_forcing.js > output/runN/e9.log
```

Requires the pinned e3/e4/e7/e8 kits in sibling directories (paths resolved
relative to the script; sha256 PIN check aborts on mismatch). Runtime ~9 s.
Deterministic: run1 and run2 logs are byte-identical (see MANIFEST-sha256.txt).
Exit code 0 with `TOTAL_BAD=0` on success; any parse/replication mismatch,
dichotomy failure, or criterion violation increments TOTAL_BAD and exits 1.

## Inputs (sha256 pinned in-script)

- e3 kit: `scripts/branches_110.txt`, `output/run1/{analysis.log,search-1..5.log}`
- e4 kit: `output/run1/e4.log`
- e7 kit: `output/run1/e7.log`
- e8 kit: `output/run1/e8.log` (S8 rows, totals, all-hard F'' count,
  contingency rows, cap-open counts, direct-check line parsed and
  cross-checked)

## Outputs

- `output/run1/e9.log`, `output/run2/e9.log` (byte-identical)
