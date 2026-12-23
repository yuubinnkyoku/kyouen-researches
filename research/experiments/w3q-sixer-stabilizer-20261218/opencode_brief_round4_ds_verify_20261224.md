# OpenCode brief: independent verification of the W(E6)-set census and F4/G2 (2026-12-24)

You are a research subagent (`deepseek-v4.1-flash-free`). Repo is READ-ONLY for you.
Repo root: `C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches`
Experiment dir: `...\research\experiments\w3q-sixer-stabilizer-20261218`
Your output dir (write ONLY here): `C:\Users\yuubi\zeta_round4\`
Run Python from the experiment dir: `uv run --locked python <script>`.

## HARD CONSTRAINTS

- Do NOT modify/create/delete anything inside the repo; no git mutations.
- Write only under `C:\Users\yuubi\zeta_round4\`:
  `round4_independent_ds.py`, `round4_independent_ds.json`, `round4_ds_answer.md`,
  optional logs.

## Task A (primary): verify `we6_set_census.py` / `output/we6_set_census.json`

Natural finite W(E6)-sets attached to a smooth cubic surface:
- 27 lines; 45 tritangent planes (3 pairwise intersecting lines; h-li-lj);
- 72 sixers (6 pairwise skew lines);
- 36 double sixes: partner pairs of sixers {S,T} where each line of S meets exactly
  5 lines of T (cross-meet profile (5^6));
- 135 intersecting pairs of lines; 216 skew pairs; 351 all unordered pairs;
- 135 line-in-plane flags (line contained in a tritangent plane);
- 432 sixer-line incidences ((sixer, line in it));
- 432 double-six-line incidences ((double six, line in it)).

We enumerated W(E6) (51840), took one representative per class (keyed by
(order, trace, 27-line cycle type)), computed cycle types on all 10 sets and:
- distinct cycle-type counts across 25 classes:
  lines 20; DS 24; tri 24; sixers 72 25; int135 23; skew216 23; pairs351 20;
  flags135 23; sixerline432 20; dsline432 20.
- collisions:
  lines27: [C10,C12,C23],[C11,C9],[C17,C3],[C19,C5]
  ds36: [C18,C5]; tri45: [C18,C19]
  int135: [C10,C12],[C11,C9]; skew216: same
  pairs351: same as lines27; flags135: same as int135
  sixerline432 & dsline432: same as lines27
- only `sixers72` separates all 25 classes (single-set); 24 of the 45 pairs of sets
  separate all 25.
- permutation character decompositions (row indices 0-based of character table):
  pi27 = 1+6(3)+20(11)
  pi36 = 1+15(8)+20(11)
  pi45 = 1+20(11)+24(13)
  pi72 = 1+6(3)+15(8)+20(11)+30(15)
  pi_int135 = 1+6(3)+2*20(11)+24(13)+64(20)
  pi_skew216 = 1+6(3)+15(8)+2*20(11)+30(15)+60(17)+64(20)
  pi_pairs351 = 2*1+2*6(3)+15(8)+4*20(11)+24(13)+30(15)+60(17)+2*64(20)
  pi_flags135 = same as pi_int135
  pi_sixerline432 = pi_dsline432 = 1+2*6(3)+15(6)+15(8)+3*20(11)+2*30(15)+60(17)+2*64(20)+81(23)
- W-equivariant isomorphisms (checked on generators):
  flags135 ↔ int135 via (line l in plane P={l,m,n}) -> pair {m,n};
  sixerline432 ↔ dsline432 via (sixer S, line l) -> (unique DS containing S, l);
  pairs351 = disjoint union of int135 and skew216 (cycle types).
- finite-scheme zeta Z_S(T)=prod_m(1-T^m)^(-c_m); zeta strings stored for 6 new sets.

Independently recompute ALL of this (you may use e6.py / sixer_fixed_counts.py /
tritangent_fixed_counts.py definitions; write your own action/cycle/decomposition code).
Report confirm/refute for: distinct counts, collision lists, decompositions & row
indices, single/pair separation (24 pairs), isomorphism checks, union relation.
Compare your JSON with ours; report any discrepancy.

## Task B (secondary): independently verify F4 and G2 signed/line root cycle types

Our K3066 (based on muse's computation; lead has not re-run) claims:
- W(F4): order 1152, 25 classes, 48 roots. Reflection charpoly: 17 distinct types
  (collision sizes [2x8]); signed root cycle type: 18 distinct ([2x7]); root-line
  cycle type: 12 distinct. signed refines charpoly (strict), does not separate all 25.
- W(G2) (dihedral order 12, 12 roots, 6 classes): charpoly 5, signed rootct 5,
  line rootct 5; two reflection classes collide in both (charpoly (x-1)(x+1),
  signed type 2^5 1^2).
If feasible, independently construct W(F4) (e.g. B4 signed perms + reflection in
(1/2,1/2,1/2,1/2), exact rational arithmetic) and W(G2) and verify these numbers.
If not feasible in time, say so explicitly.

## Deliverable

`C:\Users\yuubi\zeta_round4\round4_ds_answer.md` with exact numbers, confirm/refute,
discrepancies; JSON with your tables. State model name at top.
