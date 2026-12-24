# oddq-class-pencil-0500z-20261224

Class-pencil structure theorem kit (0500z fastlane session, 2026-12-24).

## Claim verified

For every odd prime q and every asymmetric rep line of the odd-q norm
model (S0–S7 below); universal derivations in notes/notes-0500z.md,
independent numerical cross-check by scripts/verify_struct.py.

  S0  {t_P} = {t in GF(q) : chi(t^2 - N(m^2)) = -1}
  S1  class-c points of the line = roots of
      det(Nu,g_c) r^2 + det(n,g_c) r + det(Nv,g_c) = 0
      (direct root checks; degenerate linear case at c = class(Nu))
  S2  y1 y2 = (A^2+BC)/alpha^2,  y1+y2 = -(C beta + 2A alpha)/alpha^2
  S3  {y1,y2} = {[C e - det(W,g)]/(2 alpha^2), [-C e - det(W,g)]/(2 alpha^2)}
  S4  Delta_c = kappa_j det(g_i1,g_c) det(g_i2,g_c) for ALL classes c
  S5  tangent classes from deck: C!=0: {class(W±2sNu)}={i1,i2};
      C==0: {class(Nu), class(l^2 Nu - 4 Nv)} = {i1,i2}
  S6  tangent halfbits = chi(y(i)) (model nmat cross-check)
  S7  u_P = chi(y(i1) y(i2))

## Result

ALL PASS for q in {5,7,11,13,17,19,23,29,31,37}; 1176 secant-class
checks; 0 fails. Degenerate (alpha=0) cases: exactly one per row,
always at c = class(Nu), as predicted by notes §2.
(outputs/verify_struct.json)

## Files

- scripts/verify_struct.py — the S0–S7 verifier (this session).
- outputs/verify_struct.json — merged results for all 10 q.
- notes/notes-0500z.md — universal derivations (P0–P6), the form
  identity (F) proof, degenerate cases, U1 leads.
- MANIFEST-sha256 — sha256 of every file in this kit.

Model dependencies (NOT duplicated here, following the 0300z kit
convention): scripts/oddq_norm_model.py,
scripts/oddq_norm_model_fast.py, scripts/oddq_census_q19.py are
required by verify_struct.py (sys.path 'scripts'). Copy them from
research/experiments/oddq-tangent-closure-2350z-20261223/scripts/
(byte-exact; sha256):

    64eddc8fc5349d0095c08b99f6929964e987aa6200c229b59f81750c5d8daf6e  oddq_norm_model.py
    e9e760d770f615df221e88d9716b9485766f5154825a9181fcb259834d363a65  oddq_norm_model_fast.py
    d66a81456d1e54675c239972a9255cdc946d55e0f6c0f66fe90e9c0c263b6e61  oddq_census_q19.py

## Reproduction

    cp research/experiments/oddq-tangent-closure-2350z-20261223/scripts/oddq_norm_model*.py \
       research/experiments/oddq-tangent-closure-2350z-20261223/scripts/oddq_census_q19.py \
       research/experiments/oddq-class-pencil-0500z-20261224/scripts/
    cd research/experiments/oddq-class-pencil-0500z-20261224
    python3 scripts/verify_struct.py 5 7 11 13     # ~4 min
    python3 scripts/verify_struct.py 17 19         # ~5 min
    python3 scripts/verify_struct.py 23            # ~2-4 min each
    python3 scripts/verify_struct.py 29
    python3 scripts/verify_struct.py 31
    python3 scripts/verify_struct.py 37            # near 300 s

Each run prints one JSON line per q (also collected in
outputs/verify_struct.json). The script is self-contained apart from
the three model dependency scripts.