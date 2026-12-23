# OpenCode brief: W(E6)-set separation census — theory, literature, critique (2026-12-24)

You are a research subagent (`muse-ember-1.1-free`). Repo READ-ONLY.
Repo root: `C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches`
Experiment dir: `...\research\experiments\w3q-sixer-stabilizer-20261218`
Output dir (write ONLY here): `C:\Users\yuubi\zeta_round4\`

## HARD CONSTRAINTS

- Do NOT modify/create/delete anything in the repo; no git mutations.
- Write ONLY under `C:\Users\yuubi\zeta_round4\`: `muse_round4_answer.md` (+scratch).

## New round-4 result to review: separation-power census of natural W(E6)-sets

Files: `we6_set_census.py`, `output/we6_set_census.json`.
We enumerated W(E6) and computed cycle types on 10 natural finite W(E6)-sets:
27 lines, 36 double sixes, 45 tritangent planes, 72 sixers, 135 intersecting pairs,
216 skew pairs, 351 all pairs, 135 line-in-plane flags, 432 sixer-line flags,
432 double-six-line flags.

Findings:
- distinct cycle-type counts across the 25 classes: lines 20; double sixes 24;
  tritangents 24; sixers 25; intersecting pairs 23; skew pairs 23; all pairs 20;
  line-in-plane flags 23; sixer-line flags 20; DS-line flags 20.
- ONLY 72 sixers separates all 25 classes (among these 10 sets); 24 of 45 pairs of
  sets separate all 25.
- W-equivariant isomorphisms:
  * 135 line-in-plane flags <-> 135 intersecting pairs: (line l in plane P={l,m,n})
    maps to pair {m,n}. (Same permutation character: 1+6+2*20+24+64.)
  * 432 sixer-line incidences <-> 432 double-six-line incidences:
    (sixer S, line l) maps to (unique double six containing S, l).
  * 351 all pairs = disjoint union of 135 intersecting + 216 skew pairs.
- permutation characters (row indices 0-based of our character table):
  pi_int135 = 1 + 6(3) + 2*20(11) + 24(13) + 64(20)
  pi_skew216 = 1 + 6(3) + 15(8) + 2*20(11) + 30(15) + 60(17) + 64(20)
  pi_pairs351 = 2*1 + 2*6(3) + 15(8) + 4*20(11) + 24(13) + 30(15) + 60(17) + 2*64(20)
  pi_flags135 = same as pi_int135
  pi_sixerline432 = pi_dsline432 = 1 + 2*6(3) + 15(6) + 15(8) + 3*20(11) + 2*30(15) + 60(17) + 2*64(20) + 81(23)
- finite-scheme zeta Z_S(T)=prod_m (1-T^m)^(-c_m) for each set/class.

## Tasks

1. **Verify/identify our decompositions against known W(E6)=U4(2).2 permutation
   characters** if literature/web is accessible (ATLAS, Frame 1951, GAP CTblLib,
   papers on line-pair/tritangent incidence). In particular: are pi_135 and pi_216
   known (e.g. actions on ordered/unordered pairs, flags, cosets of maximal
   subgroups)? Check the index/degree list of U4(2).2 maximal subgroups (27,36,40,45)
   and whether 135=3*45, 216 etc. have natural interpretations.
2. **Check the isomorphisms**: flags135 ≅ intersecting pairs (via pair of the other
   two lines); sixer-line 432 ≅ double-six-line 432; any other natural equivalences
   among these 10 sets? (e.g. is 351 pairs related to 135+216; are 27 lines related
   to something; does 36 DS = ±root pairs; 72 sixers = signed roots — from K3064.)
3. **Interpret the separation-power result**: why does only the 72-sixer (signed
   root) set separate all 25 classes among these natural sets? What does it mean
   that many larger sets (135,216,351,432) are coarser? Any literature on
   "conjugacy classes determined by cycle structure on a G-set" or "separation
   power of permutation representations"? Is this related to Gassmann equivalence?
   Any theorem about which W(E6) sets class-separate? Critique our "single
   separating set" claim (check if 72 roots also separates - it equals sixers; and
   any other of our 10 sets maybe with cycle types we miscomputed).
4. **F4/G2 numbers** (from K3066; muse previous round computed): F4 25 classes,
   charpoly 17, signed rootct 18, line rootct 12; G2 6/5/5/5. Are these literature-
   consistent (Carter / Frame)? Any correction?
5. **Critique**: check our script/JSON (read `we6_set_census.py`) for errors,
   overclaims, or missing natural sets/conventions. Suggest 2–4 follow-up ideas
   (ranked), e.g. zeta relations from isomorphisms, separation in other Weyl
   groups, odd-q direct verification, Gassmann-equivalent permutation reps.

## Deliverable

`C:\Users\yuubi\zeta_round4\muse_round4_answer.md` with sections: literature,
isomorphisms, separation interpretation, F4/G2, critique, follow-ups. State model
name at top; mark [verified]/[unverified]; be concise and critical.
