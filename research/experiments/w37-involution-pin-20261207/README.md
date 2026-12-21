# Involution pin and class averaging (2026-12-07)

What this directory establishes, and what it refutes. Short version: the tempting
argument "count the fixed points of a hyperbolic involution over its conjugacy
class and conclude `2m = q+1` for odd `m`" is **wrong**, and the reason is
instructive enough to file. `W(3,7)`'s 3-ovoid question (Q9.1) is not settled
here.

## The population

For a prime `q` this directory builds `W(3,q)` from scratch (no imports beyond
the standard library), with points the canonical 1-spaces of `GF(q)^4` and the
symplectic form `<x,y> = x0 y1 - x1 y0 + x2 y3 - x3 y2`. The involution used is
`g = diag(-1,-1,1,1)`, i.e. `-1` on `U = <e0,e1>` and `+1` on `U^perp`. Every
claim below is asserted in the code rather than assumed: `g` preserves the form,
`g^2 = 1`, `|Fix(g)| = 2(q+1)`, the "mixed" lines (those meeting both `P(U)` and
`P(U^perp)`) number `(q+1)^2`, they are exactly the lines through the fixed
points, and the degenerate 2-spaces are exactly the lines.

## Files

| file | role |
|---|---|
| `pin.py` | geometry checks at q=3,5,7; rebuilds the stored q=5 witnesses and re-verifies that they are genuine m-ovoids; reports the total `\|S n Fix(g)\|` |
| `class_pin.py` | enumerates all nondegenerate 2-spaces, checks their number against `\|Sp(4,q)\|/\|SL(2,q)\|^2`, and evaluates both sides of the class identity |
| `invariant_pin.py` | builds each involution as an actual matrix, tests whether a stored witness is preserved by it, and emits the refuting histogram |
| `output/pin.json` | geometry + the q=5 positive control |
| `output/class_pin.json` | class identity for q=5 (m=2, m=3) and the q=7 arithmetic |
| `output/invariant_pin.json` | the refutation histogram |

## Results

1. **Class averaging is blind.** For every m-ovoid `S` and every conjugacy class
   `C`, `sum_{g in C} |S n Fix(g)| = m |C| |Fix(g)| / (q+1)`. For the
   involution class this is `2m|C|`. At q=5 with `|C| = 650` and `|Fix| = 12` the
   real witnesses give `3900 = 2*3*650` (m=3) and `2600 = 2*2*650` (m=2): both
   agree because the identity is forced. No count over a conjugacy class can
   constrain `m`.
2. **The pin needs invariance, and the invariant version is already known.**
   If `S` is `g`-invariant and `m` is odd then the parity argument runs line by
   line and gives `|S n Fix(g)| = q+1` together with `P(U) subset S` (or the
   mirror image). That is not new: K1610 (9) has the lemma and K1714 has the
   closed form `m = (alpha+beta)(q+1)/2` with `m in {0, (q+1)/2, q+1}`, of which
   `|S n Fix| = q+1` is the immediate corollary. What the code here shows is that
   dropping the invariance hypothesis makes the statement false:
3. **Refutation.** The real 3-ovoid of `W(3,5)` distributes its fixed points over
   the 36 mixed lines as `{0: 8, 1: 20, 2: 8}`. Its total is `6 = q+1 = 2m`, which
   is exactly why a naive check passes: at q=5 the numbers `q+1` and `2m` coincide.
4. No stored q=5 witness is preserved by any of the 650 involutions, so claim 2
   is not verified numerically here; it is a proof, and its q=7, m=3 instance is
   the independently derived statement in K1610 section 6.

## Reproduce

```
python pin.py
python class_pin.py
python invariant_pin.py
```

Each script rewrites its own file under `output/` with `newline="\n"` and no
timing field, so a rerun is byte-identical. Runtime is well under a minute each
at q=7 (2450 involutions x 400 points).

## Pinned hashes

```
2f82687dc614287313b9e12a94c6021b8b62ad17cb56ffec98d768b268abc708  pin.py
77f4d437a0de2120207f70ae20f5d69ec5041def2559dc3d6fd83277ac6405a5  class_pin.py
3b8145dbe694887b40e126be1e7bfabf406eca764de5ba81cf7cce61d222076e  invariant_pin.py
2d3b0c2a3d7098b7d9f2bb48dd85a12390972661bc08f955f76e44a304144959  output/class_pin.json
bfc1561c34147fe443394271e29c91caef620783b4c9af361e7a37883e0ad16d  output/invariant_pin.json
0b81bd8151647b1bcf9d73105707bb5f24493aa3133bba5e732cd3944a6fc3ca  output/pin.json
```
