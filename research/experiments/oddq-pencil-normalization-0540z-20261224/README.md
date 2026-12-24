# oddq-pencil-normalization-0540z-20261224

Pencil normalization theorem (PN) kit (0540z fastlane session,
2026-12-24). Closes 0500z residuals 1 (chi(Delta_c) normalization)
and 5 (deck -> t closed form candidate).

## Claim verified

Theorem PN (universal; proof in notes/notes-0540z.md of this kit):
for every odd prime q, every non-spread line l = <u0, v2>
(m(u0,v2) = tau*tau_K) of the odd-q norm model and every class
c in Z_{q+1} (rep g_c = g2^c):

    Delta_c = gamma_q * eta^c * ( t(l) - t_P(c) )

with q-only constants (line- and class-independent)

    eta    = N(g2) = g2^(q+1)  (generator of GF(q)*),
    delta  = (g2 - g2^sigma)/tau_K  in GF(q)*,
    gamma_q = -2/(eta * delta^2)  in GF(q)*,

where Delta_c = beta_c^2 - 4 alpha_c gamma_c is the class-pencil
discriminant (K3171 (P1)/(P4)), t(l) = Tr(n n^sigma - 4 Nu Nv^sigma)/2
the line t-value and t_P(c) = Tr(m^2 zeta^c)/2 the pair t-value.
Key lemma (Lemma TP): Tr(z/(g tau_K)) = -(delta/N(g)) det(z,g) for
all z in K, g in K*; the trace form with rep g2^(c+h) is
-(delta/eta^c) P_c(r,s), so trace-form disc = (delta/eta^c)^2 Delta_c
and the (D) identity (K3109/2350z) finishes the proof.

Corollaries (all universal, same notes):
  PN-eps   profile_l(c) - 1 = chi(gamma_q)(-1)^c chi(t - t_P(c))
           (independent re-derivation of 2100z Lemma R's
           eps_i = chi(2)(-1)^(i+h); known result, new route)
  PN-TDF   kappa_j det(g_i1,g_c) det(g_i2,g_c)
             = gamma_q eta^c (t(l) - t_P(c))  for all c
  PN-recon t_P(c) = t(l) - Delta_c/(gamma_q eta^c) for every
           non-spread l (each line's pencil reproduces the global
           pair t-value table)
  PN-deck  t(l) from deck data alone:
           C != 0: t(l) = Tr(m^2 zeta^class(W -+ 2s Nu))/2
                   (W = C n + 2A Nu, s = sqrt(A^2+BC));
           C == 0: t(l) = t_P(class(Nu))
                   = t_P(class(lambda^2 Nu - 4 Nv))
           (composition of proved results K3109 + K3171 (P5),
           recorded with an independent numerical check B7)

## Result

ALL PASS for q in {5,7,11,13,17,19,23,29,31,37,41}; checks B0-B8
per q, per non-spread line orbit, per class; 0 fails
(outputs/verify_pn.json). B0 constants, B1 Lemma TP at form level,
B2 disc proportionality, B3 (D) re-check, B4 (PN) at ALL classes,
B5 profile formula in t-terms, B6 (TDF) incl. twin lines, B7 (DECK),
B8 (RECON) per line.

The 0500z residual 4 (q = 41 numerical cross-check of the class
pencil) is closed in the same session by running the 0500z kit's
verify_struct.py at q = 41 (outputs/verify_struct_q41.json); the
proofs being universal, this extends evidence only.

## Files

- scripts/verify_pn.py — the B0-B8 verifier (this session).
- outputs/verify_pn.json — merged results for all 11 q.
- outputs/verify_struct_q41.json — 0500z kit verify_struct.py
  (S0-S7) at q = 41, ALL PASS (residual 4 closure).
- notes/notes-0540z.md — universal derivations: Lemma TP,
  Theorem PN, corollaries PN-eps/TDF/recon/deck, the raw-vs-reduced
  class-rep convention note (§2a), U1 leads.
- MANIFEST-sha256 — sha256 of every file in this kit.

Model dependencies (NOT duplicated here, following the 0500z kit
convention): scripts/oddq_norm_model.py,
scripts/oddq_norm_model_fast.py, scripts/oddq_census_q19.py are
required by verify_pn.py (sys.path 'scripts'). Copy them from
research/experiments/oddq-tangent-closure-2350z-20261223/scripts/
(byte-exact; sha256):

    64eddc8fc5349d0095c08b99f6929964e987aa6200c229b59f81750c5d8daf6e  oddq_norm_model.py
    e9e760d770f615df221e88d9716b9485766f5154825a9181fcb259834d363a65  oddq_norm_model_fast.py
    d66a81456d1e54675c239972a9255cdc946d55e0f6c0f66fe90e9c0c263b6e61  oddq_census_q19.py

## Reproduction

    cp research/experiments/oddq-tangent-closure-2350z-20261223/scripts/oddq_norm_model*.py \
       research/experiments/oddq-tangent-closure-2350z-20261223/scripts/oddq_census_q19.py \
       research/experiments/oddq-pencil-normalization-0540z-20261224/scripts/
    cd research/experiments/oddq-pencil-normalization-0540z-20261224
    python3 scripts/verify_pn.py 5 7 11 13 17 19    # ~25 s
    python3 scripts/verify_pn.py 23 29 31           # ~2 min
    python3 scripts/verify_pn.py 37                 # ~4.5 min
    python3 scripts/verify_pn.py 41                # ~8-10 min

Each run prints one line per q (also collected in
outputs/verify_pn.json via PN_OUT or the default path). The q = 41
pencil cross-check uses the 0500z kit's verify_struct.py:

    cd research/experiments/oddq-class-pencil-0500z-20261224
    python3 scripts/verify_struct.py 41            # ~8-10 min

The scripts are self-contained apart from the three model
dependency scripts.
