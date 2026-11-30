# MANIFEST — K1453 experiment kit `ag2q-monomial-delta-20261130`

Subject: δ(S) of monomial hyperovals M_d = {(t^d, t, 1)} ∪ {INF, N} in PG(2, 2^h).
New results: closed forms for δ (Theorem A′, all categories), arc-free diagonal lines for
all 4-arcs in char 2 (Theorem V′), mirror collineation M_{2^i} = τ(M_{2^{h−i}}) (Theorem B),
par2 bijection dichotomy for pseudo-translation hyperovals (Theorem P2), and exhaustive
image statistics at q ∈ {8, 16, 32, 128} for d ∈ {2, 4, 6, 8, 16, 32, 64}.

## Files

| file | role |
|---|---|
| `probe_monomial_delta.py` | primary: symbolic engine (GF(2)[a,b,c,e]) + exhaustive enumerations, 88 checks |
| `verify_monomial_delta.py` | independent verifier: 2nd irreducible polys, Gaussian-elimination diagonal points, δ = X×Zp, full-space GF(16)^4 / GF(32)^3 / GF(64)^3 / GF(128)^2 identity evaluations, independent recount, 58 checks |
| `PROOF.md` | statements, hand proofs, exhaustive data tables, open problems, bug disclosure |
| `fresh_run.sh` | regenerates `out/*.json` from the two scripts |
| `out/probe_monomial_delta.json` | probe output (ALL_PASS) |
| `out/verify_monomial_delta.json` | verifier output (ALL_PASS) |

## Reproduction

```
bash fresh_run.sh          # ~36 s (probe) + ~28 s (verify), Python 3, stdlib only
```

sha256 of recorded outputs (2 consecutive runs byte-identical on the authoring machine):

```
8275d1d46abd437397be4dd403b1f0bf49eef8b17fb3717431fc8b9486a30e5b  out/probe_monomial_delta.json
fe9995c68c46981de95af31d86e1926684fb6d8c552934c8cf8eef4f329f8368  out/verify_monomial_delta.json
```

Environment: Python 3.12, no third-party packages. No randomness; iteration over ordered
index ranges; JSON with sorted keys.

## Check inventory (probe: 88, verifier: 58)

* S1 par4 sum-form exact identities, d ∈ {2,4,6,8} (symbolic) — 4
* S2 par3+N / par3+INF / par2 proportional identities, d ∈ {2,4,6,8} (symbolic) — 12
* S3 d=2 recoveries of the K1452 Theorem A forms (symbolic) — 3
* N1 hyperoval validity, 16 configs — 16
* N2 par4 closed form vs brute δ, all C(8,4) 4-subsets, (h,d) = (3,4),(3,6) — 2
* N3 Theorem V′ full enumeration, 9 configs × 4 categories — 9
* N4 q ≤ 32 exhaustive image statistics vs declared constants, 6 configs × 4 categories — 25
* N5 q=128 light categories vs declared constants — 11
* N6 q=128 par4 heavy full sweeps vs declared constants (incl. Segre d=6 and regular mirror d=64) — 6
* V1 field sanity (2nd irreducible polys) — 4
* V2 hyperoval validity, Sarrus determinant, 16 configs — 16
* V3 par4 exact identity over full GF(16)^4, d ∈ {4,6} — 2
* V4 par3N/par3INF line identity over full GF(32)^3 (d ∈ {4,6}) and GF(64)^3 (d=8) — 6
* V5 par2 line identity over full GF(32)^2 (d ∈ {4,8}) and GF(128)^2 (d ∈ {16,32}) — 4
* V6 q=32 (5,4),(5,6) full recount, Gaussian-elimination δ — 8
* V7 Theorem P2 par2 data, 7 configs — 7
* V8 q=128 light categories independent recount — 8
* V9 q=128 par4 heavy independent recount (d ∈ {4,6,64}) — 3
