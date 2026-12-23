# OpenCode brief: independent check of W(E6) scheme zeta functions (2026-12-24)

You are a research subagent (mathematics). Independently recompute and verify the
results below. Repo root (read-only for you):
`C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches`
Experiment dir (read-only):
`C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches\research\experiments\w3q-sixer-stabilizer-20261218`
Your output directory (write ONLY here, outside the repo):
`C:\Users\yuubi\zeta_round2\`
Run python with `uv run --locked python <script>` from the repo root or experiment dir.
No network is needed.

## HARD CONSTRAINTS

- Do NOT modify, create, or delete anything inside the repo. Do NOT run git commands
  that change state. The repo is shared with other agents.
- Write ALL your files under `C:\Users\yuubi\zeta_round2\`:
  - `scheme_independent_ds.py` (standalone script)
  - `scheme_independent_ds.json` (machine-readable results)
  - `scheme_ds_answer.md` (concise report; state model name `deepseek-v4.1-flash-free`)
  - optional `scheme_independent_ds.log`
- Do not trust our output blindly: recompute from raw data.

## Background (established)

For a smooth cubic surface X/F_q with Frobenius class C = class(g) in W(E6) (|G|=51840),
the following finite W(E6)-sets are defined over F_q:

- 27 lines;
- 72 sixers (sets of 6 pairwise skew lines; stabiliser S6);
- 45 tritangent planes (sets of 3 pairwise intersecting lines).

For a finite scheme S with Frobenius cycles of lengths m (multiplicity c_m), its zeta
function is Z_{S,C}(T) = prod_m (1 - T^m)^(-c_m) = exp(sum_n #S(F_{q^n}) T^n / n),
and #S(F_{q^n}) = sum_{m | n} m c_m = fixed points of g^n on S = permutation character
value pi_S(g^n).

Known/expected permutation characters (our character table rows are zero-based in
`research/experiments/w3q-sixer-stabilizer-20261218/output/w_e6_character_table.json`:
row 1 = trivial degree 1, row 3 = reflection chi6, row 11 = chi20, row 13 = chi24,
row 8 = chi15', row 15 = chi30):
  pi_27 = 1 + chi6 + chi20                         (degree 27)
  pi_72 = 1 + chi6 + chi15' + chi20 + chi30        (degree 72)
  pi_45 = 1 + chi20 + chi24                        (degree 45)   <-- our new claim

Our computed results (to verify independently; they are in
`.../output/scheme_zeta_functions.json`):
- distinct cycle types across the 25 classes: 27 lines: 20; 72 sixers: 25 (ALL classes
  separated!); 45 tritangents: 24 (only collision C18/C19); combined: 25.
- 27-line collisions: [C10,C12,C23], [C11,C9], [C17,C3], [C19,C5].
- 45-plane collision: [C18,C19] (same 45-cycle type [4^10,2,1^3]).
- 45-plane character decomposition = 1 + chi20 + chi24.
- For all 25 classes and n=1..order, #S(F_{q^n}) from cycles equals pi_S(g^n).
- Fixed counts match stored `sixer_fixed_counts.json` / `tritangent_fixed_counts.json`.

## Required independent computations

1. Read the existing helper modules (read-only):
   `research/experiments/w3q-e6-trace-set-20261217/e6.py` (group enumeration on 27 lines:
   `e6.generators()`, `e6.enumerate_group`, `e6.TraceOracle`),
   `research/experiments/w3q-sixer-stabilizer-20261218/sixer_fixed_counts.py`
   (`sixers()`, `cycle_type()`), and `tritangent_fixed_counts.py` (`tritangent_planes()`).
   You may import them, but write your own cycle-type/character code.
2. Enumerate W(E6) (all 51840 elements). For each element compute:
   - its 27-line cycle type and trace t (TraceOracle);
   - its permutation on the 72 sixers (map each sixer set through the 27-line
     permutation), and its cycle type on 72;
   - its permutation on the 45 tritangent planes and its cycle type on 45.
   Aggregate by (27-cycle type, t) and assign to the 25 local class labels C1..C25
   (map by `field_spectrum.json` per_class: order, trace, cycle_type_27;
   order = lcm of 27-cycle lengths). Verify class sizes sum to 51840 and match
   `field_spectrum.json` size.
3. Independently compute the three permutation characters from your cycle types
   (fixed points of g = number of 1-cycles) and decompose each into the 25 irreducible
   characters of `w_e6_character_table.json`:
   m_i = (1/51840) sum_C |C| pi(C) chi_i(C).
   Verify integrality, degree sums 27/72/45, reconstruction, and report the exact
   row indices + degrees + multiplicities. In particular verify or refute:
   pi_45 = 1 + chi20 + chi24.
4. Verify the separation claims: number of distinct cycle types for 27 / 72 / 45 and
   the union; list all collisions; check whether the 27-line collisions are split by
   the 72-sixer and by the 45-tritangent cycle types individually.
5. Verify the zeta functions: for all 25 classes and all three schemes, check that
   Z_{S,C}(T)=prod_m(1-T^m)^(-c_m) reproduces #S(F_{q^n}) = sum_{m|n} m c_m for
   n=1..order, and that this equals the character value pi_S(g^n) (compute class(g^n)
   via gcd(n, order) and the class power map / or directly from group multiplication).
   Report the number of (class, n, scheme) checks and mismatches.
6. Compare your recomputed numbers with our `output/scheme_zeta_functions.json`
   (read it only after your own computation): report any discrepancy or confirm.

## Deliverable

`C:\Users\yuubi\zeta_round2\scheme_ds_answer.md`: summary with:
- confirmation/refutation of every numbered claim (with exact numbers),
- the 45-plane character decomposition with row indices/degrees,
- distinct-type counts and collision lists,
- any discrepancy vs our JSON,
- caveats (e.g. what is/isn't independently checked; time limit if any).
JSON: include all 25 rows (cycle types 27/72/45, orbit counts or at least cycle type),
decompositions, checks summary.

Be critical. If a number differs, say so explicitly. Do not pad; exactness matters.
