# Kit: T1-CLOSED-FORM (K8404, fast lane)

Theorem (universal in a, hand proof; machine-checked per a):

> For all integers `a >= 4` and all integers `v`:
> `NumL_a(a,1,v) = 3(a-5) * prod_{i=0}^{a-2}(v-i)`.
>
> With the t=0 board identity `NumL_a(a,0,v) = 0` (every term of
> NumL_a carries a factor t), this is the exact closed form of the
> k=1 slice of the t=0 column:
> `d_1(0)|(a,v) = 3(a-5) v(v-1)...(v-a+2)`.

Corollary T1-THRESHOLD (a >= 6, sign reading):

> `d_1(0)|(a,v) = 0` iff `0 <= v <= a-2`; `d_1(0)|(a,v) > 0` iff
> `v >= a-1`. The t=1 board identity degenerates exactly at
> `v = a-1` -- K8403's observation `d_1(0)|(8,7) > 0` is the a=8
> case, and the deep-census k=1 structural zeros sit exactly on
> `v <= a-2`.

## Hand proof (6 lines of algebra on the NumL_a definition)

At `t = 1` the terms `t2, t6` vanish (`(t-1)t = 0`). Let
`P := prod_{i=0}^{a-2}(v-i)`. Then:

- `t1 = 4 * prod_{j=4}^{a-1}(v+1-j) * prod_{i=0}^{3}(v-i)
  = 4 P (v-3)` (the factor `(v-3)` appears in both products);
- `t3 = -2 v P`;
- `-t4 = (a-1) P`;
- `-2 t5 = -2 P (v-a+1)`.

Summing the bracket:
`4(v-3) - 2v + (a-1) - 2(v-a+1) = 3a - 15 = 3(a-5)`. QED.

Boundaries (pinned by G1/G3): the identity also holds at `a = 4`
(coefficient `-3`, sign flipped: `d_1(0)|(4,v) < 0` for `v >= 3`);
it FAILS for `a <= 3` (the t1 product overlap breaks; 5 mismatch
witnesses pinned in G1).

## Epistemic structure

- The hand proof covers ALL `a >= 4` (universality rests on it).
- G1 additionally PROVES the identity for each `a in [4,60]`:
  for fixed a, `NumL_a(a,1,v)` is a polynomial in v of degree
  `<= a` (each term is a product of at most a linear factors),
  the closed form has degree `a-1`; agreement on `76 >= a+1`
  points `v in [0,75]` is a complete per-a proof.
- G3's threshold census is finite; the corollary itself is a sign
  reading of the closed form (hand).

## Verifier

`scripts/verify_t1closed.py` (stdlib only, no sympy, no network):

- exact integer arithmetic; fail-closed; deterministic,
  byte-identical rerun (md5 confirmed); runtime ~0.3 s;
- output: `output/t1closed_verification.json` (status "ALL PASS").

Gates: G1-CLOSED 4,332 (per-a identity, a in [4,60] x v in [0,75],
plus the a<=3 failure witnesses), G2-DIFF 4,182 (definition tie
`diff(1,0,a,v) = NumL_a(a,1,v)` = closed form, a in [5,45] x
v in [0,50]), G3-THRESH 4,617 (zero exactly on v in [0,a-2],
positive on [a-1,80], a in [6,60]; a in {4,5} boundary), G4-STRUCT
2,224 (t=0 identity; v in {2,3} convention points, a in [5,45]).

Tamper tests (all fail-closed, observed): closed-form coefficient
`3(a-5) -> 3(a-4)` => G1 FAIL; product range `a-1 -> a-2` => G1
FAIL; threshold `a-2 -> a-3` => G3 FAIL; G2 tie `diff(1,..) ->
diff(2,..)` => G2 FAIL.

## Relations

- generalizes K8403's (8,7) degeneracy observation to a universal
  law; fully determines the k=1 structural zeros cited there;
- same engine as `caps-m4row-leadt0-20270101` (K8400),
  `caps-m4row-dasign-20270101` (K8402), `caps-m4row-v4low-20270101`
  (K8403, whose postscript verifier also carries this closed form
  as a G1 regression);
- closes the k=1 slice of Conjecture LOW-DIAG-NONNEG-V4 (K8400):
  on v >= 4, a >= 8, `d_1(0) >= 0` universally (zero or positive,
  never negative).

## 規約上の注記

check.py / build.py は PC 到達不可のため未実行。11×11 空盤は
UNKNOWN のまま。verdict 消費なし。全行 adoption-pending scratch。
WIN/LOSS 判定は chain owner 専権。
