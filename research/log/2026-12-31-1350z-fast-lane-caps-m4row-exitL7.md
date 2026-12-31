# Fast lane session log: 2026-12-31 1350Z — caps m=4 L(7)=(7,1) third-integer quadratic exit EXITL7-Q (K8301 publication, continuation of 1100z session)

- Session: 1100z fast-lane continuation (compaction handoff). Prior state: K8300 published (b2dfc5ec), K8301 declared (b33dff97), verifier pending.
- Repo state at publication: re-fetched before push; HEAD b33dff97 (own declaration), no intervening fast-lane commits; long-term lane (8db604bd, 3b23bab4 battery takeovers) unrelated. K8301 numbering confirmed free.

## What was done

1. **Verifier completed and run**: verify_exitL7_quadratic.py (557 lines, stdlib-only, fail-closed, @gate G1..G6). Three fix iterations during bring-up:
   - G3 cascade corroboration initially scanned t ∈ [4, 400) — e(24) = 397 exceeded the cap; replaced with a priori scan bound 2v²+60 (independent of the claimed formula), asserting the crossing lands well inside.
   - G4 spot-identity assertion had a typo (3v² instead of 2v² in 3e = 2v²+2v+c_r); fixed (verifier-side, not theorem-side).
   - **G5 exposed a real defect in the declaration's lemma R7**: the declaration (b33dff97) states H(t) = 2t⁷−6t⁶−(t+1)(t+2)⁶ ≥ 0 for t ≥ 20 (per-term nb=20). Numerically H(20) = −204,977,984 < 0, H(21) = −169,209,202 < 0, H(22) = −86,932,096 < 0; dominance first holds at t = 23. The chain uses base t=25 and steps t ≥ 25 ≥ 23 only, so EXITL7-Q is unaffected, but the lemma threshold is corrected to t ≥ 23 in the kit (G5 explicitly asserts H(20..22) < 0 and nb=23).
   - **Bound method soundness fix**: the per-term bound (|lead|xⁿ > |cⱼ|xʲ per term, independently) is unsound in general — H at t=20 satisfies every per-term condition yet is negative. Replaced throughout with the K8300-style dominance-sum bound (|lead|xⁿ > Σⱼ|cⱼ|xʲ; once it holds at N it persists since each ratio |cⱼ|xʲ/(|lead|xⁿ) is non-increasing in x). Measured nbs: d_k ≤ 12 (k=0..7), E'/F' ≤ 31, per-v tails ≤ 71, H = 23. All lemma conclusions (d_k > 0 ∀v ≥ 9; E'/F' signs ∀m ≥ m₀; Num negative tails; chain) verified as grid [threshold, nb) + dominance tail — universal.
2. **Final run: ALL GATES PASS**, 42,330 checks, 1.53 s (G1 4,032 / G2 855 / G3 6,096 / G4 18,936 / G5 10,037 / G6 2,374). Output exitL7_verification.json.
3. **Publication** (this commit): research/experiments/caps-m4row-exitL7-20261231/ (README.md, scripts/verify_exitL7_quadratic.py, output/exitL7_verification.json, MANIFEST.sha256) + knowledge item K8301-caps-m4-exitl7-quadratic.md (kind: proposition, status: proved) + this log. Main direct, single commit, fetch-back byte-exact check performed.

## Result (Theorem EXITL7-Q, universal)

L(7)=(7,1): below ⟺ 4 ≤ t ≤ e(v), e(v) = floor((2v²+2v+21)/3) − δ(v), δ = 2 (v∈{2,3}) / 1 (v∈{4,5,6,8,9}) / 0 (v=7, v ≥ 10). Exit column 9,13,19,26,34,44,54,66 → (2/3)v². First third-integer quadratic exit; earliest δ=0 stabilization in the m=4 family (universal from v=10, exact per residue class).

## Structure note (observation grade, outside the theorem)

Main-balance rule 5th instance: (3,4) 3v, (2,5) 3v+1, (3,5) 6v², (2,6) (3/2)v², L(7) (2/3)v². New family conjecture: exit order of L(a)=(a,1), a ≥ 6 is v^{a−5} (2−1−1 cancellation drops the t^{a+1} lead to degree 4 in v while the t^a lead stays at v^{a−1}) — explains K8292's sweep cap at L(8)+.

## Corrections vs declaration (recorded here and in the kit README)

- R7 step threshold: t ≥ 20 (declared) → t ≥ 23 (correct; H(20..22) < 0). Theorem unaffected (chain steps at t ≥ 25).
- Bound nbs: declared per-term values (9, 24, 69, H=20) → sound dominance-sum values (≤12, ≤31, ≤71, H=23). All conclusions unchanged.

## Next candidates (fast lane resume)

1. L(8)=(8,1) exit via Pascal form (predicted cubic by the v^{a−5} rule; Δ⁹ cascade, t⁹/t⁸ cancellation structure) — primary next target.
2. K8287 residual task ① (candidate-set sufficiency, d=2 side parts now complete through K8301): declaration recommended.
3. L(6) δ=13 stabilization (K8300 residual) and below-set single-interval universalization.

check.py / build.py not run (PC unreachable this session).