# Addendum — q = 121, 125, 128, 169 (2026-11-29)

Same-session extension of the parent kit (one directory up) to four more
prime powers, with the same machinery and the same verification protocol.
Bounds (all new for the repo; exact minima open):

| space | lower | upper | notes |
|---|---|---|---|
| AG(2,121) | 18 | 34 | 34-cap doubly verified, 122/122 dirs |
| PG(2,121) | 18 | 34 | D2/D4 transfer |
| AG(2,125) | 18 | 36 | 36-cap doubly verified, 126/126 dirs |
| PG(2,125) | 18 | 36 | D2/D4 transfer |
| AG(2,128) | 18 | 32 | 32-cap doubly verified; covers only 31/129 dirs |
| PG(2,128) | 18 | 38 | the 32/37-caps do NOT cover all directions; the 38-cap does (129/129) |
| AG(2,169) | 20 | 43 | 43-cap doubly verified, 170/170 dirs |
| PG(2,169) | 20 | 43 | D2/D4 transfer |

Lower bounds: field-free K1410 lemmas A/C, first-admissible-k = 18/18/18/20
(out/lemma_bounds_earlystop.json, early-stopping variant of the published
table script — verdict logic verbatim, only the loop stops at the first
admissible k because the full table is O(q³) at these q).

Fields (machine-verified irreducible on every run, gfcap selftest):
GF(121) = F11[t]/(t²+1) (`1,0,1`), GF(125) = F5[t]/(t³+t+1) (`1,1,0,1`),
GF(128) = F2[t]/(t⁷+t+1) (`1,1,0,0,0,0,0,1`), GF(169) = F13[t]/(t²+2)
(`2,0,1`, −2 = 11 non-residue mod 13).

Witnesses: greedy terminals (complete caps by construction), verified by both
implementations (C census + gf_verify.py; out/verify_witnesses.log,
5/5 cap+complete, direction coverage as listed).

Structural observation (finite, no claim): over GF(2⁷) the small complete
caps found (32, 32, 37) cover only 31–127 of 129 secant directions, while
odd-characteristic and e=1 witnesses at q=49..169 cover all directions at the
greedy minimum. Even-characteristic direction coverage of small caps is
markedly restricted; D2 needs an explicit all_dirs witness at q=128.

All runs are seeded and deterministic; the greedy logs in out/ are the raw
witness-source runs (q121/q125: 40 restarts seed 1; q128: 12 restarts seed 1
plus 40 restarts seed 2; q169: 12 restarts seed 1). 11×11 board: UNKNOWN,
verdict not consumed, bookkeeping only.
