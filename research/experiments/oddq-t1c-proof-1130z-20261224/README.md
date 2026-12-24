# oddq-t1c-proof-1130z-20261224

T1c proof closure kit (1130z fastlane, 2026-12-24): the complete
elementary proof of T1c (c_P(rho a) = ext_{sP}(a) + h mod ncls) from
published proved ingredients only (K3174 PN/PN-eps + K3177 NEG-class/
NEG-row + K3099 MU + K3177 d-odd/h-parity), the resulting upgrade of
the EPS-XOR closed form to proved, the correction of the 1100z bundle's
stale "disc law not proved" residual (K3174 had already proved it with
the constant pinned), and a value-level all-orbit cross-check of the
disc law in the model conventions plus the new row-invariant T0.

## Contents

- `notes/notes-1130z.md` — §1 Lemma Z + row invariant T0 (proved, made
  explicit here), §2 the exact model-convention disc identity as K3174
  PN (constant correspondence gamma_q = -2/(eta*delta^2) = -2/Dg2^2 via
  tau_K = g2^h, no guessing; plus a route note for a direct-expansion
  alternative proof, NOT completed), §3 the T1c proof (main result),
  §4 corollaries (disc law proved / EPS-XOR closed form proved /
  RHO-TRANSFER remaining ingredients narrowed to ANCHOR-SWAP + tangent
  C=0 half-bit + write-up), §5 corrections to the 1100z residual list,
  §6 verification tables.
- `scripts/verify_disc_exact.py` — value-level verifier of the exact
  identity Delta_c = -2*eta^c*(t_a+t(c))/Dg2^2 over ALL line orbits
  (asym + twin, spread skipped), plus the T0 row identity, zero-set,
  chi level, kappa_q = -2/Dg2^2 closed form and chi(Dg2^2) = -1,
  q = 5..23 ALL PASS (0 failures; 3276 (orbit,class) exact checks).
- `outputs/disc_exact.json` — full output of the verifier (7 primes).
- `outputs/at_repro_q23.json` — q=23 standalone rerun of the 1100z kit
  verifier (with the vendored probe_t3proof.py), byte-identical to the
  published anchor_transfer.json q=23 entry; recorded here as the
  reproducibility certificate of addendum 2 at the largest prime.

## T1c (proved; notes §3)

For every odd prime q, every asymmetric row a and every pair
P != tau_{rho a} (equivalently sP != tau_a): pair P is secant-type on
row rho a and

    c_P(rho a) = ext_{sP}(a) + h   (mod ncls)

where c_P(rho a) is the secant (E-)class of pair P on row rho a and
ext_{sP}(a) the exterior class of pair sP on row a.

Proof skeleton (all steps proved, published):
(1) (-1)^h = -chi(-1) [K3177 h-parity + Euler];
(2) t_P(c+h) = -t_P(c) [K3177 NEG-class];
(3) t_{rho a} = -t_a [K3177 NEG-row];
(4) PN [K3174]: Delta_c = gamma_q eta^c (t - t_P(c)), zeros exactly at
    tangent classes; PN-eps chi-form with chi(gamma_q) = -chi(-2);
(5) exteriority of e = ext_{sP}(a) pins chi(t_a - t_P(e));
(6) chi(Delta_{e+h}(rho a)) = -chi(-1)(-1)^h = +1 -> secant;
(7) pair(e+h) = s(pair(e)) = P [K3177 NEG-pair];
(8) the partner class d-(e+h) is exterior (uses K3099 MU t_P(d-c)=t_P(c)
    and K3177 d-odd), so P is secant-type with unique secant class e+h.

Corollaries: EPS-XOR closed form xi(P) = [(P+h) mod ncls <
(d-P-h) mod ncls] is proved (the 1100z §6.1 derivation had T1c as its
only unproved hypothesis); sec-type closure (a,sP) sec-type implies
(rho a, P) sec-type.

## Disc law status correction

The 1100z kit listed "disc law gamma_q = -chi(-2): verified, not
proved" as residual #2. This was stale: K3174 (Theorem PN, published
0540z the same day, before the 1100z session) proves the exact identity
with the constant pinned (gamma_q = -2/(eta*delta^2)), and PN-eps gives
chi(gamma_q) = -chi(-2). The model-convention identity
Delta_c = -2*eta^c*(t_a+t(c))/Dg2^2 is PN verbatim under the published
tau_K = g2^h (tau_K^2 = eta, delta = Dg2/tau_K) and the 0830z
t-convention bridge. This kit adds a value-level all-orbit
cross-check in the kdet chart (q = 5..23) plus the T0 row identity.

Per repo policy the 1100z primary records (README/claims of that kit)
are NOT rewritten; the status corrections live in K3181 (updated this
session) and in this kit's notes §5. A one-line pointer addendum was
appended to the 1100z README.

## Reproduce

```
python3 scripts/verify_disc_exact.py 5 7 11 13 17 19 23 --json outputs/disc_exact.json
```

Dependencies: oddq_norm_model.py / oddq_norm_model_fast.py /
oddq_census_q19.py (cprime-core kit) and probe_t3proof.py (vendored in
the 1100z anchor-transfer kit) on the path; see
MANIFEST-dependencies.txt. Verification is an independent
cross-check, not part of any proof.
