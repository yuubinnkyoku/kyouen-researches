# Independent necessary-condition sieve for m-ovoids of W(3,q)

Experiment `m-ovoid-moment-sieve-20261201/independent_sieve`. Self-contained: no repo code is imported, all arithmetic is exact (`math.comb` + `fractions.Fraction`).

Grid: q in {3,5,7,9,11,13,17}, m in 1..q+1 (72 records).

## 1. Setup and the derivations

W(3,q) is the polar space of a symplectic polarity of PG(3,q); its point set is *all* of PG(3,q), so

```
|points of W(3,q)| = (q+1)(q^2+1) = q^3+q^2+q+1
#generators        = (q+1)(q^2+1)
Pi = #planes       = (q^4-1)/(q-1) = q^3+q^2+q+1 = (q+1)(q^2+1)
plane size = q^2+q+1, planes through a point = q^2+q+1, planes through a line = q+1
```

`Pi` coincides numerically with the number of points and with the number of generators; all three were checked against exhaustive enumeration of PG(3,3) and PG(3,5) (see section 4).

**Plane-intersection lemma.** For p in S the polar hyperplane p^perp is the union of the q+1 generators through p, which partition p^perp minus {p}; each generator carries exactly m points of S, so

```
|S cap p^perp| = 1 + (q+1)(m-1) =: k1        (p in S)
|S cap p^perp| =     m(q+1)     =: k2        (p not in S)
```

The polarity is a correlation, so the Pi planes are exactly {p^perp}, each with a unique pole; hence *exactly* a = |S| planes have k1 points and Pi-a have k2 points. The plane-multiset statement is polarity-independent (the plane family of PG(3,q) is the same for every symplectic polarity), which is why the sieve is well posed.

**Moments.** `M_j = a*C(k1,j) + (Pi-a)*C(k2,j)`, and independently `M_j = sum over j-subsets T of S of #planes containing T`:

```
j=1: M_1 = |S|(q^2+q+1)          (planes through a point)
j=2: M_2 = C(|S|,2)(q+1)         (planes through a line)
j=3: M_3 = C(|S|,3) + q*t3       (collinear triples: q+1 planes; non-collinear: 1)
j=4: M_4 = sum over planes C(|S cap plane|,4) = C4
```

so `t3 = (M_3 - C(|S|,3))/q` must be a non-negative integer, and at least the number of collinear triples forced by the generators, `Pi*C(m,3)`.

**Important structural remark (this is why the sieve is empty).** The j=1 and j=2 identities are not conditions on S at all: `M_1 = sum over planes |S cap plane|` counts point-plane incidences, and every point of PG(3,q) lies in q^2+q+1 planes, while `M_2` counts pairs and every pair lies on a unique line contained in q+1 planes. Both hold for *every* subset S. Consequently the whole content of the sieve is the j=3 integrality/lower bound and the j=4 lower bound, and both turn out to be satisfiable everywhere on the grid.

## 2. Results table

`forced3 = Pi*C(m,3)`, `forced4 = Pi*(C(m,4)+C(m,3)*(|S|-m))` (4-subsets containing a generator with 3 or 4 points of S are coplanar, and these sets are pairwise distinct), `upper4 = C(|S|,4)`.

| q | m | \|S\| | k1 | k2 | t3 | t3 int? | t3 >= forced3 | C4 | C4 >= forced4 | flags |
|---:|---:|---:|---:|---:|---:|:---:|:---:|---:|:---:|:---|
| 3 | 1 | 10 | 1 | 4 | 0 | yes | yes | 30 | yes | - |
| 3 | 2 | 20 | 5 | 8 | 60 | yes | yes | 1500 | yes | - |
| 3 | 3 | 30 | 9 | 12 | 220 | yes | yes | 8730 | yes | - |
| 3 | 4 | 40 | 13 | 16 | 520 | yes | yes | 28600 | yes | - |
| 5 | 1 | 26 | 1 | 6 | 0 | yes | yes | 1950 | yes | - |
| 5 | 2 | 52 | 7 | 12 | 520 | yes | yes | 53300 | yes | - |
| 5 | 3 | 78 | 13 | 18 | 1976 | yes | yes | 294450 | yes | - |
| 5 | 4 | 104 | 19 | 24 | 4784 | yes | yes | 955656 | yes | - |
| 5 | 5 | 130 | 25 | 30 | 9360 | yes | yes | 2357030 | yes | - |
| 5 | 6 | 156 | 31 | 36 | 16120 | yes | yes | 4908540 | yes | - |
| 7 | 1 | 50 | 1 | 8 | 0 | yes | yes | 24500 | yes | - |
| 7 | 2 | 100 | 9 | 16 | 2100 | yes | yes | 558600 | yes | - |
| 7 | 3 | 150 | 17 | 24 | 8100 | yes | yes | 3013500 | yes | - |
| 7 | 4 | 200 | 25 | 32 | 19800 | yes | yes | 9722000 | yes | - |
| 7 | 5 | 250 | 33 | 40 | 39000 | yes | yes | 23938500 | yes | - |
| 7 | 6 | 300 | 41 | 48 | 67500 | yes | yes | 49839000 | yes | - |
| 7 | 7 | 350 | 49 | 56 | 107100 | yes | yes | 92521100 | yes | - |
| 7 | 8 | 400 | 57 | 64 | 159600 | yes | yes | 158004000 | yes | - |
| 9 | 1 | 82 | 1 | 10 | 0 | yes | yes | 154980 | yes | - |
| 9 | 2 | 164 | 11 | 20 | 5904 | yes | yes | 3232440 | yes | - |
| 9 | 3 | 246 | 21 | 30 | 22960 | yes | yes | 17202780 | yes | - |
| 9 | 4 | 328 | 31 | 40 | 56416 | yes | yes | 55284400 | yes | - |
| 9 | 5 | 410 | 41 | 50 | 111520 | yes | yes | 135943700 | yes | - |
| 9 | 6 | 492 | 51 | 60 | 193520 | yes | yes | 282895080 | yes | - |
| 9 | 7 | 574 | 61 | 70 | 307664 | yes | yes | 525100940 | yes | - |
| 9 | 8 | 656 | 71 | 80 | 459200 | yes | yes | 896771680 | yes | - |
| 9 | 9 | 738 | 81 | 90 | 653376 | yes | yes | 1437365700 | yes | - |
| 9 | 10 | 820 | 91 | 100 | 895440 | yes | yes | 2191589400 | yes | - |
| 11 | 1 | 122 | 1 | 12 | 0 | yes | yes | 664290 | yes | - |
| 11 | 2 | 244 | 13 | 24 | 13420 | yes | yes | 13138180 | yes | - |
| 11 | 3 | 366 | 25 | 36 | 52460 | yes | yes | 69307590 | yes | - |
| 11 | 4 | 488 | 37 | 48 | 129320 | yes | yes | 222140040 | yes | - |
| 11 | 5 | 610 | 49 | 60 | 256200 | yes | yes | 545684650 | yes | - |
| 11 | 6 | 732 | 61 | 72 | 445300 | yes | yes | 1135072140 | yes | - |
| 11 | 7 | 854 | 73 | 84 | 708820 | yes | yes | 2106514830 | yes | - |
| 11 | 8 | 976 | 85 | 96 | 1058960 | yes | yes | 3597306640 | yes | - |
| 11 | 9 | 1098 | 97 | 108 | 1507920 | yes | yes | 5765823090 | yes | - |
| 11 | 10 | 1220 | 109 | 120 | 2067900 | yes | yes | 8791521300 | yes | - |
| 11 | 11 | 1342 | 121 | 132 | 2751100 | yes | yes | 12874939990 | yes | - |
| 11 | 12 | 1464 | 133 | 144 | 3569720 | yes | yes | 18237699480 | yes | - |
| 13 | 1 | 170 | 1 | 14 | 0 | yes | yes | 2212210 | yes | - |
| 13 | 2 | 340 | 15 | 28 | 26520 | yes | yes | 42233100 | yes | - |
| 13 | 3 | 510 | 29 | 42 | 104040 | yes | yes | 221422110 | yes | - |
| 13 | 4 | 680 | 43 | 56 | 257040 | yes | yes | 708311800 | yes | - |
| 13 | 5 | 850 | 57 | 70 | 510000 | yes | yes | 1738607850 | yes | - |
| 13 | 6 | 1020 | 71 | 84 | 887400 | yes | yes | 3615189060 | yes | - |
| 13 | 7 | 1190 | 85 | 98 | 1413720 | yes | yes | 6708107350 | yes | - |
| 13 | 8 | 1360 | 99 | 112 | 2113440 | yes | yes | 11454587760 | yes | - |
| 13 | 9 | 1530 | 113 | 126 | 3011040 | yes | yes | 18359028450 | yes | - |
| 13 | 10 | 1700 | 127 | 140 | 4131000 | yes | yes | 27993000700 | yes | - |
| 13 | 11 | 1870 | 141 | 154 | 5497800 | yes | yes | 40995248910 | yes | - |
| 13 | 12 | 2040 | 155 | 168 | 7135920 | yes | yes | 58071690600 | yes | - |
| 13 | 13 | 2210 | 169 | 182 | 9069840 | yes | yes | 79995416410 | yes | - |
| 13 | 14 | 2380 | 183 | 196 | 11324040 | yes | yes | 107606690100 | yes | - |
| 17 | 1 | 290 | 1 | 18 | 0 | yes | yes | 15085800 | yes | - |
| 17 | 2 | 580 | 19 | 36 | 78880 | yes | yes | 275567280 | yes | - |
| 17 | 3 | 870 | 37 | 54 | 310880 | yes | yes | 1433151000 | yes | - |
| 17 | 4 | 1160 | 55 | 72 | 770240 | yes | yes | 4572511200 | yes | - |
| 17 | 5 | 1450 | 73 | 90 | 1531200 | yes | yes | 11211289800 | yes | - |
| 17 | 6 | 1740 | 91 | 108 | 2668000 | yes | yes | 23300096400 | yes | - |
| 17 | 7 | 2030 | 109 | 126 | 4254880 | yes | yes | 43222508280 | yes | - |
| 17 | 8 | 2320 | 127 | 144 | 6366080 | yes | yes | 73795070400 | yes | - |
| 17 | 9 | 2610 | 145 | 162 | 9075840 | yes | yes | 118267295400 | yes | - |
| 17 | 10 | 2900 | 163 | 180 | 12458400 | yes | yes | 180321663600 | yes | - |
| 17 | 11 | 3190 | 181 | 198 | 16588000 | yes | yes | 264073623000 | yes | - |
| 17 | 12 | 3480 | 199 | 216 | 21538880 | yes | yes | 374071589280 | yes | - |
| 17 | 13 | 3770 | 217 | 234 | 27385280 | yes | yes | 515296945800 | yes | - |
| 17 | 14 | 4060 | 235 | 252 | 34201440 | yes | yes | 693164043600 | yes | - |
| 17 | 15 | 4350 | 253 | 270 | 42061600 | yes | yes | 913520201400 | yes | - |
| 17 | 16 | 4640 | 271 | 288 | 51040000 | yes | yes | 1182645705600 | yes | - |
| 17 | 17 | 4930 | 289 | 306 | 61210880 | yes | yes | 1507253810280 | yes | - |
| 17 | 18 | 5220 | 307 | 324 | 72648480 | yes | yes | 1894490737200 | yes | - |

* **Flagged records: 0 / 72.**
* t3 integrality failures: 0; t3 lower-bound failures: 0; t3 upper-bound failures: 0; C4 lower-bound failures: 0; moment-identity failures: 0.
* Smallest margin `t3 - Pi*C(m,3)` over the grid: **0** (at (q=3,m=1), (q=5,m=1), (q=7,m=1), (q=9,m=1), (q=11,m=1), (q=13,m=1), (q=17,m=1); the m=1 row is degenerate because C(1,3)=0). Restricted to m >= 2 the smallest margin is **60** at (q=3,m=2).

**Closed form of t3 (found by symbolic expansion).**

```
t3(q,m) = m*(m-1)*(q-1)*(q^2+1)*(m*q-m+q+2)/6
```

This is a polynomial in (q,m), so the j=3 integrality test cannot depend on any delicate divisibility: on the whole grid t3 is an integer (72/72), and a residue check (m mod 3 versus q mod 3) shows 6 divides the numerator for all q,m >= 1. The integrality half of the sieve is therefore provably vacuous.

## 3. Verdict: what the sieve proves

**Nothing.** No (q,m) in the grid violates any of the necessary conditions, so the sieve proves non-existence for **no** pair in the grid:

```
proved_nonexistence = []
```

That includes the known hard case: **the sieve does not flag W(3,3) m=3 even though no 3-ovoid of W(3,3) exists** (verified below). The task brief expected a flag there; the exact computation says otherwise — t3 = 220 is an integer and exceeds the forced 40, C4 = 8730 exceeds the forced 1080 and is below C(30,4) = 27405. Any claim that the moment sieve excludes m=3 for q=3 would be false.

Why the relaxation is too weak, concretely: the sieve only tests the multiset of plane intersection numbers. An m-ovoid would additionally need the *polarity-consistent* assignment (k1 exactly at the planes whose pole lies in S), and it needs the generator counts to be constant; neither is expressible in the raw moments. Indeed any set whose plane intersections take only the two values k1,k2 with a = |S| planes of type k1 automatically satisfies M_1 and M_2.

## 4. Verification layers

### 4.1 Symbolic (sympy, exact)

* `(q^4-1)/(q-1) = (q+1)(q^2+1) = q^3+q^2+q+1`: True / True
* j=1 identity residual: `0` -> holds: True
* j=2 identity residual: `0` -> holds: True
* t3 closed form: `m*(m - 1)*(q - 1)*(q**2 + 1)*(m*q - m + q + 2)/6`, denominator `6` (polynomial: False)
* boundary m=1 (ovoid): t3 = `0` (an ovoid has no collinear triple)
* boundary m=q+1 (S = all points): t3 symbolic = `q*(q - 1)*(q + 1)*(q**2 + 1)*(q**2 + q + 1)/6` equals `#lines(PG(3,q))*C(q+1,3)` for all q: True; same check for C4: True
* numeric boundary spot checks for q = 3,5,7,9,11,13,17 all pass: True

### 4.2 Explicit coordinate models (exhaustive enumeration of PG(3,q))

Every point, line and plane of PG(3,q) is enumerated from reduced row echelon forms; the symplectic form is `B(x,y) = x0y2 - x2y0 + x1y3 - x3y1`.

| check | q=3 | q=5 |
|---|---|---|
| n_points | 40 | 156 |
| n_lines | 130 | 806 |
| n_planes | 40 | 156 |
| n_generators | 40 | 156 |
| plane_size | [13] | [31] |
| line_size | [4] | [6] |
| generator_size | [4] | [6] |
| every_plane_is_a_polar_hyperplane | True | True |
| polar_hyperplanes_distinct | True | True |
| planes_through_point_values | [13] | [31] |
| planes_through_line_values | [4] | [6] |
| ok | True | True |

### 4.3 Exhaustive census of partial ovoids of W(3,3) (independent search)

```
partial ovoids by size : {'0': 1, '1': 40, '2': 540, '3': 3240, '4': 9450, '5': 13824, '6': 10080, '7': 2880}
total / max size       : 40055 / 7
size q^2+1 = 10        : 0
```

The census (40,055 sets, sizes 0..7, 2,880 of size 7) reproduces the independent repo experiment `w33-ovoid-20261201` exactly. Since a 1-ovoid would be a partial ovoid of size q^2+1 = 10, **W(3,3) has no 1-ovoid**; and because the complement of an m-ovoid in W(3,q) is a (q+1-m)-ovoid, **W(3,3) has no 3-ovoid**. So the literature claim is confirmed in the form: the only nontrivial m-ovoid of W(3,3) is m=2 (m=4 is the trivial all-points 4-ovoid).

### 4.4 The sieve validated end-to-end on real objects

* W(3,3) m=2: a 2-ovoid was found by exact-cover search (20 points); complete count of 2-ovoids of W(3,3): 432 (exhaustive, 7231 nodes). On it:
    * plane-intersection multiset = `{'5': 20, '8': 20}`, predicted `{'5': 20, '8': 20}` -> True
    * M_1, M_2, M_3, M_4 match the sieve formula: True, True, True, True
    * brute-force collinear triples = 60 = sieve t3 60 -> True
    * M_3 = C(|S|,3) + q*t3 holds -> True; brute-force coplanar 4-subsets = 1470 <= C4 = 1500 -> True
    * t3 >= Pi*C(m,3) -> True; all checks `all_ok = True`
* W(3,3) m=q+1=4 (all 40 points, a genuine 4-ovoid): t3 = 520 (sieve predicts 520), C4 = 28600 (predicts 28600), all_ok = True. The same identity is proved symbolically for all q.

### 4.5 W(3,5) witnesses from the repo (read-only cross-check)

* `m=2`: file says size 52, method `MILP (HiGHS) feasibility, 120 s cap`, its own line histogram `{'2': 156}`. Status: satisfies the plane-intersection necessary condition (polarity-independent).
    * plane multiset measured in our coordinates: `{'7': 52, '12': 104}` = predicted `{'7': 52, '12': 104}` -> True; sieve t3/C4 reproduced: True/True
    * caveat: generator histogram in our polarity `{'0': 15, '1': 25, '2': 76, '3': 25, '4': 15}` is not constant, so the stored indices belong to a conjugate polarity. The plane-multiset agreement is still meaningful (it is polarity-independent) but it does not by itself re-prove existence; existence of W(3,5) m=2,3 rests on the repo MILP witnesses and their own verified line histograms.
* `m=3`: file says size 78, method `MILP (HiGHS) feasibility, 180 s cap`, its own line histogram `{'3': 156}`. Status: satisfies the plane-intersection necessary condition (polarity-independent).
    * plane multiset measured in our coordinates: `{'13': 78, '18': 78}` = predicted `{'13': 78, '18': 78}` -> True; sieve t3/C4 reproduced: True/True
    * caveat: generator histogram in our polarity `{'0': 7, '1': 12, '2': 29, '3': 60, '4': 29, '5': 12, '6': 7}` is not constant, so the stored indices belong to a conjugate polarity. The plane-multiset agreement is still meaningful (it is polarity-independent) but it does not by itself re-prove existence; existence of W(3,5) m=2,3 rests on the repo MILP witnesses and their own verified line histograms.

### 4.6 Own bounded search for W(3,5) m-ovoids in our polarity

* m=2: found = False, size = None, nodes = 1317115, 60.0s (bounded search, not an absence claim)
* m=3: found = False, size = None, nodes = 2106594, 90.0s (bounded search, not an absence claim)

## 5. Known-case sanity checks required by the brief

* W(3,5) m=2 exists -> sieve must not flag: flags = `[]` -> PASS
* W(3,5) m=3 exists -> sieve must not flag: flags = `[]` -> PASS
* W(3,3) m=3 does not exist -> brief expected a flag: flags = `[]` -> **the sieve does NOT flag it** (honest negative; the non-existence is real and is verified independently in 4.3, but it is invisible to these moments)
* W(3,3) m=1 (no ovoid) -> flags = `[]`; also not flagged, although t3 = 0 there (proved symbolically for every q), so no moment of order <= 4 can see it
* W(3,3) m=2 (exists, 432 of them) -> flags = `[]` -> PASS
* W(3,3) m=4 = all points (trivially exists) -> flags = `[]` -> PASS

## 6. Files

* `sieve_moments.py` - the sieve over the grid; writes `result.json`
* `verify_sieve.py` - symbolic + geometric verification; writes `verification.json`
* `search_w35.py` - bounded independent search for W(3,5) 2- and 3-ovoids; writes `w35_search.json`
* `make_summary.py` - renders this file

Reproduce:

```
python sieve_moments.py && python verify_sieve.py && python search_w35.py && python make_summary.py
```

## 7. Scope and honest limits

* A flag would have been a proof of non-existence (a violated necessary condition); there are no flags, so this experiment proves no non-existence statement at all.
* Absence of a flag is *not* evidence of existence.
* The sieving conditions are necessary conditions derived from plane-intersection moments of order <= 4 only. Nothing here touches the literature existence results for m-ovoids of W(3,q); those are used only as controls.
* The exhaustive enumerations are for q=3 and q=5 only; the grid rows for q>=7 are pure exact arithmetic, not geometric searches.
