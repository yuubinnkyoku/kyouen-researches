# Round35 AI scouting (scratch, task-168)

Untracked scratch only (`scratch/` is git-ignored). No tracked edits, no commits, no mathematical search code was written or run here. The only computation was two model calls plus metadata extraction. The 18 pre-existing tracked `research/experiments/n11-*/output/costchild-verdict-*.csv` modifications were present at start and were not touched. Every new file is under `scratch/opencode-round35-ai/`.

## Transport and raw artifacts

`run_one.ps1` was copied verbatim from tracked `research/experiments/w37-ai-scouting-round17-20261226/run_one.ps1`; both are 4,118 bytes with SHA-256 `d7437fc0b7f0022bea8696b529fc7262d5b31ab8fba95337eede45a0b1f14d0c`. It runs `opencode run --standalone --auto -m <model> --format json`, sends the UTF-8 prompt on stdin, kills on the per-process timeout, and extracts only textual `text` events (never reasoning/tool data). Both known-good models were launched together in separate background processes at local `2026-12-28T01:15:00.2+09:00`, each tried once with timeout 240 s; neither timed out, so no retry was needed.

Prompt: `prompt.txt`, 2,647 Unicode characters / 2,658 UTF-8 bytes, 349 whitespace words, SHA-256 `0fb3d902b7a8c1b67b2e3c4e88eb9a0f4892264b4f97e58b399247dcd69ff830`. It carried the round34 facts supplied by lead (K3560, K3558, K3559), the active round35 lines, and requested ONLY <=350 words with exactly 4 ranked NEW, concrete, testable directions (object; first finite computation; certificate/decision; key pitfall; rough odds). It explicitly excluded dead routes, round33's proposals and ALL eight round34 proposals. Both answers obeyed the word limit and had exactly 4 items; each raw stream contained exactly `step_start`, one `text`, and `step_finish` events (no tool events).

| tag | model | timeout | outcome | wall | answer | raw stdout | stderr |
|---|---|---:|---|---:|---|---|---|
| `muse` | `opencode/muse-ember-1.1-free#max` | 240 s | exit 0, no timeout | **118.21 s** | `muse.answer.md`, 1,859 chars / 253 words (1,942 bytes) | `muse.raw.stdout.jsonl`, 2,970 bytes, 3 NDJSON lines, SHA-256 `3fe8d2fbc0ec485541868714544309139c329d70c726b189a910604f1d6e8951` | 0 bytes |
| `deepseek` | `opencode/deepseek-v4.1-flash-free` | 240 s | exit 0, no timeout | **170.73 s** | `deepseek.answer.md`, 1,876 chars / 254 words (1,891 bytes) | `deepseek.raw.stdout.jsonl`, 2,919 bytes, 3 NDJSON lines, SHA-256 `0c0d663313fd6e3ea473ab1f6e96036969a059a2f4cc03a657f6a4181614d9ff` | 0 bytes |

Metas `muse.meta.json` (SHA-256 `ec40bb250a76cd75e10708de84555ae5cb693a7352b67cb874e8bc1169b14ecb`) and `deepseek.meta.json` (`ed9d1094eb757c308bb85ae81dfd8b0dfb65231cb974ad0b355e69a25039dbf8`) record exact start/end, prompt hash, byte/line/word counts and `errors=[]`. Answer SHA-256: Muse `88dd86424cce36f92f600fd802435f78be072aa8381a5ffef6c7aa44ac776597`; DeepSeek `87bfbeac64f01027af2fd3b83622d63b10ffd8fe815c6fce792e9e53f31f0515`. Work/cache is confined to `work/`.

## What the models proposed (unverified model text)

### Muse, 253 words (`muse.answer.md`)

1. **PSp-invariant polynomials on the F7^35 fingerprint.** Compute low-degree (<=3) invariants on `F(C)=D·1_C`, affine hull of known values, pick `v` with invariant mismatch, then MQ in ~140 vars with `Dx=v`.
2. **H-invariant covers for involution/order-6/SL2(7)-type maximal subgroups.** Orbit-union ILP per class, check invariant mismatch.
3. **F2 syndrome quotient `ker_F2(N)/exchange span`.** MeatAxe, pick alien syndrome, exact solve `Nx≡2` plus syndrome.
4. **Quadric `Q'=0` in Plücker `P^4` of W-lines.** Impose `sum_{l∋p} Q'(l)^6=2` over F7, degree-6 Gröbner per chart.

### DeepSeek, 254 words (`deepseek.answer.md`)

1. **Mod-4 quadratic lift on binary kernel.** `K2=ker_F2(A)`; `q_j(x)=C(deg_j(x),2) mod2`; solve `q=1^400`, `wt(x)=100`.
2. **Split validated m4 covers.** Solve `A_C y=2` for 100-line halves of known 200-line load-4 covers; if `Y0⊂C`, complement is fixed-Y0 E0.
3. **Involution-quotient covers.** Whole-orbit variables under each involution class.
4. **Incidence-code automorphism enlargement.** Compute `Aut(ker_F2(A))`, `Aut(ker_F7(A))`; apply non-PSp elements to known covers.

## Scout assessment (lead-facing, not model claims)

No new cover, trade, certificate or theorem was produced by this scouting task. All percentages printed by the models are uncalibrated guesses; rankings and odds below are my calibrated estimates.

### Recommended order

1. **DeepSeek #1 — mod-4 quadratic reformulation of 2-cover on `K2`: genuinely new and exact, but not obviously easier than the original search.** For `x∈ker_F2(A)` every point degree is even, and `q_j(x)=e2(incident x)` equals 1 mod 2 exactly when `deg_j(x)≡2 mod4` (2 or 3 mod4 generally, but even here). If all 400 `q_j=1` and `wt(x)=100`, then every degree is at least 2 and their sum is 800, so every degree is exactly 2; conversely every 2-cover satisfies them. Thus this is an exact Boolean-quadratic model, not a relaxation. `K2` is already known to have dimension 175 (K3555 rank_F2 N=225). First computation: restrict the 400 quadratic forms to a basis of `K2`, compute polar ranks/dependencies and linear span, and check whether weight-100 and `q=1` admit a linearisation or small-rank decomposition; any solution is an immediately certified cover. Pitfall: `q_j` may have low rank but the global system is essentially the hard 2-cover problem in another encoding; the weight constraint is essential (`q=1` also allows degrees 6,10,...), and unrestricted linearisation of quadratic equations is only a relaxation. Odds of a bounded solve leading to a new cover: low, roughly 3–8%, below the model's ~20%; value as an exact new algebraic model: moderate-high.

2. **Muse #1 — low-degree PSp invariants on fingerprint space: fresh cheap algebraic orbit-separation probe, low payoff.** `F(C)∈F7^35` is the only new structural coordinate (K3560); unlike round34's flag frequencies, PSp-invariant polynomials are genuine orbit invariants. First finite computation is cheap and decisive as a screen: exact linear algebra for invariants of degree <=3 (on the dual quotient `E⊥/imN^T`; at most ~8,400 monomials), then compare invariant values on all known F-values. If only constants exist or known values already realize every low-degree invariant tuple, stop. Otherwise, for a target invariant value not attained on known values, solve the 400 Boolean quadratics `x_i^2=x_i` in the 140-dimensional affine space `Nx=2, Dx=v`; any Boolean solution is a cover with new invariant, hence outside the known orbit. Pitfalls: invariant ring may be constant in low degree (unipotent characteristic-7 module); `D` is only a linear projection, so the relaxation `F(x)=v` is necessary, not sufficient; a Gröbner-to-1 result excludes only that fiber, not the orbit; and nonconstant invariants do not by themselves prove a new orbit exists. Odds of a new cover: ~3–8%.

3. **Muse #4 — quadratic hypersurface section `Q'=0` of the Lagrangian Grassmannian: new explicit parameterisation, almost certainly too rigid.** W-lines are 400 F7-points of `LG(2,4)`, the hyperplane section of the Klein quadric in P^5, so a quadric `Q'` in P^4 has 15 coefficients (14 projective). `C(Q')={W-lines l: Q'(l)=0}`; over F7 `Q'(l)^6` is its 0/1 indicator, and loads 2 at all 400 points force total incidence 800 hence `|C(Q')|=100`, i.e. a 2-cover exactly when the 400 degree-6 equations in 14 variables hold. Nothing in round34 or earlier scouting proposed this section ansatz, so it is genuinely new; however 400 equations in 14 parameters is grossly overdetermined, `Q'=0` may contain degenerate extra components, and a degree-6 F7 Gröbner basis in 14 variables is not a cheap "per chart" computation as claimed. Only a bounded exact or special-symmetry screen is justified. Odds of a new cover: <2%; an exact infeasibility proof also unrealistic.

4. **DeepSeek #4 — code automorphisms: residual cheap probe only, with a soundness gap and an old precedent.** Computing `Aut(ker_F2(N))` and `Aut(ker_F7(N))` as line permutations is a concrete permutation-group computation, but round26 already ran a binary-code automorphism orbit census on the different [196,84] B-minus code, and the likely answer here is `PSp` (field automorphisms add nothing over prime F7). More importantly, as stated the route is unsound: a code automorphism preserves `ker N`, not the affine load condition. Over F2 `Ax=0` only means even degrees, so a weight-100 image of a cover need not be load2; over F7 `g(x)` need not satisfy `N g(x)=2*1`. Every image must be rechecked for integer loads, and only then orbit-tested. Low priority; odds of new cover <5%.

### Dead, duplicated, or old-ground proposals

- **Muse #2 (H-invariant covers) is dead and an old route.** Rounds14–16 already scanned non-diagonal, toral and non-toral subgroup orbit unions; K3431/K3435 exclude all non-pseudo prime-order symmetries, and K3446 proves every pseudo-involution-fixed cover lies in the known orbit. Any nontrivial H-invariant cover would contain a prime-order element and hence be pseudo-fixed or nonexistent. It also cannot target the asymmetric headline.
- **Muse #3 (F2 syndrome quotient) is trivially dead.** K3555 already proves the exchange vectors span the *full* F2 kernel of incidence N (rank175=kernel dimension175). The quotient `ker_F2(N)/exchange span` is zero-dimensional, so every cover has the same unique syndrome; there is no alien `s`.
- **DeepSeek #2 (split m4 covers) is old ground and likely already covered.** Rounds10–13 worked extensively on splitting m4 covers, containment splits and unsplit certificates; round16 tried flock-derived m4 and split tests, and round10 already identified `Y0∪X` splitting as the strongest fixed-Y0 target. A blanket re-solve of known m4 halves should not be funded without identifying a specific untested m4 outside the earlier unsplit censuses.
- **DeepSeek #3 (involution-quotient covers) is dead by the same symmetry census.** K3431 excluded the inner split reflection R; K3435 covers all remaining non-pseudo prime-order classes, including outer split/nonsplit involutions; pseudo-involution-fixed covers are exactly the known 10,080 (K3446). It is a repeat of rounds14–16.

## Bottom line

Both calls succeeded on their single attempts: Muse 118.21 s / 253 words, DeepSeek 170.73 s / 254 words, both timeout 240 s with exit 0 and empty stderr. Raw prompt, NDJSON, metas and extracted answers are saved here. Word/item/round34-repeat constraints were obeyed, but only three proposals are genuinely fresh and live: DeepSeek's exact mod-4 quadratic reformulation on `ker_F2(A)` (best new algebraic model, modest bounded odds), Muse's low-degree PSp invariants on the F7^35 fingerprint (cheapest new screen), and Muse's quadric-section ansatz (new but overdetermined). DeepSeek's code-automorphism probe is a tenuous variant with a load-preservation bug. The other four are dead or already worked. No new mathematical evidence or certificate beyond these model suggestions was produced.
