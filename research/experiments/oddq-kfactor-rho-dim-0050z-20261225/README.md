# k-factor mixed-parity grid product: factor-level rho dim formula (K3232)

Session: 0050z fastlane, 4th half, 2026-12-25. Knowledge item: **K3232**.

This resolves the problem left open by K3231 ("k >= 3 mixed-parity factor-level
dim formula") and completes the CRT product framework: for pairwise-coprime
cyclic factors, the grid product now has BOTH the closed form (K3230 Lemma A')
AND a factor-level dimension formula, for any k >= 2 and any parity.

## Setup

n_1, ..., n_k pairwise coprime (any parity), k >= 2, N = prod(n_r).
C_r = cyclic_{n_r}(g_r), g_r | x^{n_r}+1 monic (repeated factors allowed).
h_r := (x^N+1)/(x^{n_r}+1). G = grid product, CRT-relabeled:
x(t) = xor_r a_r(t mod n_r).

Notation: s_r = v_2(n_r), a_r = val_{x+1}(g_r),
w_r := (x^{n_r}+1)/g_r (co-generator; deg w_r = n_r - deg g_r = dim C_r),
**rho_r := val_{x+1}(w_r) = 2^{s_r} - a_r**, E := 2^{v_2(N)}.

## Main theorem (K3232, proved)

**(T) factor-level dim formula, any k >= 2, any pairwise-coprime parity:**

    dim G = sum_r dim C_r - sum_r rho_r + max_r rho_r.

Equivalently the kernel of the sum map C_1 x ... x C_k -> G has

    dim K = sum_r rho_r - max_r rho_r.

(Note: deg w_r = dim C_r, so all quantities are factor data.)

### Specializations (all verified)

- **k = 2 (K3231)**: sum - max = min(rho_1, rho_2). For odd-odd,
  rho_r in {0,1} equals kappa_r and min = kappa_1*kappa_2. For even-odd,
  min(rho_even, rho_odd) with rho_odd in {0,1} again equals kappa_1*kappa_2.
  So (T) reduces exactly to the K3231 kappa-formula.
- **all factors odd (K3229)**: rho_r = 1 - e_r with e_r = [(x+1)|g_r], and
  sum rho - max rho = (k-1) - sum e + prod e (case split on whether all
  e_r = 1), so (T) reduces exactly to K3229's
  sum dim - (k-1) + sum e - prod e.
- **k = 2 odd (K3227)**: both of the above coincide: dim1+dim2-1+e1+e2-e1e2.

The rho-form is the parity-free invariant: e_r cannot distinguish
val_{x+1}(g_r) = 1 from full multiplicity 2^{s_r}; rho_r = val_{x+1} of the
co-generator sees exactly the right thing. For k >= 3 the kernel dimension
is NOT a product of pairwise indicators: the "sum minus max" shape is
genuinely new structure (the k >= 3 kernel is multilinear, not pairwise).

## Proof

K3230 Lemma A' (proved there, machine-verified here at k in {2,3,4}):
G = cyclic_N(g_G) with g_G = gcd(g_1h_1, ..., g_kh_k, x^N+1), and
dim G = N - deg g_G. So it suffices to compute deg g_G by valuations.

**Step 1 (valuation of x^n+1 at phi != x+1).** For irreducible
phi != x+1 let f = ord_phi(x) (odd, since f | 2^{deg phi}-1). Then
phi | x^n+1 iff f | n, and in that case val_phi(x^n+1) = 2^{v_2(n)}
(write n = 2^s u, u odd: x^n+1 = x^n-1 = (x^u-1)^{2^s}, and x^u-1 is
squarefree for u odd). In particular val_phi(x^N+1) = E for every
phi != x+1 dividing x^N+1, and x^N+1 = (x+1)^E * prod_{phi != x+1, f|N} phi^E.

**Step 2 (f divides at most one n_r).** f > 1 is odd and the n_r are
pairwise coprime, so f | n_r and f | n_t (r != t) is impossible.

**Step 3 (valuation of g_r h_r at phi != x+1).** If f | n_s (unique s):
val_phi(g_s h_s) = val_phi(g_s) + E - 2^{s_s} = E - val_phi(w_s)
(since val_phi(g_s) = 2^{s_s} - val_phi(w_s)); for r != s,
val_phi(g_r h_r) = 0 + E = E (f does not divide n_r, so phi does not
divide x^{n_r}+1, hence not g_r). If f divides no n_r (f still | N via
splitting across coprime factors): all val_phi(g_r h_r) = E.

**Step 4 (phi-part of g_G).** val_phi(g_G) = min_r val_phi(g_r h_r)
  = E - val_phi(w_s) if f | n_s, else E.

**Step 5 (sum over phi != x+1).** The classes {phi : f | n_s} (one per s)
and {phi : f | N, f divides no n_r} partition {phi != x+1 : f | N}, and
sum_{phi != x+1, f|N} deg phi = N/E - 1 (Step 1). Every phi | w_s has
f | n_s, and the x+1-part of w_s has multiplicity rho_s, so
sum_{phi != x+1, f|n_s} deg phi * val_phi(w_s) = deg w_s - rho_s. Hence

  sum_{phi != x+1} deg phi * val_phi(g_G)
    = E*(N/E - 1) - sum_s (deg w_s - rho_s).

**Step 6 (x+1-part).** val_{x+1}(g_r h_r) = a_r + E - 2^{s_r} = E - rho_r,
so val_{x+1}(g_G) = min_r (E - rho_r) = E - max_r rho_r.

**Step 7 (assemble).**
deg g_G = E*(N/E - 1) - sum_s(deg w_s - rho_s) + E - max rho
       = N - sum_s deg w_s + sum rho - max rho.
Using deg w_r = dim C_r:
dim G = N - deg g_G = sum_r dim C_r - sum_r rho_r + max_r rho_r. QED

## Census (independent machine verification)

`scripts/kfactor_rho_dim_verify.py` enumerates 15 tuples and ALL generator
polynomial combos (divisors of x^{n_r}+1 including repeated-root divisors,
zero and full codes), N <= 210, 1160 combos total:

| tuple class | tuples | combos |
|---|---|---|
| k=2 odd-odd (regression) | (3,5) | 16 |
| k=2 mixed | (3,2),(3,4),(5,4),(7,2),(9,2),(15,2),(3,10) | 248 |
| k=3 odd (regression) | (3,5,7) | 128 |
| k=3 mixed | (3,2,5),(3,2,7),(5,4,3),(3,4,5),(9,2,5) | 400 |
| k=4 mixed | (3,2,5,7) | 384 |

Checks per combo:
- **(A)** every grid generator divisible by g_pred: 1160/1160.
- **(B)** rank of the generator span = N - deg g_pred: 1160/1160
  (independent re-verification of K3230 Lemma A' at k in {2,3,4}).
- **(D)** rho-formula dim = rank: **1160/1160** (the new theorem; includes
  all 784 mixed-parity combos where no factor-level formula existed).
- **(C)** K3229 e-formula (verbatim) vs rank: 872 match / 288 fail, with
  **0 failures among all-odd tuples** — the e-formula is exactly the odd
  specialization, and its failure boundary is mixed parity only,
  consistent with K3230/K3231.
- **(E)** k=2 kappa-formula (K3231) regression: 248/248.

Deterministic: re-run byte-identical JSON
(sha256 cba6ee731e76f22a7ff183bcb114118f4ee4ff4327af4fbebf6a456cba18222c),
~0.6 s, exit 0, stdlib only.

Example (hand-checkable): ns = (3,2,5), g = (x+1, x^2+1, 1):
C_1 = even-weight code of length 3 (dim 2, rho_1 = 0), C_2 = zero code
(dim 0, rho_2 = 0), C_3 = full F_2^5 (dim 5, rho_3 = 1).
(T): dim = (2+0+5) - (0+0+1) + 1 = 7 = rank (N = 30, deg g_G = 23).
Note the all-ones word is in C_3 but not in C_1 (odd weight), so the
"constant-word collision" that the e-formula miscounts does not occur.

## Relation to published items

- **K3231**: fills its explicitly-open problem (k >= 3 mixed-parity
  factor-level dim). K3231's kappa-formula is the k=2 specialization.
- **K3230**: pairs their any-parity closed form with the any-parity
  factor-level dim formula; their boundary counterexample (k=2) is inside
  the census; the (A)/(B) checks independently re-verify Lemma A' at
  k in {2,3,4} on 1160 combos (their kit: 720 combos).
- **K3229**: the all-odd k-factor e-formula is the exact odd
  specialization (0 census failures on all-odd tuples, both k=2 and k=3).
- **K3227**: k=2 odd specialization.
- **K3223 / K3225 / K3226**: unchanged (E-factor, gcd != 1 boundary out
  of scope: K3223's E_3 x E_3 non-cyclic is the boundary).

With K3232, the CRT product framework is complete for pairwise-coprime
factors: (factor count k) x (parity) x {grid, tensor} all have closed
forms and factor-level dimension formulas (tensor: dim T = prod dim_r,
K3229 B / K3230 B', parity-free).

## Open

- gcd(n_r, n_t) != 1 boundary (K3223: E_3 x E_3 non-cyclic): no closed
  form expected in general; classification of when the grid is cyclic
  remains open.
- Kernel STRUCTURE for k >= 3 (dim is now closed-form; the multilinear
  map's kernel as a code is not yet described).

## Files

- `scripts/kfactor_rho_dim_verify.py` - self-contained verifier (stdlib
  only), writes `kfactor_rho_dim_verify.json` to the CWD.
- `outputs/kfactor_rho_dim_verify.json` - per-tuple tallies + sample
  failures (empty on ALL PASS).
- `outputs/kfactor_rho_dim_verify.log` - captured stdout of a clean run.
- `MANIFEST-sha256` - sha256 of all kit files.

## Reproduce

```
cd outputs
python3 ../scripts/kfactor_rho_dim_verify.py    # ~0.6s, exit 0, RESULT: ALL PASS
```
