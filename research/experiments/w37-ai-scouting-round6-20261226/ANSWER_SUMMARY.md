# Round 6 AI scouting + bounded S0 repair pilot

All work is confined to new `scratch/opencode-round6-ai/`; no tracked edits, no commits.
Both model calls completed once each under the 240 s hard cap, with `--format json`, one text step, no tool calls.

## Calls

| key | model | variant note | wall | exit | raw stdout | extracted answer | step-finish tokens |
|---|---|---|---:|---:|---|---|---|
| deepseek | `opencode/deepseek-v4.1-flash-free` | plain, deliberately **not** `#max` (round5 `#max` burned 300 s, reasoning 32000/output0) | 183.094 s | 0 | 6455 B `deepseek.stdout.jsonl` | 5205 chars / 730 words `deepseek.answer.md` | input 10186, output 1451, reasoning 22020 |
| muse | `opencode/muse-ember-1.1-free#max` | same max variant as earlier rounds | 57.937 s | 0 | 6224 B `muse.stdout.jsonl` | 4914 chars / 640 words `muse.answer.md` | input 7701, output 1630, reasoning 12088 |

Both stderr files are empty. Prompt: `prompt.md`, 5422 chars / 793 words, SHA-256 `196d4e931a4fe19511ce01a490c71f3f433662f3b638e5db90c336c632b87d31`, identical for both calls.
Raw SHA-256: DeepSeek `ec896c6aa7d08374a46c50d9ffe00b8f66ed8011d3625dd3ecf27ddf9fdbefb7`; Muse `ef65176fe9dbd7d019cc5b365bdbd4e8ba59bff2231cbe2e0d92ad9bc1ea30af`.
Metadata in `deepseek.meta.json`, `muse.meta.json`; raw streams `*.stdout.jsonl`; raw stderr `*.stderr.txt`.
Harness: `run_opencode.py`, `extract_answer.py`.

## Model answers, ranked and assessed

### DeepSeek (plain free variant)

1. **Exact LNS repair from a valid overlap-5 Sp witness.** Destroy the five Y0-conflicting lines plus k other lines from Z0; freeze F=Z0\D; solve PB/SAT for R outside Y0∪F with point residuals 2−deg_F and |R|=|D|. Any solution is an explicit Y0-disjoint 2-cover. *Assessment:* concrete, unexecuted, distinct from round5's small random LNS around the overlap-2 LP support and heuristic hill-climb. Caveat: the overlap-5 seed is a symmetric H_B transport, and the claimed favorable basin is pure speculation; root separately reports no disjoint cover within edits<=75 of an overlap-3 witness.
2. **Anchored trades of sizes a=8..24.** For known 2-covers (H_A/H_B/Y0-type) or non-p5 m4 covers C, solve x on C, y outside C, sum x=sum y=a, pointwise incidence x=y; C'=(C\x)∪R; then test m4 splitting by s_L∈{±1}, sum_{L ni p}s_L=0. *Assessment:* genuinely open middle range (a<=7 UNSAT; explicit a=25 only closes p5); concrete PB/SAT, plausibly expensive (17 sizes x several covers), no existence evidence. Overlaps Muse rank4.
3. **Pack four pairwise disjoint spreads.** *Status: INVALID/dead.* No two disjoint spreads exist in W(3,7): all 1176 spreads pairwise share 1 or 8 lines (K1820; lead cites K1717/K1663 and exhaustive 1176-spread packing). Four pairwise disjoint 1-covers cannot exist. Drop.
4. **Two-colour joint local search for arbitrary disjoint (X,Y).** Keep |X|=|Y|=100, X∩Y=∅, anneal E=sum_p[(deg_X−2)^2+(deg_Y−2)^2]; E=0 gives two disjoint 2-covers/splittable m4; hybridise with exact k-line cluster repair. *Assessment:* cheap heuristic complement to round6 m4 local search, unexecuted as stated, broadest unconstrained target; no guarantee it avoids symmetric basins, initialization from overlaid covers must first be made disjoint.

### Muse

1. **Exact Hamming-ball repair of near-disjoint states S0 and Z5.** Binary removals/additions with sum a=sum r=t and load equations; S0 is the overlap-0 I=408 residual, Z5 a valid overlap-5 cover. Phase 2 (unrun) adds n0<=2295 as a sufficient slice for a non-known profile. *Assessment:* the S0 part was independently piloted here (below); it gives a real scoped lower bound and no candidate. Caveats: S0 (a non-cover) is not proven asymmetric; n0<=2295 is only a sufficient slice for a fourth profile, not necessary; Muse's "t<=16 minutes" cost guess is wrong here—t=8..16 are infeasible in ~0.13–0.15 s each. Root reports an improved overlap-3 witness with Hamming<=75 infeasible (external to this scout).
2. **Unseeded full-space CP-SAT excluding the three known profile tuples.** 400 binaries, 400 point equations, 68.6k pair ANDs, tuple exclusions. *Assessment:* unexecuted, heavy; a positive new tuple would be a fourth-profile certificate, but unseeded full-space CP-SAT previously stalled even with a 300-variable hinted fixed-Y0 model; likely timeout, not a near-term breakthrough.
3. **Direct coupled pair A,B with anti-catalogue Hamming>=25 constraints.** 800 binaries plus ~1443 distance constraints, case-split on ordered 2+2 subsets through a point. *Assessment:* unexecuted, very heavy (hours–days speculated); distance from known masks does not enforce trivial stabilizer as the Muse wording suggests, and the orbit-rep count is unverified. Lowest expected value of Muse's four.
4. **Y0-directed mid-size trades from p5 m4 covers.** Fix a p5 cover C (e.g. top overlap with Y0), seek A⊂C, R⊂C^c, |A|=|R|=a∈[8,24], pointwise equal incidence, maximize Y0-line gain sum_{Y0}(R−A); iterate gains toward Y0⊂C', testing splitting; any gain trade at a<25 must leave the p5 872 family because max p5 pair intersection is 175 (K3314/K3315). *Assessment:* attractive open-range exact search and genuinely targeted at exiting the symmetric p5 container; existence/cost speculative; root's earlier undirected fixed-side trade probes (30 s x3) were UNKNOWN only. Pairs naturally with DeepSeek rank2.

## Bounded S0 exact-repair pilot (this scout; CP-SAT, cross-checked HiGHS)

- Seed S0: `research/experiments/w37-local-2covers-round5-20261226/near_disjoint_I408.json`, 100 distinct lines outside Y0, loads {1:8,2:384,3:8}, I=408; it is **not** a cover.
- Geometry observation: all 8 deficit points lie on Y0 line 103; all 8 excess points lie on Y0 line 117. Every usable removal/addition line meets at most one deficit and at most one excess point, giving the elementary bound t>=8.
- Model: `rem_L` on S0, `add_L` on lines outside S0∪Y0, sum rem=sum add=t, and for each point p: load_S0(p) − sum_{L∋p} rem_L + sum_{L∋p} add_L = 2. Here **t = removals = additions**; total symmetric-difference/Hamming edits = 2t. Exact for Y0-disjoint 2-covers at distance t from S0. INFEASIBLE is an exact solver verdict for fixed t; UNKNOWN/timeout is not negative.
- **Result: t=8..40 all INFEASIBLE; t=41..80 all UNKNOWN at 4 s cap. No candidate. Proven one-sided lower bound t>=41, i.e. any Y0-disjoint 2-cover differs from S0 in at least 82 line additions/removals (Hamming distance >=82).** This is a local distance lower bound only, not non-existence.
- Details: t=8..20 INFEASIBLE in 0.13–0.25 s each (cap10 s); t=21..37 INFEASIBLE in 0.20–2.56 s each (cap3 s); t=38 retest INFEASIBLE 9.91 s, t=39/40 retests INFEASIBLE 5.15/6.73 s (cap15 s); t=41..80 UNKNOWN at ~4.0–4.4 s each.
- Independent SciPy/HiGHS MILP (`s0_repair_highs_check.py`): t=8 and t=20 INFEASIBLE (0.18/0.29 s); boundary retest t=35,36,37 INFEASIBLE (6.7/7.4/6.4 s), t=38,39,40 TIME_LIMIT at 8 s cap. No code claims DRAT formal certification.
- Files: `s0_repair_probe.py`, `s0_repair_highs_check.py`, `s0_repair_summary.json`, per-run JSON `s0_repair_probe.json` (t8..20), `s0_repair_probe_21plus.json` (t21..40 cap3), `s0_repair_probe_41plus.json` (t41..80 cap4), `s0_repair_probe_t38_retry.json`, `s0_repair_probe_t39_40_retry.json`, `s0_repair_highs_boundary.json`.

## Bottom line

- Do not spend compute on four disjoint spreads (DeepSeek rank3).
- The only new hard fact from this scouting task is the scoped S0 distance bound t>=41 (Hamming>=82); it confirms the overlap-0 residual is far from a disjoint 2-cover and closes Muse rank1 for S0 below t=41. For the overlap-5 route, root's edit<=75 negative is external.
- Remaining unexecuted ideas ranked by expected value/cost: (i) directed/anchored a=8..24 trades exiting p5 (Muse4/DeepSeek2); (ii) cheap joint two-colour local search plus exact cluster repair (DeepSeek4); (iii) bounded LNS around overlap-5 valid seeds (DeepSeek1), noting root's stronger overlap-3/overlap-5 negatives already narrow this; (iv) unseeded anti-profile CP-SAT and coupled-pair CP-SAT (Muse2/3) are heavy long shots and were not started.
