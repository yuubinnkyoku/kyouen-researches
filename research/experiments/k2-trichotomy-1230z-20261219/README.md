# k2-trichotomy-1230z: universal k=2 winner map (Theorem k2map)

Fast-lane kit for K2670 next-task (a): a complete, machine-checked
description of `W(t)`, `D(t)` and the failure predicate for the k=2
Tka ladder over **all real t > 1**, with the K2670 k=2 structural
account corrected to its exact domain of validity.

Claim: `research/claims/2026-12-19-1230z-k2trichotomy-claim.md`.
K item: `research/knowledge/items/K2671-k2-winner-map-universal.md`.

## Contents

- `proof.md` — theorem statement, three corollaries, proof method,
  epistemic status. Start here.
- `scripts/k2walk.py` — the universal proof engine (K2652-style
  three-level critical decomposition; exact Sturm chains, Fraction
  brute force, self-healing candidate discovery). Deterministic.
- `scripts/k2validate.py` — independent closed-form validator
  (no shared code with the walk).
- `outputs/k2walk.json` — walk output: 43 verified sub-intervals with
  exact critical points, winner pieces, and winner subsets
  (`winners_W`, `winners_D` per interval).
- `outputs/k2validate.json` — validation output: 852 exact rational
  points, 0 mismatches (W, D, failure).
- `MANIFEST-sha256.txt` — checksums of all kit files.

## Reproduce

```
python3 scripts/k2walk.py       # ~1.5 s, deterministic; writes outputs/k2walk.json
python3 scripts/k2validate.py  # ~2 s; writes outputs/k2validate.json
sha256sum -c MANIFEST-sha256.txt
```

Environment: Python 3, stdlib only (fractions, math). No third-party
packages.

## Result (summary)

For t > 1, with r1 = (2+sqrt(7))/3, alpha = 1+sqrt(2), t4 ~ 3.46944
(root of t^4-3t^3-2t^2+t+1), t5 ~ 2.19280 (root of
t^4-t^3-9t^2+3t+1), t6 ~ 2.67673 (root of 2t^4+t^3-9t^2-3t+1):

- W: x1+x2 on (1, r1) and (alpha, t4); H0+h2 on (r1, sqrt(3)) and
  (t4, 2+sqrt(5)); H0+h1 on (sqrt(3), alpha); 2*x2 on (2+sqrt(5), inf).
- D: x1+x2-h1+h2 on (1, sqrt(3)); x1+h1+x2-h2 on (sqrt(3), t5) and
  (t6, 2+sqrt(3)); 2(x2+h2) on (t5, t6); 2*x2 on (2+sqrt(3), inf).
- failure (W = D) <=> t >= 2+sqrt(5) (Theorem F re-derived); the gap
  region [2+sqrt(3), 2+sqrt(5)) has the pair structure winning D but the
  staircase still winning W.
- K2670's W formula holds exactly on [alpha, inf) and fails on
  (1, alpha); K2670's D formula holds on (sqrt(3), t5) u (t6, inf)
  and fails on (1, sqrt(3)) and (t5, t6). The corrected account is
  Theorem k2map.

## Epistemic status

- Theorem k2map and Corollaries 1-2: **[PROVED]** (universal over
  t > 1; machine-checked exact proof, see proof.md).
- Corollary 3 (K2670 domain classification): validity on each domain
  follows from Theorem k2map [PROVED]; the mismatch counts on invalid
  domains are finite Farey-grid computations [COMPUTED].
- The 852-point validation is a finite independent check [COMPUTED],
  not part of the proof.
- Not done here: K2670 next-task (b) census extension (k <= 60,
  t <= 500, TT prefilter) remains open; sparse-failure (k >= 3)
  questions untouched; 11x11 empty-board UNKNOWN unchanged.

check.py / build.py gates are not applicable to this kit (no board or
verdict files); repo gates were checked per AGENTS.md.
