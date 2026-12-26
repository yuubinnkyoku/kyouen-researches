# Round 9 AI scouting: anchored 2-cover solution manifold

Task-38. No tracked edits/commits. This file and all raw artifacts are new scratch only.

## Runs
- Prompt: `prompt.txt`, 390 words, sent on stdin.
- Known-good argv: `opencode run --standalone --auto -m <model> --format json`.
- First parallel attempt failed in ~19 s for both models with `Transport: ETIMEDOUT: Unable to connect`; logs kept in `attempt1_transport_fail/`. A minimal Muse retry succeeded, so both full calls were rerun in parallel.
- Muse (`opencode/muse-ember-1.1-free#max`): exit 0, wall 107.30 s. Raw: `raw_muse.stdout.jsonl`, `raw_muse.stderr.txt`, `raw_muse.meta.json`; extracted text: `muse.answer.md` (3249 chars).
- DeepSeek plain (`opencode/deepseek-v4.1-flash-free`): exit 0, wall 146.187 s. Raw: `raw_deepseek.stdout.jsonl`, `raw_deepseek.stderr.txt`, `raw_deepseek.meta.json`; extracted text: `deepseek.answer.md` (2545 chars).

## Ideas returned (model claims unverified)
Muse ranked: (1) freeze one instant `D_R`, solve for a disjoint 2-cover on the other 300 lines, optionally forbidding `A` to get an anchored split m4; (2) random signed-weight exact optimization over the 352-line residual fiber, screen by intersection-graph spectrum/canonical form vs `H_A,H_B,Y0`; (3) compute an inclusion-minimal t2 infeasibility core, compare the 8-regular bipartite intersection graph of trade sides for t1/t2, then sample other partial-spread partitions of `supp(t1)` and rerun the fast oracle; (4) choose opposite-orientation covers `D_R,D_A` of minimum overlap, then complete their union to m4 by adding lines matching the shared-point deficits.

DeepSeek ranked: (1) lazy automorphism cuts in the t1 anchored fiber; (2) fixed-`D_R` disjoint partner / decomposed anchored m4; (3) minimum-overlap opposite-orientation pair + exact repair to m4; (4) obstruction-profile t2 by minimal core and free-line intersection histogram, plus LP/span tests, then steer new trades through t1's passing tests.

## Scout assessment and honest odds
1. **Strongest cheap idea: obstruction-profile and t1/t2 distinction** (DeepSeek 4 + Muse 3). For each trade compute `n_k = #{free lines L: |L intersect supp(t)|=k}`; any anchored residual needs 76 lines with intersection sizes summing to 192, so `sum 76 smallest <= 192 <= sum 76 largest`. Also compare canonical bipartite intersection graphs (`24+24`, 8-regular, 192 edges), LP/fractional feasibility, and deletion-filtered minimal cores (about 400 re-solves at 0.15 s). This costs seconds-minutes and can explain t2 immediately. Same-support trade regeneration is concrete but may yield none. Odds of clean distinction high (~65%); odds of a genuinely new anchored-feasible trade ~10-15%.
2. **Most novel m4 route: opposite-orientation minimum-overlap completion** (both models independently). Minimize `|D_R intersect D_A|`; if overlap incidence is `S`, add lines covering each point `|S|`-many times, outside the union. Correct counting: output has `200-mu` existing plus `mu` added lines. First stage cheap; exact completion may be hard. Honest odds of a new m4 in a few hours: ~5-10%.
3. **Random/extremal fiber sampling with graph-canonical screening** (Muse 2). Sound certificate: a 2-cover's intersection graph on its 100 lines is 7-regular, 400 edges; every point is intersection of its two lines, so trivial graph automorphism implies trivial Sp stabilizer. Likely most optima remain `H_A`; odds of new profile/asymmetric ~5-10% in 1-3 h.
4. **Fixed-`D_R` partner** (Muse 1, DeepSeek 2): one-off feasibility test is cheap, but prior orbit evidence says all sampled `D_R` are transports of known pseudo-involution covers; partner existence is orbit-invariant, so testing 20-100 covers from the same orbit is redundant. Odds for disjoint partner likely <2%, lower for anchored split m4.

**Correction to DeepSeek 1:** a cut `x != g x` on the residual vector is invalid unless `g` preserves the anchored trade sides. Use full `y in {0,1}^400` with `y_R=1, y_A=0` and cuts `y != g y`. Even then cuts only eliminate symmetries found; enumerating the stabilizer in Sp(4,7) (order 276,595,200) is nontrivial, so the claimed 0.30 hit probability is far too high. No new result claimed; no smaller-trade idea beyond steering was returned.
