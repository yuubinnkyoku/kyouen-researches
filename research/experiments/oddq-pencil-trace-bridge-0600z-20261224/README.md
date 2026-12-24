# oddq-pencil-trace-bridge-0600z-20261224

Pencil–trace bridge kit (0500z→0600z fastlane continuation, 2026-12-24).
Completes lead (a) of the 0500z class-pencil notes §8: the exact
normalization between the K3171 pencil discriminant and the K3109
t-value gap.

## Claim verified

For every odd prime q and every asymmetric M-pair rep line j (deck
Nu, n, Nv; t_j deck t-value; t_P(c) pair t-value; h = (q+1)/2;
classes g_c = g2^c; det in the GF(q)-basis (1, g2)):

  LIN    det(g_{c+h}, g_c) · Tr(a/g_{c+h}) = 2 · det(a, g_c)
         for all a ∈ K (universal, proved; kernels both GF(q)*g_c)
  BRIDGE 2 · N(g_{c+h}) · Δ_c = (t_j − t_P(c)) · det(g_{c+h}, g_c)²
         for all classes c, where Δ_c = det(n,g_c)² − 4 det(Nu,g_c)
         det(Nv,g_c) is the K3171 pencil discriminant
  CHI    χ(Δ_c) = χ(2) · (−1)^{c+h} · χ(t_j − t_P(c))
  K0     κ_j = det(n,g_{c₀})² / (det(g_{i₁},g_{c₀}) det(g_{i₂},g_{c₀}))
         at the degenerate class c₀ = class(Nu) (c₀ ∉ τ_j)
  DEG    t_j = t_P(class(Nu)) ⟺ det(n, g_{class(Nu)}) = 0 ⟺ the
         degenerate class is tangent at the ∞ point (c₀ ∈ τ_j);
         otherwise χ(t_j − t_P(c₀)) = χ(2)(−1)^{c₀+h} (class-only)

Proofs: LIN is proved directly (linearity + basis check, notes §1);
BRIDGE = LIN + K3109 Lemma (D) (2350z kit, proved); CHI adds
χ_q(N(x)) = χ_K(x); K0 and DEG are BRIDGE at c₀ combined with K3171
(P2)/(P4). Universal derivations in notes/notes-0600z.md; independent
numerical cross-check by scripts/verify_bridge.py.

## Result

ALL PASS for q ∈ {5,7,11,13,17,19,23,29,31,37}; 5108 LIN checks,
2554 per-class row checks; 0 fails. Degenerate-tangent rows: 17
(1,1,1,3,2,1,2,2,2,2 per q). (outputs/verify_bridge.json)

## Files

- scripts/verify_bridge.py — the LIN/BRIDGE/CHI/KAPPA/DEG verifier.
- outputs/verify_bridge.json — merged results for all 10 q.
- notes/notes-0600z.md — universal derivations (LIN, LAM, X1, BRIDGE,
  CHI-EXPLICIT, P4 pin-down, κ_j closed form, degenerate-tangent
  dichotomy), U1 leads, verification plan.
- MANIFEST-sha256 — sha256 of every file in this kit.

Model dependencies (NOT duplicated here, following the 0300z/0500z kit
convention): scripts/oddq_norm_model.py,
scripts/oddq_norm_model_fast.py, scripts/oddq_census_q19.py are
required by verify_bridge.py (sys.path 'scripts'). Copy them from
research/experiments/oddq-tangent-closure-2350z-20261223/scripts/
(byte-exact; sha256):

    64eddc8fc5349d0095c08b99f6929964e987aa6200c229b59f81750c5d8daf6e  oddq_norm_model.py
    e9e760d770f615df221e88d9716b9485766f5154825a9181fcb259834d363a65  oddq_norm_model_fast.py
    d66a81456d1e54675c239972a9255cdc946d55e0f6c0f66fe90e9c0c263b6e61  oddq_census_q19.py

## Reproduction

    cp research/experiments/oddq-tangent-closure-2350z-20261223/scripts/oddq_norm_model*.py \
       research/experiments/oddq-tangent-closure-2350z-20261223/scripts/oddq_census_q19.py \
       research/experiments/oddq-pencil-trace-bridge-0600z-20261224/scripts/
    cd research/experiments/oddq-pencil-trace-bridge-0600z-20261224
    python3 scripts/verify_bridge.py 5 7 11 13 17 19 23   # ~25 s
    python3 scripts/verify_bridge.py 29                   # ~85 s
    python3 scripts/verify_bridge.py 31                   # ~2 min
    python3 scripts/verify_bridge.py 37                   # ~4.3 min

Each run prints one JSON line per q and merges into
outputs/verify_bridge.json (entries are replaced per q, so the file
always reflects the latest run per q). The script is self-contained
apart from the three model dependency scripts.
