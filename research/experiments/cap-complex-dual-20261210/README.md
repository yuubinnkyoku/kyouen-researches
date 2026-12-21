# The other side of the incidence (round 64)

Rounds 50-63 all stood on one side of a generalized quadrangle: *points*, caps =
sets of pairwise non-collinear points, the cap complex `Delta`, the subcomplex
`M` the maximum caps generate. Every GQ has a dual, whose points are the lines
and whose collinearity is "meet in a point". A cap of the dual is a **partial
spread**; a maximum cap of the dual is a **spread**. Nothing in rounds 62-63's
machinery is point-specific -- a complex is a complex -- so the whole apparatus
transfers, and it lands on objects nobody in this repo has looked at:

    Sigma := the spread complex of a board = the cap complex of its dual
    P     := the partial-spread complex, the subcomplex the spreads generate

`Sigma` and `P` are the round-62 pair `(Delta, M)` of the dual board. The point
of the round is not that the transfer is possible (it is formal) but what comes
out: the two sides of a *single* quadrangle disagree about everything an
invariant could see, and the disagreement is large.

## The construction, and why it is right

The lines of a board are recovered from its point graph alone, without any
stored incidence data: in a GQ(s,t) every line is a maximal clique of size `s+1`
of the collinearity graph, and every `(s+1)`-clique is a line (three pairwise
collinear points lie on one line). So `lines_of` enumerates maximal cliques of
size `s+1` and asserts the GQ axioms back: every point on `t+1` lines, every
line of `s+1` points, `(t+1)(st+1)` lines in all. The dual board is then the
meet-graph of those lines, and its own parameters are asserted: `GQ(t,s)`, so
every point of the dual has degree `t(s+1)`.

Four independent calibrations, all external to this round:

1. **Spectra.** Three boards have known duals -- the doily is self-dual, and
   `H(3,4)`/`GQ(2,4)` are dual to each other (order `(4,2)` against `(2,4)`).
   Each measured spectrum must equal a spectrum round 62 computed on the other
   side. All three do, level by level.
2. **Homology.** The same three must reproduce round 62's Betti numbers of
   `Delta` and `M`, and round 62's *relative* homology. All do, including
   `H(3,4)`'s `(0,0,0,0,2183,24,1)`.
3. **Characters.** The same three must reproduce round 63's character norms
   (`GQ(2,4)`: 2 and 4; `H(3,4)`: 10 and 84). All do.
4. **Maximal caps.** The sizes and counts of the *maximal* caps of each dual are
   quoted in the corpus (K1832's maximal partial spreads of `W(3,3)`, K1882's
   two-sided table). All four reproduce, which is a check on the line graph and
   not on this round's code.

The measured trapping depth of `GQ(2,4)` -- 5, with 216 five-caps outside every
ovoid -- also agrees with K1890's independent count, and the doily's 20 with
round 62's relative group.

## The four duals

`alpha` is the spread size. A cap of the dual is *trapped* when no spread
contains it -- K1890's 捕捉, whose tau values 3/5/4/4/3 these reproduce on the
comparable boards -- and `tau` is the least size at which one is. `beta` is over `F_2`; `beta(P)` is the partial-spread complex.

| board | dual | n | alpha | tau | trapped by size | beta(Sigma) | beta(P) | beta(rel) |
|:--|:--|--:|--:|--:|:--|:--|:--|:--|
| doily | doily | 15 | 5 | 3 | (0,0,20,0,0) | (1,0,10,0,0) | (1,10,0,0,0) | (0,0,20,0,0) |
| H(3,4) | GQ(2,4) | 27 | 6 | 5 | (0,0,0,0,216,0) | (1,0,0,0,26,0) | (1,0,0,190,0,0) | (0,0,0,0,216,0) |
| GQ(2,4) | H(3,4) | 45 | 9 | 4 | (0,0,0,1080,11880,12960,4320,0,0) | (1,0,0,0,387,24,1,0,0) | (1,0,0,1796,0,0,0,0,0) | (0,0,0,0,2183,24,1,0,0) |
| W(3,3) | Q(4,3) | 40 | 10 | 4 | (0,0,0,2160,4752,3240,1080,135,0,0) | (1,0,0,0,282,0,0,0,0,0) | (1,0,30,45,0,0,0,0,0,0) | (0,0,0,30,327,0,0,0,0,0) |

Every Betti vector was computed twice, over `F_2` and over `F_3`, and the two
agree on all eight complexes. Agreement is evidence and not proof -- matching
ranks can hide torsion -- so the artifact records both rather than asserting
equality.

Three of these rows are calibrations. The fourth is new, and it is the reason
for the round.

## Q(4,3): the other quadrangle of order (3,3)

`W(3,q)` and `Q(4,q)` are dual for every `q`, and isomorphic only for even `q`.
At `q = 3` they are therefore two genuinely different quadrangles -- with the
*same* point count (40), the same strongly regular parameters
`(40,12,2,4)`, and the same collinearity group order (25,920). The cap
complexes are nevertheless different objects:

| | W(3,3) | Q(4,3) |
|:--|:--|:--|
| caps by size | 40, 540, 3240, 9450, 13824, 10080, 2880 | 40, 540, 3240, 9450, 13824, 10800, 5400, 1755, 360, 36 |
| `alpha` | 7 | 10 |
| maximal caps | `{4: 90, 7: 2880}` | `{5: 432, 8: 135, 10: 36}` |
| `beta` | `(1,0,0,89,1,0,1)` | `(1,0,0,0,282,0,0,0,0,0)` |

The two spectra agree exactly through size 5 and diverge from size 6. So the cap
complex is not a function of the strongly regular parameters: same vertex count,
same degree, same `lambda`, same `mu`, same group order, different geometry.
K1832 already proves non-isomorphism from the maximal sets alone; what is new
here is the full spectrum on the `Q(4,3)` side and the homology.

The homology is where the surprise is. On the `W(3,3)` point side the cap
complex has homology in three degrees, and all three modules are *trivial* of
dimension 1 (round 63). On the `Q(4,3)` side the spread complex has homology in
a single degree, `beta_4 = 282`, and the module is not trivial: its character has
norm 16 and trivial multiplicity 0. One side is three copies of the trivial
module; the other is a 282-dimensional module with no trivial constituent at
all, and nothing like irreducible: norm 16 is `sum m_i^2` over irreducible
multiplicities, so the module splits into several non-trivial pieces.

The partial-spread complex is sharper still. `Q(4,3)` has 36 spreads (K1820's
`q^2(q^2-1)/2`), they pairwise meet, and the complex they generate has
`beta_2 = 30`, `beta_3 = 45` with everything else zero.

## Theorem -- the two 30- and 45-dimensional classes are irreducible

Let `G` be the collineation group of order 25,920 acting on the partial-spread
complex `P` of `Q(4,3)`. Then `H_2(P; Q)` and `H_3(P; Q)` are irreducible,
non-isomorphic `G`-modules, of dimensions 30 and 45.

*Proof.* Round 63's signed trace formula gives the virtual character
`psi = psi_2 - psi_3` of `H_{>=1}(P; Q)`, where `psi_i` is the character of
`H_i(P; Q)`; all other `H_i` vanish, so `psi = psi_2 - psi_3` exactly. The
computation gives `psi(1) = -15 = 30 - 45` and `norm(psi) = <psi,psi> = 2`. Now

    <psi,psi> = <psi_2,psi_2> + <psi_3,psi_3> - 2<psi_2,psi_3>,

with `<psi_i,psi_i> >= 1` for a nonzero module and `<psi_2,psi_3> >= 0` because
both are characters with non-negative decompositions. A sum of a quantity
`>= 2` minus a quantity `>= 0` equals 2 only if both inequalities are equalities:
`<psi_i,psi_i> = 1` and `<psi_2,psi_3> = 0`. A character of norm 1 is a single
irreducible constituent (over `C`, with multiplicity 1 -- a `Q`-representation's
Galois-conjugate constituents have equal multiplicities, so norm 1 forbids any
conjugate pair), and orthogonality makes the two non-isomorphic. QED.

So the dual side produces, on a complex of 45,445 faces, two irreducible
representations of `PSp(4,3)` of dimensions 30 and 45 -- while the point side of
the very same quadrangle produces nothing but trivial modules.

## An observation: the subcomplex's homology does not survive

In all four boards, the inclusion `P -> Sigma` kills every class: `beta(P)` is
supported in degrees where `beta(Sigma)` vanishes, in each of the four rows
above. For `Q(4,3)` this is starkest -- `30 + 45` dimensions of `P`-homology map
to zero in `Sigma`, whose only homology is in degree 4. For the doily `P`'s
10-dimensional `H_1` dies the same way. A subcomplex normally *retains* some of
its homology; here none of it is retained, on four boards out of four. I have no
proof, and the statement is recorded as an observation, not a theorem.

## Gates

`dual.analyse` asserts, per board: the three calibration spectra; `alpha`
measured and not assumed; `GQ(t,s)` parameters of the dual; every generator a
collineation of the dual graph and the generators' closure equal to the whole
stored group; the maximal-cap census against the corpus; the exhaustion flag of
the maximum-cap enumerator; `psi(1) = sum_i (-1)^i beta_i`; `|psi(g)| <= sum_i
beta_i`; `psi` constant on conjugacy classes; the Burnside count of orbits at
every size against a direct BFS count; the pair's Euler characteristic
`chi(Sigma) = chi(P) + chi(Sigma,P)`; and `beta_i(Sigma,P) = 0` for
`i <= tau - 2`, the chain-level content of round 62's Theorem B. Every complex
is checked for closure (every facet present) before any rank is computed.

## Reproduction

    python dualrun.py    # ~5 minutes, prints the artifact's sha256
    python -m unittest -v test_dual

The artifact is `output/duals.json`, written with sorted keys and no timings, so
two runs are byte-identical: `a84a5f39672a1e98e9285d02094a6446738edc39846c739dac7b55289682f7fd`.

`test_dual.py` checks the construction against oracles that are independent of
the code under test wherever that is affordable: all `2^15` subsets of the doily
for the spectrum and the maximal-cap census; an explicit backtracking graph
isomorphism for the self-dual case; the corpus censuses; and the `F_3` ranks
against the `F_2` ones.

## What is not done

- `W(3,4)`'s dual is `Q(4,4) = W(3,4)` (even q), so it adds nothing new.
- No board of order `(4,4)` or higher is touched: the dual of `W(3,5)` is
  `Q(4,5)`, 156 points, and its spread complex is far out of reach.
- Integral homology is not computed; the modules above are rational.
- The character tables of `PSp(4,3)` are not available offline, so the
  irreducibility proof is a norm argument and the constituents are not named.
- The "subcomplex homology dies" observation is unproved.
- Whether `beta_4 = 282` has a closed form in `q` is open: it is one data point.
