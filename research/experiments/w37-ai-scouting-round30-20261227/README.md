# Round30 AI scouting (task-143) — scratch only

No tracked edits and no commits by this scout. Everything new is under gitignored
`scratch/opencode-round30-ai/` (`git status --short --ignored -- scratch` shows `!! scratch/`).
The tracked round17 runner was copied verbatim; both model calls succeeded on their first
launch, so no retry was needed. No mathematical search was run here. Model answers are
unverified proposals, not certificates; the scout assessments below are paper checks only.

## Prompt and runner

- `prompt.txt`: 2,259 bytes, 291 whitespace words, SHA-256
  `14dd131745c4db6d78f02d22b4122cb3ddfc93a4cb8a7ec64ad4fff4d5edec61`.
  It states the round30 frontier: restricted S0-contained partial-spread trades of
  sizes 7/14/21/28 are rigorously impossible (K3527/K3530), so the first possible
  restricted size is a>=35, existence not asserted; at a35 sum m_s=5 leaves k=5 unit
  classes or k=4 profile (2,1,1,1). All 67,228 normalized a20-a23 partial tuples are
  DRAT-verified (K3524/K3528/K3531). Tracked a25(P,N) is a genuine partial-spread trade
  with maximal-partial-spread sides and connected 8-regular 50-vertex bipartite graph;
  a28 is a genuine nonpartial trade; fixed-axis self-adjoint clique census is exactly21
  tracked spreads; round6 tracked pack has1176 spreads and zero disjoint pairs (global
  audit ongoing); known10080 covers carry no internal spread. Round30 active work not
  to re-propose: global spread classification/transitivity audit, S0 Fourier extension
  to a35 k5/k4(2,1,1,1), and a25 geometry/new-cover exploitation. Earlier and rejected
  routes were listed compactly to discourage repeats. Ask: <=4 NEW concrete finite
  ideas, each with exact object, first finite computation, certificate/proof value,
  pitfalls, honest odds; answer <=350 words, no tools/essay.
- `run_one.ps1`: verbatim copy (4,118 bytes) of tracked
  `research/experiments/w37-ai-scouting-round17-20261226/run_one.ps1`, SHA-256
  `d7437fc0b7f0022bea8696b529fc7262d5b31ab8fba95337eede45a0b1f14d0c` for both source and
  copy. Command: `opencode run --standalone --auto -m <model> --format json`, prompt on
  stdin, timeout240 s, extraction of only `type=text` events, cwd `work/`.
- Both models were launched concurrently at 2026-12-27 19:12:55 JST. Muse finished at
  19:13:18. DeepSeek finished at 19:15:18. No external retry, no content or length
  rejection. `work/` is empty.

## Results

| tag | model | exit | timed_out | wall_sec | raw lines | text events | stdout bytes | answer |
|---|---|---:|---|---:|---:|---:|---:|---|
| muse | `opencode/muse-ember-1.1-free#max` | 0 | false | 23.0 | 6 | 1 | 7,870 | 1,699 chars, 231 words, 4 numbered ideas |
| deepseek | `opencode/deepseek-v4.1-flash-free` | 0 | false | 143.17 | 3 | 1 | 3,363 | 2,258 chars, 289 words, 4 numbered ideas |

Both answers obey <=350 words and contain four numbered ideas. Meta files:
`muse.meta.json` SHA-256 `450adc99e5ff734a149bee98e1d5f35f7b5c1c7b74d8aac42d8d3ce19298b03b`;
`deepseek.meta.json` SHA-256
`1f22003a4e02af00db372aea4cf3fd9233e766a96664d69c72862d2f0addb985`.
Answer SHA-256 (`answer_chars` counts UTF-16 characters, while the file is UTF-8 with a
trailing newline; Japanese full-width punctuation makes the byte count larger): Muse
`f526c603d7eb48e093c3db786016d7bfdb9df3497ea7959acc8645ce837ffd25`;
DeepSeek `5bb71ad6407237c8596af328e770941021532b4b8bbb691abdebcff85827c666`.
Raw stdout SHA-256: Muse
`5ca03b2c903080f4b3fa690920a5bd77d0125f524e66a7df1b6dd301d371ca06`;
DeepSeek `8d2af2d7589fd24b0ffd147a20d0a84be6c6b8738fd2008ecac0f8309e282830`.
Both raw stderr files are 0 bytes (SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`).

**Raw event detail.** Muse raw JSONL is `step_start`, `tool_use`, `step_finish`
(reason `tool-calls`; input802/output660/reasoning4000), then a second `step_start`, one
`text` (1,698 chars), `step_finish` (reason `stop`; input4607/output481/reasoning49).
The `tool_use` is an attempted `interview_submit_state` call that the provider rejected
with `Interview state rejected: no active interview`; it was not a filesystem, shell,
network or search tool, executed nothing, and wrote no file. `work/` stayed empty. The
runner extracted only the final `type=text` event, so none of that tool payload is in
`muse.answer.md`. DeepSeek raw JSONL is simply `step_start`, one `text` (2,257 chars),
`step_finish` (reason `stop`; input8688/output619/reasoning22421); no tool calls.
Both have errors=[] and raw stderr 0 bytes. Artifacts are `prompt.txt`, `run_one.ps1`,
and per tag `<tag>.raw.stdout.jsonl`, `<tag>.raw.stderr.txt`, `<tag>.meta.json`,
`<tag>.answer.md`; `muse.runner.stdout.txt` / `deepseek.runner.stdout.txt` are the
launcher's copies of the meta JSON printed by the runner, the matching `.runner.stderr.txt`
files are empty. `git status --short` still shows exactly the same 18 pre-existing modified
n11 CSV entries; nothing tracked was edited or committed. The only new files are in scratch.

## Muse's four proposals (raw: `muse.answer.md`)

1. **a28 subtrade extraction.** Object: tracked R28,A28. First computation: exact
   ILP/SAT for R' subset R28, A' subset A28, 4<=|R'|=|A'|<=24, equal 400-point incidence.
   Claimed certificate: proper subtrade yields Y0-switch/new 2-cover; exhaustive
   infeasibility proves indecomposability. Pitfalls: usable side may not sit in Y0;
   smallest subtrade may be whole. Odds: 20% proper subtrade; 90% decisive.
2. **a25-seeded general a35 extension.** Object: maximal partial spreads P,N plus 10+10
   lines, within-side intersections allowed. First computation: exact Aut(Y0;P,N) orbits
   on candidates, then ILP per orbit-representative branching, R subset Y0, A disjoint
   Y0, |R|=|A|=35, incidence equal. Certificate: explicit new cover, or orbitwise UNSAT
   excludes seeded a35 trades. Pitfalls: stabilizer cost; true extension may need
   replacing some P/N lines. Odds: 12% cover, 35% proof.
3. **Ovoid-line 2-cover.** Object: standard 50-point elliptic ovoid O in W(3,7); all
   isotropic lines meeting O. First computation: ILP select 100 such lines with load
   exactly2 at all400 points. Certificate: verified line list plus canonical hash
   against known10080 covers. Pitfalls: parity/load obstructions; any solution may be
   known. Odds: 8% new cover; 50% conclusive feasibility decision.
4. **General trade ladder a=35,40,45.** Object: signed kernel Mz=0 over all400 lines,
   z in {-1,0,1}^400, positive part subset Y0, negative part disjoint Y0, no
   partial-spread/S0 restriction. First computation: rational kernel basis plus
   Aut(Y0)-orbit ILP branching at each a. Certificate: explicit trade/new cover, or
   DRAT UNSAT at that a. Pitfalls: search explosion; Aut(Y0) may be costly; UNSAT may
   not finish. Odds: 4% find; 10% proof for a specific a.

## DeepSeek's four proposals (raw: `deepseek.answer.md`)

1. **Cover-difference/triple closure.** Object: differences t_ij=1_Ci-1_Cj of the
   10,080 covers, and ternary sums y_i+y_j-y_k in {0,1}^400. First computation: load
   100-line masks; histogram |Ci cap Cj|; test pairs with overlap<=65 and all 0/1
   triples satisfying Ny=2*1. Claimed certificate: a pair gives an explicit general
   trade a=100-|Ci cap Cj|>=35 beyond S0; a new triple gives a new cover and
   Y0-compatible E0 trade. Pitfalls: covers may cluster with overlap>=66; ternary
   closure may equal the known set; differences may decompose into old trades. Odds 55%.
2. **Hemisystem splitting.** Object: a 4-ovoid H subset Q(4,7) (200 points; dual 200
   W-lines) partitioned H=S disjoint-union T, every line meeting S,T in2. First
   computation: construct explicit hemisystem by subgroup-orbit search on Q(4,7), then
   enumerate +/-1 vectors epsilon on H with zero line sum. Certificate: a split gives
   two disjoint explicit 2-covers and an a=100 general trade S-T; none certifies
   unsplittability of H. Pitfalls: hemisystem construction/orbit large; no balanced
   split; resulting covers may be old. Odds 20%.
3. **a28 orbit scan.** Object: Aut(W(3,7))-orbit of the known valid nonpartial a28
   trade. First computation: canonicalize its signed400-bit mask, compute
   stabilizer/orbit, then test every translate for sign compatibility R subset C,
   A disjoint C against Y0 and all10080 covers. Certificate: one hit yields explicit
   new cover C-R+A (or Y0-R+A); exhaustive miss certifies orbit-level obstruction.
   Pitfalls: large orbit; rare compatibility; hits may be known covers. Odds 30%.
4. **Ternary incidence-code lift.** Object: weight50-70 codewords of C3=ker_F3(N),
   interpreted as signed line sets. First computation: mod3 row reduction;
   low-pathwidth trellis or split meet-in-middle enumeration; test integer Nt=0 and
   disjoint +/- support. Certificate: complete weight<=70 census; an integer lift gives
   explicit trade a>=26 (including a35); absence proves modular obstruction. Pitfalls:
   weaker than integer equations; spurious-codeword explosion; may recover only a25.
   Odds 25%.

## Scout assessment (paper only; nothing executed)

### Rank A — actionable, bounded, honest upside

**Muse1 (a28 subtrade extraction) is valid, cheap and genuinely new as a finite question.**
The tracked a28 sides are explicit 28-line sets; selecting subsets R' subset R28,
A' subset A28 with equal incidence is a small 0/1 feasibility question (56 selection
bits plus 400 equal-load constraints). A proper subtrade would be a new explicit
general trade of size <28, and would decide decomposability of the tracked a28 object;
the computation is decisive either way. But the certificate wording overreaches: a
proper subtrade does **not** by itself yield a Y0-switch or a new 2-cover; that needs
R' or A' to sit inside a known cover/Y0, which is a separate check. Also the tracked
a28 incidence histogram {0:192,1:192,2:16} makes a proper equal-incidence subpair
non-obvious, so "whole" is plausible. Best use: run it as a cheap structural audit, not
as the main new-cover route.

**DeepSeek1 pair-difference half is valid and immediately certifiable; discount the
triple half.** For any two distinct known covers Ci,Cj, t_ij=1_Ci-1_Cj is exactly a
general incidence trade with a=100-|Ci cap Cj|. Thus one bitset histogram over
C(10080,2)=50,798,160 pairs either produces an explicit general trade a>=35 (if some
intersection<=65), or bounds all pair-difference trade sizes below35. This is a real
upgrade if a>=35 appears because tracked explicit general trades beyond24 are a25
(partial-spread) and a28 (nonpartial). Caveat: round29 Muse4 already proposed the
same farthest-pair intersection scan; it was rejected only because it was mislabeled
as a spread-extendable trade. As an **ordinary general trade** the certificate is
sound, so the computation is worth running, but it is not wholly new and cannot
produce a spread-extendable/a35 restricted trade. The ternary-closure half
y_i+y_j-y_k is algebraically sound (Ny=2*1 and 0/1 entries would give a new cover),
but naive all-triple enumeration is ~10^12; it needs a containment/bitmask index
(Ck must contain Ci cap Cj and avoid the complement of Ci union Cj) before it is a
real first computation. The claimed "Y0-compatible E0 trade" does not follow just
from being a new cover. Treat pair histogram as the deliverable, triple closure as
low-odds bonus.

### Rank B — fresh algebraic/structural ideas, uncertain tractability

**DeepSeek4 (ternary incidence-code lift) is the most original algebraic proposal.**
Every integer trade t=1_R-1_A has Nt=0 over Z and hence is a word of C3=ker_F3(N)
with weight 2a on disjoint +/- support. So a complete census of C3 words of weight
50-70 would contain every general trade a25..35; any new integer lift gives a new
general trade including possible a>=35 beyond S0. Important corrections: the known
tracked trades a24, a25 and a28 already give ternary words of weights 48/50/56, so a
census cannot be "empty" or recover "only a25"; it must filter known words and test
integer lifts. The cheap pilot is exact mod-3 rank/dimension and the known-trade
words; the hard step is complete weight<=70 enumeration. For a dense length400
ternary code the weight50-70 layer is likely enormous and a low-pathwidth trellis
may not exist; absence of a complete census is not a negative result. Still worth a
bounded rank/minimum-distance/structure probe if the parent wants an algebraic angle
on a>=35 general trades.

**DeepSeek3 (a28 orbit scan) is sound but likely orbit-bound.** If a 2-cover C
contains the R-side of a translate of the a28 trade and avoids its A-side, the switch
is again a 2-cover with the same incidence; checking Y0 and all10080 covers is a valid
finite computation. However |PSp(4,7)|=138,297,600; the orbit of a generic signed
a28 mask is up to that size, so "test every translate" against ~10k covers is
~10^12 compatibility tests and huge memory unless the trade stabilizer is large or
double-coset/canonical pruning is derived. The first cheap step (canonical mask,
stabilizer, orbit size) may simply show infeasibility of the advertised exhaustive
scan. Also a hit may be a known cover (they acknowledge). It is a legitimate new
orbit question but certificate value is conditional on completing an orbit that may
be far too large. Low-moderate priority.

### Rank C — valid but low leverage or partly redundant

**Muse4 (Y0-compatible signed trade ladder) is formally valid.** z in {-1,0,1}^400
with Nz=0, positive R subset Y0, negative A disjoint Y0 of size a implies
Y0-R+A is a 2-cover overlapping Y0 in 100-a lines (65/60/55 for a=35/40/45). That is a
correct new-cover (or DRAT nonexistence at that distance) formulation with no
partial-spread restriction. But it is a generic direct search over subsets of a
100-line set plus 300 outside lines with ternary support, not a new structural
handle; the rational kernel of N only gives a lattice relaxation and {−1,0,1}
support is the hard part. Moreover distances a=35/40/45 may already be realised by
known covers/transports of Y0, in which case the ladder returns known trades unless
the known10080 are blocked, and "UNSAT at a" may be false simply because known covers
attain that overlap. It does **not** address fixed-Y0 E0: the resulting cover shares
at least55 lines with Y0, never0. Low odds as self-rated.

**DeepSeek2 (hemisystem splitting) is a repackaging of the long-running m4 split
question.** The duality is correct: a 4-ovoid (hemisystem) H of200 Q(4,7) points
dualises to a200-line m4 cover of W(3,7); a partition H=S disjoint-union T with every
line meeting each part in2 is equivalent to splitting that m4 cover into two 100-line
2-covers, i.e. a disjoint pair and an a=100 general trade. But constructing hemisystems
by orbit search and testing every discovered m4 cover for a split has been done
extensively (Singer/pseudo/order3x2/order5 invariant census, FMX96, PSL2(7), LS,
local-search m4 covers); many tracked m4 covers are already explicitly unsplit. The
+/-1 zero-line-sum formulation is just the binary split system in another variable
and gives no new tractable algorithm; hemisystem-orbit search is also large. A new
hemisystem outside the tracked families or a new split algorithm would be needed to
change the odds. Do not spend round30 budget re-running generic m4 split tests.

### Reject as stated

**Muse2 (a25-seeded a35 extension containing full P,N plus10+10 lines) is impossible
under the known trade bound, for a structural reason independent of P,N geometry.**
Since P,N already have equal point-incidence, equal incidence of R=P union R' and
A=N union N' forces incidence(R')=incidence(N'). The ten added lines R' and ten added
lines N' are disjoint from each other and from P,N, so (R',N') is itself a general
incidence trade of size10. K3517 records all incidence trades a<24 excluded
(conditional computational, with rigorous combinatorial lower bound a>=15); either
way a size10 trade is absent. Thus no extension that keeps all25 lines of each side
can exist; only a model that replaces/deletes some P or N lines could be non-vacuous,
and that is not the advertised object. Also P subset Y0 (needed for R subset Y0) was
not checked. Drop as written.

**Muse3 (elliptic-ovoid-line 2-cover) is vacuous.** A standard elliptic quadric ovoid
O of W(3,7) has50 pairwise noncollinear points. Each O-point lies on8 isotropic
lines; no isotropic line contains two O-points, so these50*8=400 lines are distinct
and exhaust all isotropic lines (total (q+1)(q^2+1)=400). Hence every isotropic line
meets O exactly once, the candidate pool "all lines meeting O" is the full400-line
set, and selecting100 with point load2 is just the original 2-cover problem with no
extra constraint; the claimed ovoid certificate adds nothing. If another object was
meant (partial ovoid, hemisystem, dual ovoid), it was not specified. Reject.

### Bottom line for round30

- **a>=35 beyond S0:** no model gave a new S0-contained a35 construction or an
  independent non-S0 Fourier obstruction; the only sound routes are DeepSeek1's
  ordinary general trades from cover differences (a>=35 only if some overlap<=65),
  DeepSeek4's ternary lift (includes a35 but likely infeasible to enumerate fully),
  and Muse4's Y0-exchange trades (a35..45, low odds/partly known). Muse1 only extracts
  smaller general trades from tracked a28 and cannot produce a35.
- **New2cover via partial spreads/ovoids:** weak round. Muse2 is impossible as
  written, Muse3 is vacuous, DeepSeek2 only restates known m4 splitting and offers no
  new construction beyond already heavily tested hemisystems. No proposal uses the
  maximality/zero-completion property of tracked a25 sides in a new valid way.
- **Fixed-Y0 E0:** no valid new E0 certificate or extraction method emerged. Muse4
  gives only high-overlap exchanges (>=55 shared lines), DeepSeek2/3 hits are not
  Y0-disjoint, and the earlier diagonal-LMI route remains correctly excluded. The
  round29 lesson stands: a strict positive-definite functional on E0 is impossible;
  only a structural/counting obstruction or an explicit E0 vector can work.
- **Recommended cheap follow-ups only:** (1) exact subtrade feasibility on tracked
  R28,A28 (Muse1); (2) bitset intersection histogram of known10080 covers to settle
  whether any ordinary general trade a>=35 falls out (DeepSeek1 first half; note
  partial overlap with round29 Muse4); (3) a bounded mod-3 rank/known-word probe for
  C3 (DeepSeek4) if an algebraic a>=35 angle is wanted. Nothing here should displace
  the active round30 rigorous tasks.
