# K3631 — D10 shape universality kappa=1..15 (V28 S10), 0937z lane, 2026-12-28

## What this kit is

Completes the D5..D10 shape-universality program: the parametric shape
law S10 (D10) reproduces the pinned engine (sha256 865b2f71..., git-blob
563e361f) exactly at DEFk-D10 = H(s-k, X, s-k-10) for **kappa=1..15**
(envelope s<=30 per kappa), with only the parity layer alternating
(P = par(s) for kappa odd, parp(s) for kappa even). Follows K3628
(D5/D6/D7) and K3629 (D8/D9); this closes the last open D in the
D5..D10 x kappa=1..15 grid (90 law instances).

## Method: merged-skeleton extraction, kappa=1/2/3 triple

The published DEF1-D10 (K3593), DEF2-D10 (K3599), DEF3-D10 (K3605) laws
were bridged from their kits byte-exactly (sanity3.js re-verifies all
three vs the pinned engine: bad=0, output/bridge_tamper.txt). The
skeleton was merged from the DEF3-D10 bones; the mu2 r in {0,1,2}
table, the only region where the three parents disagree in structure,
was re-derived mechanically from engine values at kappa=1,2,3
(derive_mu2.js / derive2.js / derive3.js): for each slot (sig, j, mn, r)
the engine values at the three kappas were P-normalized (value == P(s)
-> P-slot, else constant); 0 conflicts, i.e. no slot needs a
kappa-dependent constant other than the par/parp parity layer.
Parametric exception families (R=[3,3], R=[4], R=[4,3], R=[3,3,3],
R=[5] etc.) are carried as pattern matches, not fixed-s constants.

## V28: S10 (D10), kappa=1..15, 397,624 families, bad=0

Skeleton (P = par(s) kappa odd / parp(s) kappa even; r = #1s;
Y = non-1 parts, mu = min(Y)):

- ones -> P(s); m1: m=2 -> 0, m=4 -> 1, r<5 -> r%2, else P(s)
- p2 (all-2s, j parts): j=3 -> 1, r=1 -> 1, r=4 -> 0, else P(s)
- p3 (all-3s): r=0 -> 0, r=3 -> 1, r=4 -> 0, else P(s)
- uniform tail r>=5: [3,2,1^r] -> 1, else P(s)
- mu5: r=0 -> (mu=5 ? P(s) : 0), r=1 -> 1, r=2 -> 0, r=3 -> 1, r=4 -> 0
- mu4: r=0: n4=1 -> 1, R=[5] -> 1, [4,4,4] -> 1 (s=12, k<=2
  in-domain), else P(s); r=1 -> P(s), r=2 -> 0, r=3 -> 1, r=4 -> 0
- mu3n1: r=0: R=[4,4]/[5,4] -> 1 (s=11/12 boundary), R contains 4 ->
  P(s), else 1; r=1 -> 0, r=2 -> P(s), r=3 -> 1, r=4 -> 0
- mu3R (n3>=2): r=0: R=[5]&n3=2 -> 1 (s=11 boundary), R in
  {[6],[5,4],[4,4,4]} -> P(s), else 0; r=1: R=[4] -> 0, else P(s);
  r=2 -> P(s), r=3 -> 1, r=4 -> 0
- mu2 (R = non-2 parts, j = #2s): r=3 -> P(s), r=4 -> 0; r=0:
  j=1: mn=3 -> 0, mn=4: R=[5,4] -> 1 (s=11 boundary) else P(s),
  mn>=5 -> 1; j=2 -> 0; j>=3: R=[3,3] -> 0, R=[4] -> 0, else P(s);
  r=1: j=1: mn=3 -> P(s), else 0; j>=2: (sig=1, mn=3, R=[4,3] or
  [3,3,3]) -> P(s), (sig=1, mn=5, R=[5]) -> P(s), else 1; r=2:
  j=1 -> 1, R=[3] -> 1, else P(s)

Boundary exceptions concentrate at s=11 (kappa=1 only in-domain) and
s=12 (kappa<=2), extending the K3628/K3629 pattern (exceptions at
s = kappa+D). All exceptions are single families or narrow pattern
classes listed above; no scattered exceptions.

Per-kappa totals (s=10+k..30): kap=1: 28,490; kap=2..15: 28,434 /
28,357 / 28,256 / 28,121 / 27,945 / 27,714 / 27,417 / 27,032 / 26,542 /
25,915 / 25,123 / 24,121 / 22,866 / 21,291. All bad=0
(output/shape_d10_k*.txt, chunked 10+k..24 / 25..27 / 28..30 per kappa).

## New full-class laws first published here

- **DEF4-D10, DEF5-D10, DEF6-D10, ..., DEF15-D10 (12 laws).** No prior
  publication found: no DEF4-D10/DEF5-D10 kit or commit (searched commit
  messages), no shape-univ-d10 kit.
- Re-derives DEF1-D10 (K3593), DEF2-D10 (K3599), DEF3-D10 (K3605) with
  the envelope extended to s<=30.

With K3628/K3629, the D5..D10 x kappa=1..15 shape-universality grid
(90 law instances) is complete.

## Verification layers

1. Pinned engine byte-exact from the published kits (git-blob 563e361f,
   sha256 865b2f71...; bridged files re-verified by sanity3.js).
2. Full census kappa=1..15, s<=30 per kappa: 397,624 families, bad=0
   (JS engine, chunked; output/shape_d10_k*.txt).
3. **Independent Python xcheck over the FULL envelope** (xcheck.py):
   raw mex recursion re-implemented from the game definition (no
   empty-fiber shortcut), law hand-ported; kappa=1..15, s<=30,
   397,624 families, bad=0 (output/xcheck_d10.txt). This is a
   complete second implementation, not a sub-envelope sample.
4. Far-OOS probes beyond the envelope: s=31..32 all kappa=1..15
   (15,191 fams/kappa) and s=33..34 kappa=1..3 (22,453 fams/kappa),
   all bad=0 (Python; output/xcheck_d10.txt). OOS, not part of the
   claim envelope.
5. Falsifiability (tamper.js, tamper2.js): 21 branch edits (each
   constant flipped or P-slot replaced), every one produces bad>0
   immediately in kappa=1..5, s<=22 (output/bridge_tamper.txt). No
   tamper is value-equivalent in-domain.

## Structural observations (CLAIM, data-carried)

1. The mu2 r in {0,1,2} table is D10-specific in complexity: unlike
   S8/S9 (where mu2 splits are tightness-driven), the S10 mu2 table
   has parametric exception families (R=[3,3], R=[4], R=[4,3],
   R=[3,3,3], R=[5]) that persist for all s, plus sig/mn conditions.
   The derive scripts + raw tables are preserved (output/mu2table*.txt)
   for the planned cross-D meta-table.
2. Boundary exceptions at s=11 (kappa=1) and s=12 (kappa<=2) follow the
   s = kappa+D concentration pattern seen in K3628 (D6/D7, s=8) and
   K3629 (D8 s=9, D9 s=10).
3. Parity-layer alternation par/parp by kappa parity confirmed across
   15 more law instances; the D5..D10 x kappa=1..15 grid is now fully
   shape-covered with a single parity mechanism.

## Claim status

CLAIM, not a theorem. Envelope kappa=1..15, s<=30 per kappa (far-OOS
probes to s=34 are supporting evidence only). No statement here is
universal over all s or all kappa. 11x11 empty board UNKNOWN,
untouched. Verdicts NOT consumed; WIN/LOSS adjudication is the chain
owner's exclusive right. check.py / build.py not run (scheduled task
without desktop access).

## Files

- engine.js — pinned engine (git-blob 563e361f)
- shape_d10.js — V28 S10 law (the published artifact)
- verify_s10.js, verify_chunk.js — envelope verifiers (SMAX env /
  chunked)
- sanity3.js + claims_def1d10.js / claims_def2d10.js /
  claims_def3d10.js — bridged published laws + re-verification
- derive_mu2.js, derive2.js, derive3.js — mechanical mu2 table
  derivation from kappa=1,2,3 engine values
- tamper.js, tamper2.js — falsifiability harness
- xcheck.py — independent Python engine + law port
- census.js — generic census dump utility
- report.md, MANIFEST-sha256, output/ (7 output files)

## Reproduce

```
node sanity3.js                                  # bridge re-verification
for k in 1..15: node --max-old-space-size=2048 verify_chunk.js $k $((10+k)) 24
                node --max-old-space-size=2048 verify_chunk.js $k 25 27
                node --max-old-space-size=2048 verify_chunk.js $k 28 30
node tamper.js; node tamper2.js                  # falsifiability
python3 xcheck.py 1 15 24; python3 xcheck.py 15 15 27
python3 xcheck.py 1 3 30; python3 xcheck.py 4 8 30; python3 xcheck.py 9 15 30
```

## NEXT (candidates, not started here)

- Cross-D meta-table: S5..S10 skeletons side by side (the mu2 table's
  D-dependence is now the richest dataset; output/mu2table*.txt).
- D11: OFF0-D11 / DEF1..3-D11 not yet lawed; D11 shape universality
  needs those parents first.
- Proof attempts: parity layer and the r>=5 uniform tail from the
  engine recursion (move C is the only z-move; induction on s).
