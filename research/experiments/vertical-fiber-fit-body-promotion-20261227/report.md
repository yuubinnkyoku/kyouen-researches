# fit-body promotion: cand_y == bodyFor(y) for y=23..28 (K3508 candidate)

Date: 2026-12-27 (session 0245z, fast lane)
Depends on: K3502 (all-y two-token closed form, proved), K3507 (descr body universal, proved)
Promotes (observed -> proved): K1258 (y=23), K3487-fit (y=24), K3488 (y=25), K3489 (y=26), K3491 (y=27), K3493 (y=28)

## Claim

Let H(R;(x,y);z) be the two-token vertical-fiber Grundy value and bodyFor(y)
the published K3507 descr-body (makeOdd/makeEven at literal Y=y). Then the
published fit正本 satisfy, as functions on all (z, x, R) with z >= 0, x >= y,
R >= 0:

  cand23 == bodyFor(23), cand24 == bodyFor(24), ..., cand28 == bodyFor(28)

where cand23 is the Python K1258 fit (cand23.py) and cand24..cand28 are the
JavaScript K3487-fit/K3488/K3489/K3491/K3493 fits. Combined with K3502
(H(R;(x,y);z) = bodyFor(y)(z,x,R) for ALL y >= 1, x >= y, z >= 0, R >= 0,
proved), transitivity gives cand_y(z,x,R) = H(R;(x,y);z) universally for
y = 23..28, promoting the six fit items from observed to proved.

## Why this is not circular

K3502/K3507 were proved against the raw double-recursion engine (K3507's
own audit: 196,569,239 engine points, bad 0, re-run natively this session:
PASS with all published expected values). The fits cand_y were produced
before bodyFor existed (2026-11-23 / 2026-12-26) by independent fitting
against raw probes. This experiment only establishes cand_y == bodyFor(y);
the universal claim then rides on K3502, which never touches cand_y.

## Checks (verify_fit_body_promotion.js, strict gate vs fixed EXPECTED)

- P1 text identity: for y = 24..28, the inT_y/inP_y blocks of cand_y, after
  the mechanical substitution Y -> literal y, are byte-identical
  (whitespace-normalized) to the makeOdd/makeEven internal blocks of the
  published K3507 verifier, for both the odd-y (Y odd) and even-y
  orientations; all helpers (qOdd/odd/bk) identical across files.
  20/20 block pairs IDENTICAL.
- P1b wrapper identity: the cand_y(z,x,R) wrappers of cand24..cand28, after
  inT<Y>/inP<Y> renaming, are byte-identical to the canonical 4-line wrapper
  `if (R<=0) return 0; if (inT(z,x,R)) return 2; if (inP(z,x,R)) return 1;
  return 0;` — the same wrapper makeOdd/makeEven return. With blocks +
  helpers + wrapper all identical, cand_y and bodyFor(y) execute
  character-identical code on every input: the identity is complete, not
  sample-based.
- P6 cross-language AST identity (verify_cand23py_identity.js): cand23.py
  (Python, published K1258 fit正本) and makeOdd(23) (JavaScript, published
  K3507 body) are parsed by small language-subset parsers into canonical
  ASTs and required structurally equal. All transforms are
  semantics-preserving and machine-checked (=== -> ==, odd(E) -> E%2==1,
  Math.floor(A/B) -> A//B, chained comparisons -> conjunctions, Python
  ternary -> JS ternary, &&/|| flattened, else-branch flattening only when
  the then-branch is machine-verified return-complete, 8-entry identifier
  rename table). ONE guarded equivalence is used: Python
  `(d + 3 * Y) // 2` vs JS `(d + 3 * Y) / 2`, sound because both are guarded
  by `(d + 3 * Y) % 4 == 0 / == 2` (even dividend); the rule must fire
  exactly 2 times and the guard adjacency is verified textually.
  Result: qOdd, bk, inT, inP, wrapper ALL IDENTICAL; 3 tamper self-tests
  (band lower 2Y+2 -> 2Y+3, pin lower Y+1 -> Y+2, wrapper inT/inP swap)
  all detected. Hence cand23.py == bodyFor(23) as functions, completely.
- P2 machine sweep, cand_y vs bodyFor(y), bad 0 everywhere:
  dense z=0..80, x=y..y+60, R<=x+z+120 (1,057,374..1,082,079 pts per y);
  merge z=90..160, x=y..y+30, R<=x+z+60 (537,044..548,049 pts, 2,201
  merge rows each); deep sparse z in {300,700,1500} (11,196..11,240 pts).
  Total 10,060,946 points, 0 disagreements.
- P3 raw engine end-to-end (ZS = zmax+2 to defeat memo aliasing at the
  x==y merge line): y=23 box1 z=0..36, x=23..60 (183,483 pts) engine vs
  cand23 and engine vs bodyFor(23) both bad 0; y=23 box2 merge z=48..90
  (131,150 pts, of which 107,039 are merge rows x <= z-24) both bad 0 --
  the first live-engine merge-row evidence for y=23 beyond the published
  out-of-box spot; y=24..28 small boxes (61,845..64,449 pts) both bad 0.
- P4 fail-closed tamper battery (probe grid z<=60, x=y..y+40, R<=x+z+60;
  zmax=60 is required so pin rows with negative d, reachable only at
  z >= y+|d|, are inside the grid):
  T1 cand23 z-odd beyond pin z+2Y -> z+2Y+2: detected (bad 760);
  T2 cand27 tail threshold Y+1 -> Y: detected (bad 380);
  T3 cand25 pin op lower Y+1 -> Y+2: detected (bad 6; the removed pin row
  is d = 2-Y = -23, off = Y+1, first reachable at z = 48);
  T5 cand23 band lower 2Y+2 -> 2Y+3: detected (bad 799);
  T4 cand23 bandInt upper x+Y-1 -> x+Y: NOT detected, and this is a real
  parity-shield inertness, not a probe gap: for odd Y every bandInt
  comparison site has x even, so off = R-z has x parity, and the boundary
  point off = x+Y is odd-parity only when x is even... concretely, at the
  flipped bound the accepted set gains only points with off = x+Y-1+1 =
  x+Y, which at odd Y has opposite parity to x, and bandInt sites require
  off = x (mod 2), so no grid point changes value. Recorded as a small
  parity-shielding lemma observation; all four ACTIVE tampers detected.
- P5 body dumps for the cross-language check (below).

## Cross-language check (verify_cand23py_grid.py)

bodyFor(y) values on fixed grids (dense z=0..36, x=y..y+36, R<=x+z+50;
merge z=50..90, x=y..y+12, R<=x+z+40) dumped to output/pygrid-body-y<y>.json
by the Node verifier, then the published PYTHON fits evaluated on the
identical grids:

  cand20.py (proved lineage K1242): 146,483 + 73,021 pts, bad 0;
  cand22.py (proved lineage K1246/K1256/K1257): 149,221 + 74,087 pts, bad 0;
  cand23.py (K1258 fit正本): 150,590 + 74,620 pts, bad 0.

The y=20/22 legs cross-check the dump pipeline against an independent
(proved-lineage) implementation, so a silent dump bug cannot fake the
y=23 result. The y=23 merge leg (z=50..90, x <= z-24 rows present) is the
first Python-side merge-row agreement for y=23.

## Verdict

cand_y == bodyFor(y) for y = 23..28 is established as a complete
functional identity: P1/P1b (JS text identity incl. wrappers, y=24..28)
and P6 (cross-language AST identity, y=23) are code-level certificates,
independently corroborated by 10M+ machine points (P2/P3), a fail-closed
tamper battery (P4) and a Python grid cross-check (P5 +
verify_cand23py_grid.py). With K3502 proved (H = bodyFor(y) for all
y >= 1), cand_y = H universally for y = 23..28, and the six fit items
are promoted observed -> proved.

Scope note: this promotion covers the fit items' universal claim only;
it does not touch the 11x11 empty-board UNKNOWN status, consumes no
verdicts, and check.py/build.py were not run (sandbox convention
disclosure).
