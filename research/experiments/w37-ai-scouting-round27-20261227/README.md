# Round27 AI scouting (task-127) — scratch only

No tracked edits and no commits by this scout. Everything new is under gitignored
`scratch/opencode-round27-ai/`. The runner is the tracked round17 script copied verbatim.
No mathematical search was run here: the only computation was two bounded model calls
plus hash/JSON metadata inspection. Model answers are unverified proposals, not certificates.

## Prompt and runner

- `prompt.txt`: 2,939 characters, 404 whitespace words, SHA-256
  `92eae4dd5df4326d5744ed798dd7a3aa7665950293915b76d7a8218916baabd3`.
  It gives the round27 frontier from lead: minimum trade volume exactly24 conditional
  computationally (a>=15 strict bound; all trades a<24 excluded conditional; nonpartial a23
  infeasible; partial-spread homogeneous fully-fixed 16807 tuples exhausted); full independent
  re-enumeration of all partial-spread a23/a21/a22 rows (50,421 rows) matched a separate
  enumerator with zero mismatches, independent full a20 audit active; known a24 fixed-union
  U24/U23 census found no extra; for known 10080 B-fixed covers all 50.8M unordered pair
  differences are single connected B-stable trades, so component flips recover only the known
  partner; orbit-wide pair component flips sample non-B-fixed known transports; Y0 D16 order16,
  25 point orbits of16, free300 split into22 orbits, H-closure E16 has8 masks (4 new), E24
  images48, any Y0-disjoint cover trivial stabilizer; Y0 orbital branching no E0 (18 runs,
  422.8M nodes); signed-kernel S40 longer Glucose/Maple proof UNKNOWN; Y0 HiGHS MILP and
  proof-logged/LRAT one-tuple a23 pilot active. It asks <=4 ranked fresh concrete finite
  computations with first computation, certificate/proof value, pitfalls and honest odds;
  answer <=350 words, no tools/essay. It explicitly excludes active round27 work and rounds<=26
  proposals: a24 sum-switch catalogue, nearest-cover flips, E_- stabilizer screening, LRAT
  crosser, spread-completion a24 trades, binary B-minus code automorphism census, B-pair
  meet-in-middle, plus earlier generic/known schemes.
- `run_one.ps1`: verbatim copy (4,118 bytes) of tracked
  `research/experiments/w37-ai-scouting-round17-20261226/run_one.ps1`, SHA-256
  `d7437fc0b7f0022bea8696b529fc7262d5b31ab8fba95337eede45a0b1f14d0c` for both source and copy.
  Command: `opencode run --standalone --auto -m <model> --format json`, prompt on stdin,
  timeout240 s, extraction of only `type=text` events, cwd `work/`.
- Both calls launched concurrently at 2026-12-27 16:15:45 JST as background processes, each
  exactly once. No retries were needed; both completed on their first attempt.

## Results

| tag | model | exit | timed_out | wall_sec | raw lines | text events | stdout bytes | answer |
|---|---|---:|---|---:|---:|---:|---:|---|
| muse | `opencode/muse-ember-1.1-free#max` | 0 | false | 64.09 | 3 | 1 | 3,311 | 2,195 bytes file, 2,191 chars, 263 words |
| deepseek | `opencode/deepseek-v4.1-flash-free` | 0 | false | 135.93 | 3 | 1 | 3,185 | 2,075 bytes file, 2,069 chars, 253 words |

Both are genuine successful generations: raw JSONL has exactly `step_start`, one `text`,
`step_finish`; raw stderr 0 bytes; no error events. Both answers obey <=350 words and <=4 ranked
ideas. Metas record exact start/end, hashes, counts and `errors=[]`. Artifacts per tag:
`<tag>.raw.stdout.jsonl`, `<tag>.raw.stderr.txt`, `<tag>.meta.json`, `<tag>.answer.md`, plus
detached-wrapper captures `<tag>.runner.stdout.txt` / `.runner.stderr.txt` and `.runner.pid`.

SHA-256: prompt `92eae4dd5df4326d5744ed798dd7a3aa7665950293915b76d7a8218916baabd3`;
muse raw stdout `d6fe24cf9af38ef3fa4e227d02464ecc736f5357000dae5a2514f9a8842fd911`,
answer `6f21241d9f361249ef65ab621d6a16c0e40fb2770c3600c322f93d2db6e1632f`,
meta `9997f78ee42e8b6697c4bf105f77e735789ec0d16e0e1820304bb0309ff47856`;
deepseek raw stdout `818c0aa8eb13c9a683b9f9d7a573aed3491ad5f52e5577006e68b47979acd47d`,
answer `0b78d5f8e07d5f189fee0559bac7bbbcdec46c1883f111a47ba4978d839a7059`,
meta `8c5b3cd337b5213b646e2ac0372efbd9f821082dee58efefc189b11e547dc8ad`.
All four stderr files are 0 bytes (empty SHA-256 `e3b0c442...b855`).
`git status --short` showed the same 17 pre-existing modified CSV entries before and after;
scratch is ignored (`git status --short -- scratch` empty) and no tracked file was touched.

## Muse's four proposals (raw answer `muse.answer.md`; scout annotations)

1. **Second involution class.** Take involution reps C in PSp4(7) not conjugate to B, get their
   line orbits, run DLX over C-pair/fixed-line variables for point-load2, hash-filter against
   known10080; certificate is an unlisted cover or a complete C-fixed census. Scout: not fresh
   enough—prior tracked experiments `w37-involution-classes-20261207`,
   `w37-involution-parity-20261206`, `w37-involution-pin-20261207` and
   `w37-zero-fixed-involution-20261226` already targeted involution classes/pinning, and
   `w37-other-sym-round14` other symmetries. Also only C-fixed covers, not general asymmetric
   covers; "representatives may be B-conjugate/already inside known stabilizers" is a real
   pitfall. Treat as repeat/low novelty; only a fresh, narrowly scoped unresolved class would
   change that. Low priority.

2. **E_- short vectors.** Object Lambda_-={v in Z^196 (B-pair coords): Nv=0}, dim84, seek
   v in {-1,0,1}^196 with a=24..28 nonzeros (||v||^2=2a); BKZ+Fincke–Pohst enumeration then
   DLX completion; exhaustive list excludes asymmetry<=28, realizable v yields cover. Scout:
   conceptually the cleanest model idea, and B-antisymmetry e=s-Bs really is a short signed
   kernel vector (nonzero support2a, B swaps + and - pairs), but it is adjacent to prior
   `w37-kernel-weight-round23`, `w37-bminus-round24`, `w37-kernel-proof-round26` and the active
   signed-kernel S40 work; only a genuinely unsearched weight/coordinate slice is fresh.
   Coordinate count is ambiguous (196 pair coords versus2800 lines; nonzero count is2a not a).
   Floating BKZ/FP output is not a certificate: need exact/rational short-vector list and an
   independently checked completion census. Enumeration explosion at a>=27 and many
   completions likely. Worth only as a bounded missing-weight gap probe; odds new cover low.

3. **Matrix-fibre trade census.** Object S,T subset Sym_2(F7) union {inf}, |S|=|T|=25..27,
   pairwise differences nonsingular, and {Mx:M in S}={Mx:M in T} as multisets for all x!=0;
   backtrack matrices by columns Me1,Me2 maintaining fibre multisets, PSp-normalize two
   S-lines; certificate normalized orbit list plus hash; claims settles partial-spread class.
   Scout: the one genuinely new algebraic enumeration direction here and plausibly relevant to
   trades beyond24 (a25..27) where the lattice/kernel routes do not reach. But the claimed
   correspondence between symmetric2x2 matrix fibres and W(3,7) line-side trades is not
   established by the answer and is suspect (Sym2 model is orthogonal/quadratic, not obviously
   symplectic W(3,7)); validate the exact incidence/fibre dictionary on a known a24 example
   first. Orbit-size/accounting pitfalls; only partial-spread-like objects; a25 may simply be
   absent. Medium-low priority until representation is verified.

4. **Terwilliger SDP bound.** Object d=r-a, Gram blocks by line-stabilizer relation orbits,
   constraints Nd=0, ||d||^2=2a, PSD blocks; minimize a over SDP, rationalize dual via
   SDPA-GMP/exact to get checkable rational SOS dual a>=bound independent of ILP/SAT logs.
   Scout: the only rigorous-proof proposal and worthwhile high-upside direction—a rational SOS
   dual would be a real non-computational certificate for a>=24 (or improvement over15), unlike
   all trusted enumerations. But as stated the relaxation is missing integrality/support
   normalization: d=0 gives a=0 and fractional d likely gives tiny a; must impose d entries
   in{-1,0,1}, sign balance, or a Lasserre/boolean lift and a nonzero/scale normalization.
   Symmetry-reduced SDP with 400/2800 vars and many relation orbits is nontrivial; even valid
   theta bounds may stall far below24 (model odds 10%). First task is a small correctly
   normalized prototype on a24 positive example, not a full run. High upside, low odds, medium
   priority for rigor.

## DeepSeek's four proposals (raw answer `deepseek.answer.md`; scout annotations)

1. **Binary-support sieve.** C=ker_F2(N); every weight<=46 codeword S tested for
   x in {±1}^S with Nx=0; full C list plus LRAT UNSAT would prove no trade a<=23 independent of
   partial-spread reductions. Scout: valid necessary condition—mod2 reduction of a signed trade
   d has support in C—and attractive as a capstone certificate with no custom backtracker. But
   as a computation it is weaker than it sounds: N is400x2800 over F2 so C has dimension at
   least2400 and astronomically many low-weight words; "complete low-weight enumeration" is
   not realistic without new structure. Moreover it overlaps active/prior signed-kernel and
   binary B-minus code work (`w37-bminus-round24`, round26 DS#3); the signed vector itself must
   be recovered and sign-tested, which is the hard signed-kernel problem again. A non-partial
   direct route is conceptually nice but odds far below the claimed20-30%. Low priority as
   stated.

2. **Disjoint-spread pair census.** Pairs (S,T) of50-line spreads with S∩T=empty; union is
   explicit2-cover. First test each known10080 cover for an internal50-line spread S; enumerate
   every spread T among the350 lines disjoint from S; classify S∪T under Aut; explicit new cover
   or complete fibre census for fixed S. Scout: best positive-certificate idea from DeepSeek:
   cheap first computation (test spreads inside known covers is elementary), every join is
   directly load/B-checkable, and covers built as two disjoint spreads are a natural asymmetric
   family beyond B-fixed. But it is adjacent to round26 DS#1 spread-completion of a24 trades and
   older spread/DLX work; enumerating every spread in a350-line residual is likely huge
   (exact-cover explosion), and all results may be known transports or none. It misses
   non-decomposable covers and "spreads inside known covers" may be rare/empty. Good bounded
   scratch probe: first just count internal spreads and small disjoint completions; rank high
   among these answers.

3. **B-antisymmetric trade completion.** Rank84 lattice L∩E_- vectors e, coordinates0,±1,
   Be=-e, volume a=24..26; seek cover s with R={e=1} subset s, B(R)∩s=empty; short-vector
   enumeration then residual exact cover; certificate antisymmetric trade plus cover or
   exhaustive short-trade list; adjacent to dead E_- screening. Scout: essentially Muse#2 in
   different notation (both models converge on E_- short vectors -> completion), but not
   independent fresh evidence and overlaps kernel-weight/S40 work as above. Note R={e=1} and
   B(R)={e=-1}; any B-fixed completion on untouched pairs/fixed lines gives a cover s with
   s-Bs=e, so equivalence is plausible, but e itself is already an antisymmetric R-vs-B(R)
   trade; completion is the same hard exact-cover step. Low-moderate priority, only if a weight
   slice is confirmed unsearched.

4. **Abstract trade-template embedding.** Connected balanced8-uniform bipartite templates
   with25 red/blue line nodes and point nodes of equal red/blue degree, embedded in incidence
   graph of W(3,7); canonical template enumeration starting with partial-spread8-regular
   bipartite templates, constrained embeddings modulo Aut; complete a25 connected-trade list or
   first new trade. Scout: fresh conceptually for trade classification beyond24 (template-first
   rather than lattice-first), but the first finite computation is not realistically bounded:
   enumerating all connected balanced bipartite templates on25+25 line nodes and up to400 point
   nodes is enormous, embeddings into W(3,7) harder still, and no positive instance is
   promised. It also subsumes partial-spread cases already searchable directly; little
   certificate advantage. Weakest of the eight; only a heavily restricted template family
   (e.g. fixed small point-node degree pattern or partial-spread8-regular only) could be a
   pilot. Low priority.

## Scout ranking and bottom line

Both calls succeeded on their single attempts with timeout240: Muse64.09 s/263 words and
DeepSeek135.93 s/253 words. Raw prompt/NDJSON/stderr/metas/answers are saved here. No new cover,
trade, certificate or theorem was produced by scouting; model odds are uncalibrated guesses
and annotations above are scout assessment only. Ranking by tractability x upside:
(1) DeepSeek#2 disjoint-spread pair census—cheapest possible explicit asymmetric2-cover
certificate; start by counting internal spreads of known covers and bounded disjoint
completions, knowing it is adjacent to round26 spread-completion; (2) Muse#4 Terwilliger SDP
with a corrected normalization—only credible rigorous-proof route, high upside but low odds,
prototype on a24 first; (3) Muse#3 matrix-fibre census—genuinely new algebra for a25..27
trades but validate the model correspondence before trusting it; (4) joint Muse#2/DeepSeek#3
E_- short-vector completion as a bounded missing-weight probe, with exact enumeration and
prior kernel work checked. Muse#1 is essentially a repeat; DeepSeek#1 binary-support sieve is
valid but computationally hopeless at this size; DeepSeek#4 template embedding is not a
bounded first computation. Recommend lead spend any new scratch effort on (1), then a cheap
validity prototype for (2)/(3); do not re-run broad involution or full binary-code censuses.
