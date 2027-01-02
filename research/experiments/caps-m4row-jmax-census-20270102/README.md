# caps-m4row-jmax-census (2027-01-02, 0400z fast lane)

Two-reading census of the "j=0 row-max threshold law" across ALL EIGHT
published E_N en-scan kits (k = 28..35), disentangling two definitions
that previous items partially conflated, and a monotonicity regime map
of the per-row threshold sequences. Extends K8490/K8491/K8492 (threshold
model), K8494 (row anatomy), K8495 (k=35 threshold kit).

## The two readings

With t_{i,j} = ncS[i][j]/ncP[i][j] (exact Fraction) on the row's support
(ncP > 0) and exitN(t) = max{N in the scan window : r(N) < t}:

- **VALUE reading**: argmax_j t_{i,j}. This is what the K8492 kit
  computed (`thr[i][0] != max(thr)`) and what K8495 G3 used.
- **EXIT-N reading**: whether j=0 sits on the row's max-exit side
  (exitN(t_0) == max_j exitN(t_{i,j})). This is what K8491 actually
  verified ("j=0 ... 行最大閾値"; its k=31 row-26 exception is the
  {68:2, 69:4} split with j=0 on the early side).

## Findings (all exact, finite, machine-checked; 367 checks, PASS)

**F1 VALUE band law (corrects K8492 README finding #1).** The
value-reading violations form a CONTIGUOUS band [lo(k), k−2] at EVERY
k = 28..35 — 85 rows total — and every violating row has
jmax = k−i (the TOP of the row's support):

| k | 28 | 29 | 30 | 31 | 32 | 33 | 34 | 35 |
|---|----|----|----|----|----|----|----|----|
| band | 20..26 | 19..27 | 19..28 | 19..29 | 20..30 | 20..31 | 21..32 | 21..33 |
| lo(k) | 20 | 19 | 19 | 19 | 20 | 20 | 21 | 21 |

There is NO "emergence at k=31": K8492's published k=28..30 exception
lists are exactly this band (cross-checked 3/3 against the published
K8492 EXPECTED literals, machine-read from the published script), and
the band persists through k=31..35. K8492 README finding #1 ("the law
'emerges' between k=30 and k=31") compared the VALUE reading at
k=28..30 with the EXIT-N reading at k=31..34; under neither reading
does the law emerge at k=31 (see F2).

**F2 EXIT-N census (confirms K8491 exactly).** j=0 sits on the
max-exit side for every failing row except the j0-early rows:
k=28 {24, 25}, k=31 {26}, k=35 {23, 30} — 5 rows total; k=29/30/32/33/34
have none. K8491's published claim (k=31 exception row 26 only,
k=32/33/34 all rows hold) is CONFIRMED, and the census extends it to
k=28..30 and k=35. The k=35 j0-early rows match the published K8495
output json (j0_in = "early" for (74,23) and (83,30)).

**F3 Monotonicity regime map (mechanism of F1).** Per-row threshold
sequences over the support are strictly monotone outside a small
transition band: strictly DECREASING on the low rows — starting
exactly at the N=55 band head f(55) once the regime appears (k ≥ 31) —
strictly INCREASING on the high rows, with the up band ending exactly
at k−2; between them a 0..3-row non-monotone transition (k=28: none,
k=29: 1, k=30: 2, k=31..35: 3 rows). Row k−1 satisfies the exact
identity t_{k−1,0} == t_{k−1,1} (8/8 kits). The value-argmax therefore
always sits at an endpoint: j=0 on the decreasing side, j=k−i on the
increasing side, which explains F1's jmax = k−i pattern.

**F4 split ⟺ anomaly.** A failing row has a SPLIT exit bundle
(>1 distinct exitN among its support thresholds) iff it is a published
count-anomaly row: 8/8 kits, 9/9 anomalies, machine cross-check against
the published K8494 anatomy json. j0-early (F2) is a 5/9 sub-type; the
other 4 (k=33 rows 15,16,17 and k=35 row 14) are j0-late splits.

**F5 K8495 G3 reframed.** K8495's "j=0 law RE-BROKEN at k=35" wording
inherits the reading conflation: under the VALUE reading the band never
went away (F1). K8495's k=35 literals (rows 21..33, jmax = k−i) stand
unchanged; the framing is corrected via K8496 and a pointer edit in
the K8495 item.

## Scan convention note (machine-read per kit)

The published en_scan evaluates k+1 points at base a0(k)−2 for
k=28..34 and k points for k=35 (the t35 kit is the only one with the
35-point row-0 truncation, harmless by the K8495 G6 lemma; irrelevant
here since row 0 never fails). The census uses each kit's own
published convention, machine-read from the published sources.

## Method

All 8 published kit modules are imported from a repo checkout and
pinned by git blob SHA; ALL construction parameters (apts, spts, family
names/args, scan window, scan base, scan point count, A0, NEXP) are
regex machine-read from the published sources. G1 reproduces all 8
published tables with 0 mismatches as a precondition. Fail-closed:
exit 1 on the first failed check. Tamper battery: 6/6 internal
mutations detected, plus 3/3 external scratch-repo tampers (K8494
anomaly inject / K8492 EXPECTED truncate / t31 table count) all exit 1;
clean rerun byte-identical.

```
python3 research/experiments/caps-m4row-jmax-census-20270102/scripts/jmax_census_scan.py <repo_root>
```

## Limitations

- Finite computation over the 8 published kits (k = 28..35). F1/F3 are
  empirical observations, not universal claims about all k.
- check.py/build.py not run (PC unreachable at publication time);
  generated-region regeneration deferred to consolidation.
- 11x11 empty board UNKNOWN. Verdicts NOT consumed.

## Contents

- `scripts/jmax_census_scan.py` — self-contained fail-closed verifier.
- `output/jmax_census_report.json` — recorded run (status PASS,
  367 checks, full per-kit census: bands, j0-early, regimes, splits).
- `MANIFEST.sha256` — sha256 of README, script, output.
