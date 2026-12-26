# scratch/eigen-round23

Round23 scout: exact spectral/incidence/lattice reformulation of W(3,7) line-side 2-covers.
Scratch only; no tracked edits or commits. See [REPORT.md](REPORT.md) for full evidence and
[results.json](results.json) for machine-readable summary.

## Reproduce (from repo root)
```
python scratch/eigen-round23/01_spectral_verify.py    # ~110 s; verifies H srg/spectrum and all known10080
python scratch/eigen-round23/02_modp_ranks.py         # mod-p ranks of N, A, known differences
python scratch/eigen-round23/03_B_eigenspace_rank.py  # B involution and E_-8 = E_+ (91) + E_- (84)
```

## Headline
- `N^T N = H + 8I`; `H` is srg(400,56,6,8) with spectrum `56^1, 6^224, (-8)^175`.
- For 100 lines `s`, `w=4s-1`: `Nw=4(l-2)`, `w^T A w = 16E = 14||w_6||^2`,
  `E=sum(l_p-2)^2 = 2e(S)-800 = (7/8)||w_6||^2`. So 2-cover ⇔ `E=0` ⇔ `Nw=0` ⇔ `Hw=-8w`.
- All 10080 tracked masks: load 2 everywhere, `Nw=0`, `Hw=-8w` exactly, entries `{-1,3}`,
  norm^2 1200, sum 0, `wS.wT=16|S∩T|-400`.
- Mod-p: `rank_Fp(N)=225` for p=2..19; `rank_Fp(A)=50` at p=2 (nullity350), `141` at p=7
  (nullity259), else 225. Known differences have rank 91 over every tested p. Full SNF not computed.
- Tracked pseudo-involution `B`: 8 fixed lines + 196 line transpositions, 0 fixed points.
  `E_-8 = E_+ ⊕ E_-` with dims **91 + 84**. Known 10080 W are B-fixed and span exactly E_+;
  E_- (84 dims) is unseen. Any non-known cover has nonzero `e=s-Bs ∈ L∩E_-`, `w=w_+ + 2e`
  with `w_+∈L∩E_+`; reduced 196 ternary variable formulation recorded.
- No new cover and no nonexistence bound/proof.
