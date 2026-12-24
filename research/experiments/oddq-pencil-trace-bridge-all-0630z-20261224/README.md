# oddq-pencil-trace-bridge-all-0630z-20261224

Pencil–trace bridge, ALL non-spread lines (0630z fastlane, 2026-12-24).
Extends the 0600z bridge kit (K3173) from the asymmetric M-pair a_-rep
lines to every non-spread line orbit of the geometry, and records the
twin-type corollaries.

## Claim verified

For every odd prime q and every NON-SPREAD line l = <u0, v2> in its
m-normalized basis (m(u0,v2) = tau*tau_K; deck Nu, n, Nv; t = deck
t-value; t_P(c) = pair t-value; h = (q+1)/2; det in the basis (1, g2)):

  BRIDGE-ALL  2 * N(g_{c+h}) * Delta_c = (t - t_P(c)) * det(g_{c+h},g_c)^2
              for all classes c (Delta_c = K3171 pencil discriminant),
              and XLAM / DISC / CHI verbatim;
  TANGENCY    class c tangent to l  <=>  Delta_c = 0  <=>  t = t_P(c)
              (pencil-side form of K3071 Lem 2.2, all non-spread lines);
  T1..T4      twin-type lines (t not in {t_P}, chi(t^2 - N(m^2)) = +1)
              have no tangent class and Delta_c != 0 for all c; the
              degenerate class c0 = class(Nu) then always has
              beta_{c0} != 0, so the degenerate-tangent case is
              asym-only; chi(t - t_P(c0)) = chi(2)(-1)^{c0+h} is
              class-only for every non-spread line with n not in
              GF(q)*g_{c0}, and c0 -> chi is a function on ALL
              non-spread lines; the per-class profile (secant/tangent/
              empty) of any non-spread line is t-determined.

Proof: no new algebra — the 0600z derivation uses only LIN (class-only)
and K3109 Lemma (D) (proved for every non-spread line), plus the
m-normalization (available for every non-spread line). Universal
derivations in notes/notes-0630z.md; independent numerical cross-check
by scripts/verify_bridge.py.

## Result

ALL PASS for q in {5,7,11,13,17,19,23,29,31,37}; coverage = ALL 2q
non-spread line orbits per q (asym a_ + twin a_ + partner b_ orbits;
the 2 spread orbits per q are skipped, m = 0): 384 orbits, 9812
per-class row checks, 5108 LIN checks, 0 fails. Degenerate-tangent rows:
45, all asym-type (17 on asym a_-orbits + 28 on partner orbits).
c0 -> chi map: singleton fibers for every q. (outputs/verify_bridge.json)

## Files

- scripts/verify_bridge.py — the extended verifier (three line loops:
  asym / twin / all remaining orbits; supersedes the 0600z version).
- outputs/verify_bridge.json — merged results for all 10 q.
- notes/notes-0630z.md — universal derivations (BRIDGE-ALL scope
  argument, tangency corollary, T1–T4, verification plan, structural
  cross-checks, leads).
- MANIFEST-sha256 — sha256 of every file in this kit.

Model dependencies (NOT duplicated here, same convention as the 0600z
kit): scripts/oddq_norm_model.py, scripts/oddq_norm_model_fast.py,
scripts/oddq_census_q19.py are required by verify_bridge.py (sys.path
'scripts'). Copy them byte-exact from
research/experiments/oddq-tangent-closure-2350z-20261223/scripts/
(sha256 in the 0600z kit README):

    64eddc8fc5349d0095c08b99f6929964e987aa6200c229b59f81750c5d8daf6e  oddq_norm_model.py
    e9e760d770f615df221e88d9716b9485766f5154825a9181fcb259834d363a65  oddq_norm_model_fast.py
    d66a81456d1e54675c239972a9255cdc946d55e0f6c0f66fe90e9c0c263b6e61  oddq_census_q19.py

## Reproduction

    cp research/experiments/oddq-tangent-closure-2350z-20261223/scripts/oddq_norm_model*.py \
       research/experiments/oddq-tangent-closure-2350z-20261223/scripts/oddq_census_q19.py \
       research/experiments/oddq-pencil-trace-bridge-all-0630z-20261224/scripts/
    cd research/experiments/oddq-pencil-trace-bridge-all-0630z-20261224
    python3 scripts/verify_bridge.py 5 7 11 13 17 19 23   # ~22 s
    python3 scripts/verify_bridge.py 29                   # ~84 s
    python3 scripts/verify_bridge.py 31                   # ~2 min
    python3 scripts/verify_bridge.py 37                   # ~4.5 min

Each run prints one JSON line per q and merges into
outputs/verify_bridge.json (entries are replaced per q, so the file
always reflects the latest run per q). The script is self-contained
apart from the three model dependency scripts.

Note: a nohup/background run does NOT survive between tool calls in
this sandbox (the q = 37 background attempt was killed with its parent
shell; re-run in the foreground, ~268 s). Relevant for the planned
q = 41 split run.
