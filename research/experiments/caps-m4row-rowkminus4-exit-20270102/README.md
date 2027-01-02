# caps-m4row-rowkminus4-exit (2027-01-02, 0630z fast lane)

Stage-2 kit for the FOURTH-LAST en_scan row (family row k-4) of
the caps m4 threshold program (K8490 single-scalar model): the
EXIT LAW and canonical census, completing the K8507 stage-1
chain (Lemma D, ROW-KMINUS4 extraction, base-free t4, dominance
t_4 > t_3 iff k >= 9, four-row staircase, D4' no-tie hand proof).

Status: ALL PASS, 11,185 machine checks (report in
`output/rowkminus4_exit_report.json`; stdout byte-identical
across two consecutive runs, ~5 s).  Provenance: blob-SHA-pinned
published T35 engine (P0), published K8494 anatomy json for the
E4 cross-check.

## Theorem chain

**E1 (increasing chain, B0inc4 table).** For every `k = 9..45`
there is a minimal base `B0inc4(k)` such that

```
t_0 < t_1 < t_2 < t_3 < t_4
```

at EVERY base `B >= B0inc4(k)` (verified upward to `B = 200`;
table in the report: 129, 57, 43, 38, 37, 37, 38, ..., 106 —
peaking at `k = 13,14` with 37, then roughly `2k + slowly
growing`, reaching 106 at k=45).  The top step `t_4 > t_3` is
base-free for `k >= 9` (K8507 D3'); the lower steps are
base-dependent (their difference polynomials in `B` have
positive leading coefficients, the same mechanism as row k-3's
B0inc table in K8505).  NO closed form for `B0inc4(k)` is
claimed.

**E2 (exit law).** Under the chain (`k >= 9`,
`B >= B0inc4(k)`), with `ncP[0..4] > 0` (grid-verified) and the
D4' no-tie lemma (hand proof, K8507 amendment), row k-4 fails
exactly on

```
N < N4*(k),   N4*(k) = min{N >= 1: k^{N+k-4}(3k^3+k^2+k+1)
                            >= 3(k-4)(k-1)^{N+k-1}}
```

(base-free; the comparison is monotone in `N` and the tie is
killed by D4').  Hand proof: `nbad(N) = 0` iff `r(N) >= t_j`
for all `j` (positions 5..k-1 have `ncP = ncS = 0` and
contribute `s_j = 0`, never bad; `s_0 > 0` follows from
`r >= t_4 > t_0`), which under the chain is `r(N) >= t_4`; the
first such `N` is `N4*` by D4' no-tie.  At the canonical bases
(`B = a0(k)-2`): exit == N4* for ALL `k = 15..45` (31/31,
theorem instances since canonical >= B0inc4(k)) and ALSO for
`k = 9..14` (6/6) — the latter are recorded MODEL FACTS outside
the chain domain: at `k = 12,13,14` the row max is still
`t_4` (exit explained locally), at `k = 9,10,11` the row max is
`t_0` but `r(N4*)` jumps past the whole threshold band
(machine-checked: `r(N4*) > max_j t_j` and
`r(N4*-1) < t_4`).  Unlike row k-3 (whose k=6 canonical base
was a genuine boundary with exit > N3), row k-4 has NO canonical
failure of the exit law in `k = 9..45`.

**E3 (count-6 census).** At the canonical bases, the failing
range has count exactly 6 for ALL `k = 9..45` EXCEPT

```
k = 24:  dip {N4*-1 = 47: 2}
k = 28:  dip {N4*-1 = 60: 2}
```

both single LAST-STEP dips with count 2, i.e.
`r(N4*-1) in (t_2, t_3)` (machine-verified at those bases).
Compare row k-3's canonical count-5 failures {10, 17, 28}
(K8505 D5b): the failure sets are DIFFERENT ({24, 28} vs
{10, 17, 28}), and both k=24 and k=28 dips recover two levels
(count 2) whereas row k-3's k=10 dip recovered two levels and
k=17/28 one level.  The count-6 law on the failing range is
equivalent to `r(N4*-1) <= t_0(B)`; its failure domain is
governed by the quartic `h4_k(B) = S_{k-4}(B) - r(N4*-1)
P_{k-4}(B) >= 0` (the K8503/K8506 analog; single-crossing
analysis of a QUARTIC is the open next rung).

**E4 (anatomy cross-check).** The published K8494 anatomy
row k-4 exits at `k = 28..35` equal `N4*(k)`, 8/8 (61, 64, 67,
71, 74, 78, 81, 85) — an independent path: published engine
table data vs the closed-form threshold crossing.  Notably
`N4*(28) = 61` is exactly where the published row k-3 anomaly
`(61,25):3` sits: the row k-4 exit and the row k-3 dip share
the N=61 step at k=28.

**E5 (segments).** At the canonical bases, `k = 15..45`: on
`[N4*(k), N3(k))` the failing set is

```
{k-1: 3, k-2: 4, k-3: 5, k-4: 0}
```

for every k EXCEPT the two PUBLISHED row k-3 dip points
`k = 17` (`N = 27`) and `k = 28` (`N = 61`), where row k-3 has
count 3 (the K8505 D5b dips land INSIDE the new segment; rows
k-1/k-2/k-4 are unchanged there).  On `[N3, NEXP)` row k-4
contributes 0 with row k-1 = 3 (published segments re-verified
with the new row excluded).  The four-row staircase of exits
`N4* <= N3 <= N2 <= NEXP` is now a table-level law at canonical
bases for `k = 15..45` (all four exits verified).

## Hand proofs vs machine content

- Universal (hand): E2 (chain + support + no-tie D4' + monotone
  comparison), the E1 mechanism claim (base-dependent lower
  steps), E3's equivalence `count-6 ⟺ r(N4*-1) <= t_0`.
- Machine-verified on recorded grids: the B0inc4 table and
  upward chain (k=9..45 to B=200), canonical exits (37/37 for
  k=9..45), count-6 census with the two dips, the small-k model
  facts (k=9..14), the anatomy cross-check (8/8), segments
  (k=15..45).
- NOT claimed: a closed form for B0inc4(k); the count-6 domain
  threshold B4(k) (quartic single-crossing, open); the exit law
  for `k <= 8` (t_3 > t_4 there by K8507 D3', a genuinely
  different regime); 11x11 status UNKNOWN; verdicts not
  consumed.  check.py / build.py not run (PC unreachable this
  session).

## Files

- `scripts/rowkminus4_exit.py` - the verifier (P0 + G1..G6).
- `output/rowkminus4_exit_report.json` - PASS report, 11,185
  checks.
- `MANIFEST.sha256` - SHA-256 of the two files above and this
  README.
