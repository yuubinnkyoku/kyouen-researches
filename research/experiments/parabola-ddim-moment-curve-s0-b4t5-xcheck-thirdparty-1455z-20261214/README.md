# Third-party independent xcheck: the five B4T template universal proof kits (1455z, 2026-12-14)

Kit: `parabola-ddim-moment-curve-s0-b4t5-xcheck-thirdparty-1455z-20261214`
Verifier: `scripts/xcheck_b4t5.py` — prints `XCHECKB4T5_OK checks=3822562`;
two runs byte-identical on stdout, stderr and the JSON log; runtime ~8 s.

## Verdict

**XCHECK PASS** for all five kits, with one transport FINDING (detected,
disclosed, and repaired by a separate repin commit BEFORE this kit was
published, so the published X0 pass reflects the repaired MANIFEST):

| kit | K item | verdict |
|---|---|---|
| `parabola-ddim-moment-curve-s0-l3-b4t-universal-1240z-20261214` | K2334 | PASS (all layers) |
| `parabola-ddim-moment-curve-s0-l3-b4t30-universal-1303z-20261214` | K2335 | PASS (all layers; MANIFEST dependency pin typo repaired) |
| `parabola-ddim-moment-curve-s0-l3-b4t18-universal-1315z-20261214` | K2336 | PASS (all layers) |
| `parabola-ddim-moment-curve-s0-l3-b4t15-universal-1400z-20261214` | K2337 | PASS (all layers) |
| `parabola-ddim-moment-curve-s0-l3-b4t12-universal-1430z-20261214` | K2338 | PASS (all layers) |

## FINDING (transport, doc-level, repaired)

The b4t30 kit's `MANIFEST-sha256` dependency pin for
`../parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214/scripts/pair_push_family.py`
had a 1-hex-char typo: pin `...e47c6c2588...` vs the actual published
blob `...e47d6c2588...` (63/64 chars match, diff at hex index 45,
`c` vs `d`). The published blob itself is correct and identical to the
canonical 0930z pin carried by the other four kits; the verifier
imports the blob by PATH, so no verifier run was affected. Precedent:
the C15 finding (n11 cohort C audit, 1-char pin typo, repin repair).
Repaired in a separate commit that repins the line to the actual blob
hash. No other pin mismatch exists across the five kits (39 pins
re-verified: kit files + dependency blobs).

## Independence

The census protocol — `W(m) = ((0, m-1), (m+1, 4m))`, block-exchange
push `(i,j)` (`x = w[i][0] -> x-1` paired with `y = w[j][1] -> y+1`,
skip `x == y` or `x == y+2`, adjacent-block merge), per-step
`inc = 2(y-x)+2`, cap `20m`, `norm` = sum of squares of block elements
— is re-implemented in this kit from the published README propositions
alone. Nothing is imported from the 0930z blobs, the five kit
verifiers, or any published census code; the published closed forms
(F, inc, cap algebra, immortality condition, death_m, footprint) are
transcribed from the five kit READMEs and checked against the
independent replay / algebra / census.

## Check layers

* **X0 transport.** All 39 MANIFEST-sha256 pins of the five kits
  re-verified against the fetched blobs (both published column orders
  parsed). Result: 39/39 OK after the b4t30 repin.
* **X1 independent replay grid.** 55,302 replay points (every
  census-domain parameter pair, `m0 <= 110`, at `m in {m0..m0+3, 140,
  200}`): grammar completes with no skipped push; final state ==
  published `F(b,d,m)`; total inc == published inc closed form;
  `norm(F) - norm(W(m)) == total` (independent norm); every per-step
  inc >= 4 (observed minima: b4t 6, b4t30 6, b4t18 8, b4t15 6,
  b4t12 8). 0 mismatches.
* **X2 independent census biconditional.** Own BFS from `W(m)` at
  cap `20m` for `m in {12, 17, 23, 30, 45, 65, 90, 110}` (163-500
  census states per m): the state-function property
  (`BFS cumulative inc == norm(state) - norm(W)`) holds on EVERY
  census state (2,306 states total); and 20,137 template-x-pair-x-m
  biconditional points: grammar state in `census(20m)` <=> `inc <= 20m`,
  with BFS inc == grammar total whenever visible. 0 mismatches.
* **X3 algebra.** (a) `inc == norm(F) - norm(W)` as an exact
  multivariate POLYNOMIAL IDENTITY in `(b, d, m)` (own dense
  polynomial ring over Fractions, carried at 6x scale), per template.
  (b) `20m - inc ==` the published cap form, as an identity, per
  template (all three published cap patterns: factored, semi-factored,
  unfactored). (c) Immortality: the published condition (b+d<=8 /
  2b+d<=7 / b+d<=8 / 3b+e<=6 / b+2d<=7) <=> the independent linear
  criterion (`inc <= 20m` for all `m >= m0`), for every census-domain
  pair; immortal pairs direct-checked on `m in [m0, m0+40]`.
  (d) Death law: for every census-domain windowed pair (8,560 pairs),
  the published `death_m = floor(num/den) + 1` == the first `m` with
  `inc > 20m` found by independent search. One-point windows
  independently re-derived and matching the published singletons
  exactly: b4t `(1,15)@36`, `(4,10)@29`; b4t18 `(8,2)@15`, `(6,5)@16`;
  b4t15 `(1,10)@32`, `(2,6)@27`, `(3,2)@22`; b4t30 and b4t12: none
  (b4t12's four singletons are off-lattice, handled in X4).
* **X4 footprint tie-in with the published b4-log.json (1145z).**
  For each template, the b4-log groups whose collapsed push sequence
  equals the template's grammar are exactly the published footprint:
  b4t 69 (67 rays + 2 singletons), b4t30 30 (all rays), b4t18 20
  (18 + 2), b4t15 18 (15 + 3), b4t12 16 (12 on-lattice + 4
  off-lattice singletons). Every on-lattice group: `mlo == m0` (the
  census edge law), `mhi ==` predicted (immortal -> 110, windowed ->
  death-1 capped at 110), ray inc coefficients == closed form, ray
  contiguity `n == mhi-mlo+1`, and EVERY member state replay-verified
  against the group's published affine schema at every member m
  (2,246 member replays). Singleton groups (no schema in the log):
  replay + independent-census membership at the single m. Off-lattice
  b4t12 singletons: replay with the published counts, inc == published
  raw value, independent-census membership. Cumulative bookkeeping
  independently reproduced: on-lattice rays 67+30+18+15+12 = **142
  of the 226 clean rays**, immortal 28+9+12+3+5 = **57 of the 83
  immortal rays** (K2331 step 10's counts).

## Published-verifier re-runs (recorded outside the script)

Each of the five kit verifiers was re-run twice in the upgraded
sandbox before this xcheck: stdout, stderr and the JSON log all
byte-identical between the two runs AND byte-identical to the
published `output/` blobs (b4t 11,489 checks; b4t30; b4t18 11,162;
b4t15 3,617; b4t12 7,175 — all `*PROOF_OK`). This confirms
determinism and transport integrity of the published verifiers; the
independent layers above confirm the propositions themselves.

## DOC-NOTEs (disclosure only; published blobs untouched)

1. The b4t verifier's `part_R3` docstring says "68 canon groups:
   67 rays + 1 singleton" but the enforced check (and the kit README,
   K2334, and the b4-log tie-in) is 69 groups (67 rays + 2
   singletons). Stale docstring; the machine check is correct.
2. The five kits publish two different MANIFEST column orders
   (`hash path` for b4t18/b4t15/b4t12, `path hash` for b4t/b4t30).
   Both are parsed by this xcheck; a single convention would reduce
   parser-variant surface (cf. the n11 audit's VARIANT-F lesson).

## Epistemic state

This kit is a third-party verification of published universal
propositions (K2334-K2338, all `status: proved` by their own
symbolic proof machines). The independent checks here (replay, census
BFS, polynomial identities, death-law search, footprint tie-in) all
agree with the published claims; the published single-step symbolic
lemma machines (corner oracle, MP rings) were NOT re-implemented
here — their conclusions enter this xcheck only through the
concrete consequences listed above. The 11x11 empty board remains
UNKNOWN; verdicts unconsumed; check.py/build.py not run (no repo
checkout; fast-lane convention, disclosed). The remaining 84/226
clean rays and 26/83 immortal rays stay with the template-grind
sessions.

## Reproduce

```sh
cd research/experiments/parabola-ddim-moment-curve-s0-b4t5-xcheck-thirdparty-1455z-20261214
python3 scripts/xcheck_b4t5.py   # ~8 s; prints XCHECKB4T5_OK
```

Dependencies (published, pinned in MANIFEST-sha256): the five B4T
kits and the 1145z b4-residual kit (b4-log.json), all on main.
