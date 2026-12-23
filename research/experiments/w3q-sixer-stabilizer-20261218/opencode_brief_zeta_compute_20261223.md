# OpenCode brief: independent zeta-function / Weil-polynomial computation (2026-12-23)

You are a research subagent for a mathematics project. Work independently, verify everything,
and report exact numbers. Repo root (absolute):
`C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches`
Experiment directory (absolute):
`C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches\research\experiments\w3q-sixer-stabilizer-20261218`
Run Python from the repo root with `uv run --locked python <script>` (no sympy; use pure Python).

## Hard constraints

- Treat all existing files as READ-ONLY. Create ONLY these new files (all inside the experiment dir):
  - `zeta_weil_independent_ds.py` (your standalone script)
  - `output/zeta_weil_independent_ds.json` (machine-readable results)
  - `output/opencode_zeta_ds_answer.md` (your concise report)
  - optionally `output/zeta_weil_independent_ds.log` (run log)
- Do NOT edit `run.py`, `test_sixer.py`, K items, logs, or any other existing file.
- Do NOT run git add / commit / push / reset / checkout.
- Do NOT delete anything.
- Report honestly; if a check fails, say so and investigate.

## Background (established results you can use)

We study smooth cubic surfaces over finite fields, and the 25 conjugacy classes C1..C25 of
W(E6) (the Weyl group; |W(E6)| = 51840).

For a smooth cubic surface X over F_q (q = 2^d in our tower), its Frobenius acts on the
27 lines via g in W(E6); the class of g is the "Frobenius class" of X. The reflection
representation is 6-dimensional; let `chi6(C)` be its character value at class C.
Known: `t(C) := 1 + chi6(C)` and

    #X(F_q) = q^2 + 1 + q * t(C).

In the data files below, `trace` is this t(C) (NOT chi6), and for each of the 36 F2-isomorphism
orbits the trace at F_{2^d} is t_d = 1 + chi6(class(g^d)).

The zeta function is expected to be

    Z_X(T) = 1 / ((1 - T) (1 - q^2 T) P_X(T)),    P_X(T) = det(1 - q T g | Pic(X)),

where Pic(X) has rank 7: K (canonical class, fixed by g, eigenvalue 1) plus E6 = K^perp
(rank 6, g acts there by the reflection representation). Define the normalized degree-7
integer polynomial

    L_C(u) = (1 - u) * det(1 - u g | E6) = (1 - u) * u^6 * chi_C(1/u),

where chi_C(x) = det(x - g | E6) = x^6 + c1 x^5 + ... + c6 is the characteristic polynomial
of g on E6. Then P_X(T) = L_C(qT), L_C(0) = 1, and all roots of L_C are roots of unity.

## Data files (all in output/)

1. `w_e6_character_table.json`: `labels` = ["C1",..,"C25"]; `character_values` = 25 rows
   (irreducibles) x 25 columns; `degrees`. The reflection representation is the degree-6 row
   satisfying chi(C) = trace(C) - 1 for all C (identify it by checking; do not assume a row index).
2. `field_spectrum.json`: `per_class` = 25 entries with `short_label`, `order` (element order),
   `trace` (= t(C)), `cycle_type_27`, `sixers_fixed`, and `t_prefix` (t_1..t_4), etc.
3. `class_power_map.json`: `power` has keys "1".."6"; `power[k][C]` = class of g^k.
   (Only k=1..6 are stored. For larger d you can use the established fact that
   class(g^d) depends on gcd(d, n) where n = element order of C; build maps for the
   needed divisors via composition of the stored maps. Verify that class(g^d) equals the
   class labels stored in the field data.)
4. `f2_isomorphism_classes.json`: `orbits` = 36 entries: `rep` (integer id), `class` (F2
   Frobenius class), `rep_coefficients` (20 bits), `aut_order`, `size`.
5. `f4_base_change_geometry.json`: `rows` 36; keys include `rep`, `class_f2`,
   `square_class_f4`, `n_points_f4`, `n_lines_f4`.
6. For every q = 8, 16, 32, ..., 2^64 there is `f{q}_base_change_geometry.json` (63 files for
   q=4..2^64; row count 36 each). `rows` have `rep`, `class_f2`, a class key `class_f{q}`,
   `n_points_f{q}`, `n_lines_f{q}` (and sometimes a t key). Handle key names dynamically
   (scan prefixes). Some files may use `q_to` etc.; just read `rows`.
7. `gcd_missing_types.json`: `fields` = 5 entries for d = 72,90,120,180,360; each has
   `degree`, `q`, `rows` with `rep`, `class_f2`, `class_target`, `n_points`, `n_lines`, `t`.
8. q=2 per-rep data: class from `f2_isomorphism_classes.json`; t_1 from `field_spectrum.json`
   per_class `trace`; predicted n_points at q=2 = 5 + 2*t_1 (or read `f2_class_keys.txt`,
   whose columns are t_1..t_4 and class). Check it matches whatever q=2 point-count data exists.
9. `tower_summary.json`: has per-field `n_27_line_orbits`, `t_values`, etc. (useful for the
   line/order cross-check).

Tower fields: q = 2^d for d = 1..64. The 5 extra fields d = 72,90,120,180,360 complete the
24 gcd(d,360) types. So expect to check d in {1..64, 72, 90, 120, 180, 360} = 69 fields x 36 rows.

## Required computations (independent, from the raw tower numbers where possible)

A. For each of the 25 classes C, compute chi_C(x), L_C(u), and its factorization into
   cyclotomic polynomials (pure Python polynomial arithmetic; generate Phi_n via
   x^n-1 = prod_{d|n} Phi_d). `det(g|E6)` = constant term c6 of chi_C. Check:
   - chi_C has integer coefficients, degree 6, and is a product of cyclotomic polynomials;
   - L_C has integer coefficients, degree 7, L_C(0)=1, and equals (1-u)*u^6*chi_C(1/u);
   - self-reciprocity: L_C(u) = -det(g)*u^7*L_C(1/u) (verify all coefficients);
   - all 25 L_C are pairwise distinct (report number of distinct ones).
   Report for each class: chi coeffs, L coeffs, cyclotomic profile [[d,m_d],...], det(g), order.

B. From the tower point counts ALONE: for each of the 36 reps, take t_1..t_6 derived from
   n_points at q=2,4,8,16,32,64 (t_d = (N_d - q^2 - 1)/q, exact integer), recover the degree-6
   characteristic polynomial by Newton's identities (p_k = t_k - 1), and compare with the
   character-theory chi_C from part A. Report mismatches. Also report the minimal k such that
   (t_1,...,t_k) separates the 25 classes (and separately the 18 classes represented at F2).
   Which two classes collide for the smallest non-separating k?

C. Verify the zeta prediction for ALL fields and all 36 reps:
   for each d in {1..64,72,90,120,180,360}, compute t_d from the class of g^d (via the
   character table) and compare q^2+1+q*t_d with the stored n_points; count exact matches and
   mismatches. Also compute L_C from the charpoly and verify that the zeta function
   Z=1/((1-T)(1-q^2T)L_C(qT)) reproduces the same point counts (e.g. via its first 7
   coefficients / Newton). Report n_fields_checked and n_rows_checked.

D. Isospectrality on the 36 F2 forms: group the 36 reps by L_C (equivalently zeta function).
   Report the group-size distribution (multiplicity histogram), the number of groups, and the
   explicit groups (lists of rep ids). Compare with the known q=2 twist-count distribution
   {1:7,2:8,3:1,4:1,6:1} (forms per Frobenius class) if you know it; report whether they agree.
   Also compute the "cyclotomic order" of each class = lcm of d with m_d>0; verify it equals
   the element order in field_spectrum, and verify it predicts `n_27_line_orbits` in
   `tower_summary.json` (a rep has all 27 lines over F_{2^d} iff order(g) | d).

E. Extra (nice to have): count, for each q in {2,3,4,5,7,8,16,32,64}, using `field_spectrum`
   P_C(q) and class sizes, the number of F_q-forms per zeta type
   `|PGL4(F_q)| * |C| * P_C(q) / 51840`; check integrality and the q=2 agreement with the
   isospectral group sizes. (If too much, skip and say so.)

## Output JSON (suggested keys)

`class_results` (per class: chi, L, cyclotomic, det, order, distinct_id), `n_distinct_L`,
`tower_verification` (n_fields, n_rows, mismatches), `point_count_reconstruction`
(mismatches, min_k_25, min_k_18, colliding_pair), `isospectral_groups`,
`multiplicity_histogram`, `order_n27_check`, `checks` (dict of booleans), `notes`.

## Final answer file

`output/opencode_zeta_ds_answer.md`: concise report (English or Japanese), list the table of
25 cyclotomic profiles, the isospectral multiplicity histogram, exact counts of checks and
mismatches, notable findings, and limitations. Mention explicitly that you are an opencode
subagent (model deepseek-v4.1-flash-free) and whether you found anything surprising or wrong.
