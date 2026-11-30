# Counting ceiling for the Kyouen game on GQ(q,q), and its equality case

Independent bound, recorded 2026-12-01. All files here live in
`research/experiments/w33-hemisystem-20261201/independent_bound/`.

## Statement

Let $(P,\mathcal L)$ be a generalized quadrangle $\mathrm{GQ}(q,q)$: $q+1$ points per
line, $q+1$ lines per point, any two distinct points on at most one common line,
$|P| = |\mathcal L| = (q+1)(q^2+1)$.

Call $S\subseteq P$ **$s$-safe** if $|S\cap L| \le s$ for every line $L$. Then

$$(q+1)\,|S| \;=\; \sum_{L\in\mathcal L} |S\cap L| \;\le\; s\,(q+1)(q^2+1),
\qquad\text{hence}\qquad |S| \le s\,(q^2+1),$$

and **equality holds if and only if every line carries exactly $s$ points of $S$.**

For odd $q$ and $s=(q+1)/2$ the ceiling is $|P|/2$, and the equality case is precisely a
**hemisystem**: a set meeting every line in exactly half of its points.

## Proof

1. **Board counts.** $v:=|P|=(q+1)(q^2+1)$ and $b:=|\mathcal L|=(q+1)(q^2+1)$.
   Fix a line $L$ ($q+1$ points). For $p\notin L$ the $q+1$ lines through $p$ must hit $L$
   bijectively (each meets $L$ in at most one point, and pairwise they share only $p$), so
   there is exactly one line through $p$ meeting $L$. Counting points off $L$ along the
   lines meeting $L$: each of the $q+1$ points $y\in L$ lies on $q$ lines other than $L$,
   each with $q$ points off $L$, and these are all distinct (two points on at most one
   common line). Hence $|P\setminus L|=(q+1)q^2$ and
   $v=(q+1)+(q+1)q^2=(q+1)(q^2+1)$. Total incidences are $(q+1)v$ summed over lines and
   $(q+1)b$ summed over points, so $b=v$.

2. **Double count the incidence set** $I(S)=\{(p,L): p\in S,\ p\in L\}$.

3. **By points:** every $p\in S$ lies on exactly $q+1$ lines, so $|I(S)|=(q+1)|S|$.

4. **By lines:** grouping by line, $|I(S)|=\sum_{L\in\mathcal L}|S\cap L|$.

5. **Bound:** the sum has $b=(q+1)(q^2+1)$ non-negative terms, each $\le s$ because $S$ is
   $s$-safe, so $(q+1)|S| \le s\,(q+1)(q^2+1)$ and, dividing by $q+1>0$,
   $|S| \le s(q^2+1)$.

6. **Equality condition.** A sum of $b$ terms each $\le s$ equals $s\,b$ exactly when every
   term equals $s$; conversely if $|S\cap L|=s$ for all $L$ then
   $(q+1)|S| = s\,b = s\,(q+1)(q^2+1)$, i.e. $|S|=s(q^2+1)$. There is no slack anywhere, so
   the equivalence is exact.

7. **Half-size specialisation.** For odd $q$, $s=(q+1)/2$ gives
   $|S|\le (q+1)(q^2+1)/2 = |P|/2$, and equality means every line contains exactly
   $(q+1)/2$ of its points — a hemisystem.

**Scope note.** Only point-regularity, line-regularity and the number of lines are used;
the GQ axiom enters only through step 1. The bound applies verbatim to any incidence
structure that is $(q+1)$-regular on both sides with $(q+1)(q^2+1)$ lines.

## Arithmetic check

| board | $q$ | points | lines | line size | $q^2+1$ | ceilings |
|---|---|---|---|---|---|---|
| doily $\mathrm{GQ}(2,2)$ | 2 | 15 | 15 | 3 | 5 | $s=1,2,3 \mapsto 5,\ 10,\ 15$ |
| $W(3,3)$ | 3 | 40 | 40 | 4 | 10 | $s=1,2,3 \mapsto 10,\ 20,\ 30$ |

Both are consistent with $(q+1)(q^2+1)$: $3\cdot 5 = 15$, $4\cdot 10 = 40$.

## Ceiling versus the recorded values

| board | $q$ | points | lines | line size | $s$ | ceiling $s(q^2+1)$ | actual $K$ | attained | source |
|---|---|---|---|---|---|---|---|---|---|
| doily $\mathrm{GQ}(2,2)$ | 2 | 15 | 15 | 3 | 1 | 5 | 5 | yes | `gq22-spread-blocking-20261201/output/doily_spectrum.json` (`s1.maximal_by_size`) |
| doily $\mathrm{GQ}(2,2)$ | 2 | 15 | 15 | 3 | 2 | 10 | 10 | yes | same file (`s2.maximal_by_size`) |
| doily $\mathrm{GQ}(2,2)$ | 2 | 15 | 15 | 3 | 3 | 15 | not recorded | — | same file has no `s3` block |
| $W(3,3)$ | 3 | 40 | 40 | 4 | 1 | 10 | 7 | no | `w33-ovoid-20261201/output/w33_s1_spectrum.json` (`maximal_by_size`) |
| $W(3,3)$ | 3 | 40 | 40 | 4 | 2 | 20 | not recorded | — | no $s=2$ spectrum found in the repo |
| $W(3,3)$ | 3 | 40 | 40 | 4 | 3 | 30 | 29 | no | `w33-blocking-20261201/output/w33_blocking_family.json` (`K = 29`, `tau = 11`) |

Notes on the rows.

* **doily, $s=1$:** the 5-point examples are the 6 ovoids; every line carries exactly one
  of their points, so the ceiling is met.
* **doily, $s=2$:** 6 examples of size 10, each the complement of an ovoid, so every line
  carries exactly 2 points.
* **doily, $s=3$:** ceiling $=15=|P|$ is attained trivially by $S=P$; the repo file has no
  $s=3$ spectrum, so `actual_K` is marked *not recorded* rather than inferred.
* **$W(3,3)$, $s=1$:** equality at size 10 would be an ovoid of size $q^2+1=10$; the maximum
  partial ovoid is 7, so the ceiling is missed by 3.
* **$W(3,3)$, $s=2$:** this is the hemisystem row, ceiling $=20=|P|/2$. The bound only says
  $K\le 20$; no $s=2$ spectrum is recorded in the repo, so the row stays *not recorded*.
* **$W(3,3)$, $s=3$:** $K=29=40-11$ where $\tau=11$ is the minimum blocking-set size.
  Equality at 30 would mean every line exactly 3, equivalently a 10-point complement
  meeting every line once — an ovoid of size 10, which the max-partial-ovoid bound 7 rules
  out. So the ceiling genuinely cannot be attained here.

## Parity obstruction for $s=(q+1)/2$

The value $(q+1)(q^2+1)/2$ is an integer exactly for odd $q$:

* $q$ odd: $q+1$ and $q^2+1$ are both even, the product is divisible by 4, so
  $(q+1)(q^2+1)/2$ is an integer — $q=3:20$, $q=5:78$, $q=7:200$.
* $q$ even: $q+1$ and $q^2+1$ are both odd, so $|P|=(q+1)(q^2+1)$ is odd and
  $|P|/2$ is half-integral — $q=2:7.5$, $q=4:42.5$, $q=6:129.5$. Also
  $s=(q+1)/2$ is not an integer, so "exactly $(q+1)/2$ points on every line" is not a
  statement about integral point sets at all.

So a hemisystem — a set containing exactly half of the points of every line, hence exactly
half of all points — can only exist when $|P|$ is even, which for $\mathrm{GQ}(q,q)$ means
$q$ odd. For even $q$ the largest integral parameter is $s=q$, giving the trivial ceiling
$|P|$.

## Numerical verification

`verify_ceiling.py` rebuilds both boards from scratch (doily: 15 pairs of a 6-set, lines =
15 partitions; $W(3,3)$: 40 points of $\mathrm{PG}(3,3)$, lines = 40 totally isotropic
2-spaces for $x_0y_1-x_1y_0+x_2y_3-x_3y_2$) and checks:

* board profiles match the recorded data exactly: $15/15/3/3$ with 45 collinear pairs, and
  $40/40/4/4$ with 240 collinear pairs, at most one line per point pair;
* $(q+1)|S|=\sum_L |S\cap L|$ on 2000 random subsets per board — exact in all 4000 cases;
* exhaustive re-enumeration of $s$-safe sets reproduces the recorded spectra exactly:
  doily $s=1$: 192 sets, histogram $1,15,60,80,30,6$, $K=5$; doily $s=2$: 7945 sets,
  $K=10$; $W(3,3)$ $s=1$: 40055 sets, histogram $1,40,540,3240,9450,13824,10080,2880$,
  $K=7$;
* the number of ceiling-size safe sets equals the number meeting every line in exactly $s$
  points (6 and 6 for the two doily rows), confirming the equality condition; for
  $W(3,3)$ $s=1$ no set meets every line in exactly 1 point, matching $K=7<10$.

Run log: `verify_log.txt` (ends with `ALL CHECKS PASS`), machine-readable output:
`verify_output.json`. No $K$ value in this report was invented; every one is read from the
cited JSON, and missing values are marked *not recorded*.
