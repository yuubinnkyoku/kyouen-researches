# PROOF — q = 49, 64, 81 prime-power complete-cap/arc bounds

## 0. Scope

This kit extends the published K1414 bounds (q = 25, 27, 32) to q = 49, 64, 81.
Nothing in this note proves new combinatorics: the lemmas and PG transfers are
exactly those audited as **field-free** in the K1414 kit
(research/experiments/ag2q-primepower-complete-cap-bounds-20261129/PROOF.md,
§2–§3). What is new here is only the arithmetic instantiation for three
larger fields and the resulting numbers. This note records the new
instantiations, the verification protocol, and the non-claims.

## 1. Fields

| q | field | modulus (low-degree first) | irreducibility |
|---|---|---|---|
| 49 | GF(7)[t]/(t²+1) | `1,0,1` | −1 non-residue mod 7 (7 ≡ 3 mod 4); also machine-verified |
| 64 | GF(2)[t]/(t⁶+t+1) | `1,1,0,0,0,0,1` | primitive polynomial of degree 6 over F₂; machine-verified |
| 81 | GF(3)[t]/(t⁴+t+2) | `2,1,0,0,1` | machine-verified |

Machine verification = `gfcap p e mod selftest`: commutativity, associativity,
distributivity over the **full** multiplication table (q³ triples), additive
roundtrip, and existence of an inverse for every nonzero element. The last
dies if the modulus is reducible, so irreducibility is proved on every run,
not assumed. Encodings: poly basis 1,t,…,t^(e−1); elements = base-p digit
strings; add/sub digit-wise mod p; point index i = y·q + x; lines x=c (q) and
y=mx+b (q²), total q²+q. All identical to the K1414 conventions.

## 2. Lower bounds (inherited, field-free)

K1410 lemmas A/B2/C (secant capacity; direction classes are matchings;
secant-pair concurrency) use only "two points determine a line", "every line
has q points over GF(q)", "two distinct lines meet in ≤ 1 point", and
elementary counting — the K1414 §2 audit applies verbatim to every GF(q),
hence to 49, 64, 81. The published table script gives first-admissible
k = 12 (q49; k≤10 by A, k=11 by C), 13 (q64; k≤11 by A, k=12 by C), 15 (q81;
k≤13 by A, k=14 by C): out/lemma_bounds.json. Rigorous:
**min AG(2,49) ≥ 12, min AG(2,64) ≥ 13, min AG(2,81) ≥ 15.**

## 3. PG correspondence (inherited, field-free)

- **D4** (K1413): a complete k-arc in PG(2,q) has external lines
  q²+q+1 − C(k,2) − k(q+2−k) > 0 throughout our upper range (19/23/27), so
  every complete arc of size ≤ upper has an external line; deleting it leaves
  an AG(2,q) complete cap of the same size. Hence min_PG ≥ min_AG here.
- **D2** (K1413): an AG complete k-cap covering all q+1 directions plus the
  line at infinity is a complete k-arc of PG(2,q). All three witnesses have
  full direction coverage (machine-checked by both implementations), so
  min_PG(2,49) ≤ 19, min_PG(2,64) ≤ 23, min_PG(2,81) ≤ 27.

Both arguments use only incidence facts over GF(q) (K1414 §3 audit).

## 4. Upper-bound witnesses and verification

A terminal of greedy growth is a complete cap by construction (growth stops
exactly when no point is addable, and "addable ⟺ unattacked" is immediate
from the cap definition — the K1409 observation). Witnesses:

- AG(2,49) 19-cap (40-restart seed-1 greedy, restart 6)
- AG(2,64) 23-cap (same run family, restart 0)
- AG(2,81) 27-cap (same run family, restart 6)

Each is verified by two independent implementations (C census over all
q(q+1) affine lines with closed-form assertions sec=C(k,2), tan=k(q+2−k),
ext=q(q+1)−…; polynomial-class Python verifier with the same assertions as
hard `assert`s; make_outputs_ext.py fails closed unless both implementations
agree on cap/complete/all_dirs and on sec/tan/ext):
- q49 k19: sec=171 tan=608 ext=1671 dirs=50/50
- q64 k23: sec=253 tan=989 ext=2918 dirs=65/65
- q81 k27: sec=351 tan=1512 ext=4779 dirs=82/82

## 5. Calibration (encoding pinning against published witnesses)

The K1414 published witnesses are reproduced exactly by this binary:
q25 k12 (sec=66 tan=180 ext=404 dirs=26), q27 k12 (sec=66 tan=204 ext=486
dirs=28), q32 k14 (sec=91 tan=280 ext=685 dirs=33) — out/calibration.log.
This pins the p=3 (→ q81) and p=2 (→ q64) arithmetic code paths against
independently published witnesses; q49's p=7 path is new but covered by the
same full field selftest.

## 6. What is NOT claimed

- The exact minima for AG/PG(2,49), (2,64), (2,81) remain open.
- The SA NOTFOUND runs at k = greedy-min − 1 (out/neg_*.log; terminal-subset
  and random inits, t0 ∈ {2,3,8,16}, up to 400×800k terminal-subset and
  40×4M random restarts, seeds 1–6) are search-effort context only, never
  nonexistence claims (K1414 §4 documented premature NOTFOUNDs at q27/q32
  refuted by continued runs; the same caution applies a fortiori here).
- No statement about the 11×11 kyouen board or any game position is made;
  all results are finite-geometry bookkeeping and the board stays UNKNOWN.
