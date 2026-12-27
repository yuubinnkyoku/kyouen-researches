# Round29 AI scouting (task-138) — scratch only

No tracked edits and no commits by this scout. Everything new is under gitignored
`scratch/opencode-round29-ai/` (`git status --short --ignored -- scratch` shows `!! scratch/`).
The tracked round17 runner was copied verbatim; both model calls succeeded on their first
launch, so no retry was needed. No mathematical search was run here. Model answers are
unverified proposals, not certificates; the scout assessments below are only paper checks.

## Prompt and runner

- `prompt.txt`: 2,080 bytes, 280 whitespace words, SHA-256
  `584f05f2c5bf03762d02e318be176ec578cab8e6c753b00a8bf0070cc0de9aaa`.
  It gives the round29 frontier: a 2-cover is 100 isotropic lines, every point load 2;
  Y0 fixed; a-trade = disjoint R,A of size a with equal point-incidence. N^T N=H+8I,
  H=srg(400,56,6,8) spectrum 56^1,6^224,(-8)^175; 2-cover iff Nw=0 iff Hw=-8w.
  All a21/a22/a23 normalized 50,421 tuples DRAT-verified (a23 K3524, a21/22 K3528).
  K3527: restricted S0-contained extendable trade forces 7|a. Desarguesian-spread
  moments reduce extendable a28 to 126 undecided b-histograms. Known 10080 covers have
  no internal spread; explicit a24 sides are nonextendable, while ordinary extendable
  a24 spreads exist as controls. Round29 running work (not to merely re-propose): full
  a20 DRAT, a28 moment system, symmetric-map48-clique census and disjoint spreads,
  beyond24 a25/a28 hint audits. Earlier dead/proposed routes were listed to avoid
  repetition. Ask: <=4 NEW concrete finite ideas focusing on settling a28, exotic
  spreads to asymmetric/non-B-fixed 2-covers, fixed-Y0 E0, and a>=25 trades; each with
  exact object, first finite computation, certificate/proof value, pitfalls, honest odds;
  <=350 answer words, no tools/essay. It asks for genuinely new finite routes, not generic
  local-search/SAT repeats.
- `run_one.ps1`: verbatim copy (4,118 bytes) of tracked
  `research/experiments/w37-ai-scouting-round17-20261226/run_one.ps1`, SHA-256
  `d7437fc0b7f0022bea8696b529fc7262d5b31ab8fba95337eede45a0b1f14d0c` for both source and
  copy. Command: `opencode run --standalone --auto -m <model> --format json`, prompt on
  stdin, timeout240 s, extraction of only `type=text` events, cwd `work/`.
- Both models were launched concurrently at 2026-12-27 18:25:22 JST. Muse finished at
  18:26:14. DeepSeek finished at 18:29:06. No content or length rejection occurred.

## Results

| tag | model | exit | timed_out | wall_sec | raw lines | text events | stdout bytes | answer |
|---|---|---:|---|---:|---:|---:|---:|---|
| muse | `opencode/muse-ember-1.1-free#max` | 0 | false | 52.16 | 3 | 1 | 3,267 | 2,221 chars, 287 words, 4 numbered ideas |
| deepseek | `opencode/deepseek-v4.1-flash-free` | 0 | false | 224.67 | 5 | 1 | 4,532 | 2,656 chars, 331 words, 4 numbered ideas |

Both answers obey <=350 words and have four ranked ideas. Meta files: `muse.meta.json`
SHA-256 `3135e339cfb02e932c0e1d84c53113842cad12769be168423197a7c3dcdfcf5d`;
`deepseek.meta.json` SHA-256
`5cfc2ab5a1c189a695bec15dda3f4053742ce8eca3ae3eb4287dc1b6c8a1c73b`.
Answer SHA-256: Muse `e3e6ef981e64cd67d8c4cd78f0e585b37c2794c8d321fd7acfa1cf855949aba7`;
DeepSeek `45225bd3dca41e5ce0bc30a4dd597ddb8891ea97ce41cece9aa72f1f41c05df4`.
Raw stdout SHA-256: Muse
`dc59f36785af03a9b4f27813e8b43f0c7e8a2177f8bdd9d3dfab9dc3eeac6fea`;
DeepSeek `6da92516f9c4cf28d5f8f1b539026ebc6f83923e1d72a466cda1e426b838269b`.
Both raw stderr files are 0 bytes (SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`).

Muse raw JSONL is exactly `step_start`, one `text` (2,220 chars), `step_finish`
(reason `stop`; output817, reasoning13073 tokens). DeepSeek raw JSONL is
`step_start`, `step_finish(reason=length, output=0, reasoning=32003)`, then a second
`step_start`, one `text` (2,656 chars), `step_finish(reason=stop; output738,
reasoning749)`. Thus DeepSeek's first internal step hit reasoning length after about
209 s, and the same CLI invocation continued internally and emitted the genuine final
answer before the 240 s bound; this was not an external retry. Both have errors=[]
and raw stderr 0 bytes. Artifacts are `prompt.txt`, `run_one.ps1`, and for each tag
`<tag>.raw.stdout.jsonl`, `<tag>.raw.stderr.txt`, `<tag>.meta.json`, `<tag>.answer.md`.
`git status --short` still shows exactly the same 18 pre-existing modified n11 CSV
entries; nothing tracked was edited or committed. The only new files are in scratch.

## Muse's four proposals (raw: `muse.answer.md`)

1. **A28 pair-spread moments.** For the 126 histograms plus unknown n2=#points of
   R-load2, take exact rational rank of rows from Stab(Y0)-orbits of Desarguesian
   spread pairs (S,T), encoding sum b_S b_T from R-line meet/skew pairs, appended to
   single-spread moments. Farkas inconsistency eliminates histograms. Self-rated
   25% eliminates >=1, 5% settles all; pitfall pair rows lie in single-moment span.
2. **Flock-derived exotic spread pair.** Generate/verify q=7 flock spreads (linear,
   quadratic, Fisher, Thas-Payne planes) and regulus derivations; filter for
   symplectic-isotropic lines. A disjoint spread pair gives a 100-line 2-cover with
   internal spreads; intersection k gives a (50-k)-trade. Odds 15% disjoint pair,
   45% intersection <=25.
3. **Fixed-Y0 E0 profile filter, a=25,27,28.** Spectral projector P0 for H-eigenvalue6;
   for d=1_R-1_A, P0 d=0; norm splits give rational equations in meet-counts
   m_RR,m_AA,m_RA and load-square sums. Enumerate integer triples, solve rational
   system; infeasibility excludes, feasibility prunes hints. Odds 20%/5%.
4. **Farthest pair in known 10080 covers.** Bitset all ~50M pair intersections,
   record minimum t; sides of a pair form a (100-t)-trade. Claims t<=75 gives explicit
   a>=25 extendable trade, otherwise no such trade from this family. Odds 15%.

## DeepSeek's four proposals (raw: `deepseek.answer.md`)

1. **Exotic-spread disjoint union.** One explicit non-Desarguesian spread S of W(3,7)
   plus classical spread D disjoint from S; Y=S union D is a 100-line 2-cover.
   First computation: bitmask intersection scan against a classical-spread orbit, or
   exact cover D avoiding S (not a full pair census). Certificate |S cap D|=0,
   N1_Y=2, certified isotropic/trivial or non-B stabilizer; outside known10080 since it
   contains internal spreads. Odds 35-45%.
2. **Fixed-Y0 diagonal-LMI certificate on E0.** Rational point weights y,
   c_L=-1 on Y0/+1 outside, w_L=c_L(1+y.1_L); Q_y(d)=sum w_L d_L^2 on E0=kerN.
   Test Q_y|E0 positive definite, then exact rational LDL. Claims any other cover
   gives d=1_Y-1_Y0 !=0 in E0 with Q_y(d)=0, contradicting positive definiteness.
   Odds 25-35%; pitfall fractional kernel directions/conditioning.
3. **Two-spread joint-profile refinement of a28.** Lift each of the 126 histograms
   to a joint 50x50 profile relative to a second fixed inequivalent spread T (prefer
   non-Desarguesian); enumerate orbits under Stab(S,T), build/solve integer
   compatibility system. Infeasibility eliminates; feasibility fixes constraints.
   Odds ~50% eliminate most, <15% all126.
4. **Near-spread triple for a25-28.** Spreads S,S' with |S cap S'|=50-a (a in
   25..28) and a spread D disjoint from S union S'; then Y=S union D and Y'=S' union D
   are 2-covers differing by extendable a-trade. First fix exotic S, exact-cover
   near-spreads meeting S in22-25 lines, then find D avoiding union. Odds 5-15%.

## Scout assessment (paper only; nothing executed)

**Rank A — exotic spread pairs (DeepSeek1+4, Muse2): strongest upside and sound.**
DeepSeek1/Muse2 give the clear new-2cover route. A hit is new relative to known10080
because the union contains a full internal spread (two, in fact), while K3525 says
known10080 admit no internal spread; it also answers non-B-fixed/asymmetric existence
if the union's stabilizer is trivial or not B-fixed. First gate is concrete: obtain a
**certified totally isotropic non-Desarguesian spread** in the W(3,7) polarity. Muse2's
flock list is only a source of candidates; for q=7 odd one must verify each line is
isotropic and the 50 lines partition 400 points before any disjointness test. DeepSeek4
near-spread triple is the right form for a>=25 **spread-extendable** trades: both sides
lie in full spreads. Search is severe, but a positive certifies both goals at once.
Muse2's overlap k also gives a genuine spread-extendable trade of volume 50-k
(a>=25 when k<=25), so even a non-disjoint exotic/classical pair can pay off.

**Rank B — joint/pair-spread moments for a28 (Muse1 + DeepSeek3; independent
convergence).** Both target exactly the 126 undecided histograms beyond single-spread
moments. Cheap first test: compute rational rank/consistency of the proposed pair rows
against the existing moment rows; if contained in their span, stop immediately. This
is a genuine refinement attempt, not a re-run of the active single-spread system, but
self-rated odds are low and non-Desarguesian/unextendable cases remain outside scope.
Muse1 has an imprecise variable: R is a subset of a spread, hence a partial spread with
R-loads only 0/1, so "n2=#points of R-load2" is ill-defined as written; its pair-row
encoding also needs a precise formula before implementation. DeepSeek3 is the cleaner
specification, so treat the convergence as directional, not an independently ready
algorithm.

**Rank C — P0 meet-count filter (Muse3): low-cost, uncertain, mislabeled.** The
H-eigenspace identities may be exact but could be consequences of the known trade
moments; derive the equations and rank-test novelty before enumerating triples. It is
not actually a Y0/E0 certificate despite the title: Y0 does not appear after the title.

**Reject DeepSeek2 as stated (strict LMI is impossible).** The algebra for a cover Y is
correct: d_L^2=c_L d_L, hence Q_y(d)=sum(1+y.1_L)d_L=0 since sum d_L=0 and Nd=0.
But then *every* known 2-cover Y != Y0 supplies a nonzero d in E0 with Q_y(d)=0. So
Q_y|E0 cannot be positive definite if the known10080 exist. A strict-PD feasibility run
is guaranteed infeasible; only a weakened quotient/face variant or extraction of the
known zero directions could be meaningful, which is a different proposal.

**Reject Muse4 as stated (wrong kind of trade / already trivial).** A pair of known
2-covers gives equal-incidence sides R=Y_i\\Y_j, A=Y_j\\Y_i, so it is an ordinary trade,
not a spread-extendable one: neither side is known to lie in a full spread (known
covers contain none). Arbitrary large trades between known covers do not address the
round28 "a>=25" spread-extendability classification; the minimum/volume question is
about extendable partial-spread sides, as in DeepSeek4/Muse2. The intersection census
could still be a cheap graph-statistic computation, but its advertised certificate
does not follow.

Verdict: pursue exotic isotropic spreads first (possibly flock/derivation or known
translation-plane sources), with near-spread triples as the a>=25 certificate route;
run the cheap pair-moment rank test for a28 in parallel. DeepSeek2 and Muse4 should not
consume search budget as written.
