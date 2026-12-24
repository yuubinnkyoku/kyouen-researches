# 2026-12-24 0630z — pencil–trace bridge extended to ALL non-spread lines (K3173 scope update)

## Claim

The 0600z bridge theorem (K3173) holds for EVERY non-spread line of the
odd-q norm model, not only the asymmetric M-pair a_-rep lines:

- **BRIDGE-ALL**: 2·N(g_{c+h})·Δ_c = (t−t_P(c))·det(g_{c+h},g_c)² for
  every non-spread line (m-normalized basis) and every class c; XLAM,
  DISC, CHI verbatim.
- **Tangency (pencil side, all lines)**: class c tangent ⟺ Δ_c = 0 ⟺
  t = t_P(c).
- **T1–T4 (twin-type corollaries)**: twin-type lines (t ∉ {t_P} ⟺
  χ(t²−N(m²)) = +1) have no tangent class and Δ_c ≠ 0 for all c; the
  degenerate class c₀ = class(Nu) then always has β_{c₀} ≠ 0, so the
  degenerate-tangent case is asym-only; χ(t−t_P(c₀)) = χ(2)(−1)^{c₀+h}
  is class-only and c₀ ↦ χ is a function on ALL non-spread lines; the
  per-class profile of any non-spread line is t-determined.

No new algebra: the 0600z derivation uses only LIN (class-only) and
K3109 Lemma (D) (equivalent to K3071 Lem 2.2/(2.3), valid for every
non-spread line), plus the m-normalization (available on every
non-spread line). The 0600z kit's asym-only verification scope was a
coverage limitation, not a proof restriction.

## Verification

Extended verifier (three line loops: asym a_-orbits, twin a_-orbits,
all remaining orbits = the b_ partner orbits of the M-pairs), covering
ALL 2q non-spread line orbits per q (the 2 spread orbits are skipped,
m = 0). ALL PASS for q ∈ {5,7,11,13,17,19,23,29,31,37}: 384 orbits,
9812 per-class row checks, 5108 LIN checks, 0 fails. Degenerate-tangent
rows: 45 (17 asym a_ + 28 partner), all asym-type, consistent with T2.
c₀ ↦ χ: singleton fibers for every q. TWIN-COMP: {t_P} ((q+1)/2
values) ⊔ {twin t-values} ((q−1)/2) = GF(q) re-verified.

Structural cross-checks (K3071's statements, re-verified with this
kit's own t implementation, q ≤ 23): t(a_) = t(b_) for every M-pair;
exactly 2 non-spread orbits per t-value, forming the M-pair.

## Disposition

K3173 updated in place (scope: 非対称M-対rep線 → 全非拡散線; twin
corollaries T1–T4 added; evidence extended). New kit
research/experiments/oddq-pencil-trace-bridge-all-0630z-20261224/
(notes, extended verifier, outputs, MANIFEST). Log:
research/log/log-2026-12-24-oddq-pencil-trace-bridge-all-0630z.md.
