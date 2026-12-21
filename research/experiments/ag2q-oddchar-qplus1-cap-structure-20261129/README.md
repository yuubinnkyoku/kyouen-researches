# ag2q-oddchar-qplus1-cap-structure-20261129 (K1423, fast lane)

**Result (one line).** For q odd, every size-(q+1) cap of AG(2,q) is exactly
an external conic section (proved; count q³(q−1)²/2, all u=0, D=q+1,
complete); plus the complete AG(2,5) cap spectrum by exhaustive census:
complete caps exist only in sizes 5 and 6, so the minimal complete cap size
of AG(2,5) is 5 = q.

## Theorems

- Theorem A [PROOF, cites Segre S1 as in K1422]: size-(q+1) cap ⟹ (q+1)-arc
  ⟹ conic with all points affine ⟹ external section ⟹ u=0, D=q+1, complete,
  #=q³(q−1)²/2. Machine: q=3 (54, via K1422 exh3), q=5 (1,000, all 177,100
  six-subsets), q=7 (6,174, exhaustive DFS) — all exactly perT[0].
- Theorem B [MACHINE]: AG(2,5) full cap census sizes 1..6
  ({25, 300, 2000, 6500, 6600, 1000} caps; complete only at sizes 5 (600)
  and 6 (1000)); minimal complete cap size 5. Data points m(3)=4, m(5)=5,
  m(7)=6; no trend claimed (literature: much smaller complete caps for large
  q — disclosed, unverified).

## Calibration

- K1422 Theorem 4/5: the 1,000 external sections and 600 complete size-5
  caps match its perT/joint values exactly.
- K1418: m(7) = 6 = q−1 consistent (secant sections complete from q ≥ 7).
- Caps in AG(2,5) have size ≤ 6 (any cap is an arc in PG(2,5), size ≤ 6);
  the census is therefore complete.

## Files

- `scripts/qp1.js` — generator (census5: subset scan q=5 sizes 1..6;
  dfs8: exhaustive DFS over AG(2,7) size-8 caps). Node, no deps.
- `scripts/verify_qp1.py` — independent verifier (int % fields, frozenset
  lines, conics re-enumerated by quadratic-form scan). 11 checks.
- `scripts/fresh_run.sh` — clean regeneration + verify; prints
  FRESH-RUN-OK.
- `PROOF.md`, `DECLARATION.md`, `MANIFEST-sha256.txt`,
  `out/census5.json`, `out/dfs8.json`.

## Reproduce

```
bash scripts/fresh_run.sh   # FRESH-RUN-OK + ALL: PASS (11 checks)
```

## Status

Standard 11×11 board: always UNKNOWN; no verdict consumed; no game claims.
(As with K1422: the theorems apply to the q=11 geometry — #size-12 caps of
AG(2,11) = 11³·10²/2 = 66,550, all complete — recorded for the long lane.)
