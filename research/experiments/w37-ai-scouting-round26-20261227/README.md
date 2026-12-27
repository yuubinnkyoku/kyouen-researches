# Round26 AI scouting (task-121) — scratch only

No tracked edits and no commits by this scout. Everything new is under gitignored
`scratch/opencode-round26-ai/`. The runner is the tracked round17 script copied verbatim.
No mathematical search was run here: the only computation was two bounded model calls plus
hash/JSON metadata inspection. Model answers are unverified proposals, not certificates.

## Prompt and runner

- `prompt.txt`: 2,483 characters, 347 whitespace words, SHA-256
  `19964c26551ff178502cd33375e17be2bd604b511797b684c8d5820ab886f4b0`.
  It gives the round26 frontier from lead: conditional computational capstone minimum trade
  volume exactly24 (strict bound a>=15 unchanged; nonpartial a23 1650/1650 CP-SAT infeasible;
  partial-spread a23 homogeneous fully-fixed 16,807/16,807 tuples exhausted, found0/capped0,
  16.19B nodes/582 s, a24 positive control and a20-a22 regressions passed; independent
  enumerator 36/36 rows; no formal proof); Y0 stabilizer D16 order16 within PSp, 25 point
  orbits of16, free300 split into22 orbits, E16 H-closure8 masks (4 new), E24 images48,
  H-lex CP-SAT300 s only canonical E16/trivial bound, disjoint cover has trivial stabilizer;
  B-minus reduced ranks M0 112/null84 and K 113/null91, k82 only known-orbit transport.
  Active round26: fixed-union U24/U23 census, full independent a23 re-enumeration audit,
  Y0 orbital branching, signed-kernel S40 longer proof. It asks for <=4 ranked fresh concrete
  finite computations with first computation, certificate/proof value, pitfalls and honest
  odds, answer <=350 words, no tools/essay; generic SAT/local-search repeats, plain invariant
  ansatz, B-fixed census, Y0 H-quotient, saturated lattice, naive canonical augmentation and
  round25's four proposals are excluded as repeats/dead.
- `run_one.ps1`: verbatim copy (4,118 bytes) of tracked
  `research/experiments/w37-ai-scouting-round17-20261226/run_one.ps1`, SHA-256
  `d7437fc0b7f0022bea8696b529fc7262d5b31ab8fba95337eede45a0b1f14d0c` for both source and
  copy. Command: `opencode run --standalone --auto -m <model> --format json`, prompt on
  stdin, timeout240 s, extraction of only `type=text` events, cwd `work/`.
- Both calls launched concurrently at 2026-12-27 15:29:35 JST as background processes, each
  exactly once. DeepSeek was retried once with timeout240 after round25's no-text timeout.

## Results

| tag | model | exit | timed_out | wall_sec | raw lines | text events | stdout bytes | answer |
|---|---|---:|---|---:|---:|---:|---:|---|
| muse | `opencode/muse-ember-1.1-free#max` | 0 | false | 52.87 | 3 | 1 | 3,296 | 2,247 bytes file, 2,210 chars, 275 words |
| deepseek | `opencode/deepseek-v4.1-flash-free` | 0 | false | 182.28 | 3 | 1 | 3,056 | 2,028 bytes file, 2,017 chars, 266 words |

Both are genuine successful generations: raw JSONL has exactly `step_start`, one `text`,
`step_finish`; raw stderr 0 bytes; no error events. DeepSeek's retry at timeout240 succeeded
in 182.28 s with 266 words (not a timeout this round). Both answers obey <=350 words and
<=4 ranked ideas. Metas record exact start/end, hashes, counts and `errors=[]`.

Artifacts per tag: `<tag>.raw.stdout.jsonl`, `<tag>.raw.stderr.txt`, `<tag>.meta.json`,
`<tag>.answer.md`, plus detached-wrapper captures `<tag>.runner.stdout.txt` /
`.runner.stderr.txt` and `.runner.pid`. SHA-256: prompt
`19964c26551ff178502cd33375e17be2bd604b511797b684c8d5820ab886f4b0`;
muse raw stdout `01626f92b888d085e2d3e3558bd330578bd0d433d0b9dbfb17d973aa0c7a51e7`,
answer `e165badba7c005f49d6ab4457a14548fd774c0ffeeeb9effe576734423ed7457`,
meta `ac8a2b52c1bbe2fb44b6333f1625d6fb373794845706b2fac09d5fd779ab4da1`;
deepseek raw stdout `f2ae071360ac62f9f4f36b1305c34ef1a18764c23600f0ab7439d51122c2ad65`,
answer `80e0f6b1fc361460fe9dbfc2593d3b3bf17c126d68d125e27e65bf13af7b282f`,
meta `89cf76cbfceededcbf6900e2065e63de7f1778ad4cd14d57c4ff8420490b0da0`.
All four stderr files are 0 bytes (empty SHA-256 `e3b0c442...b855`).
`git status --short` showed the same 16 pre-existing modified costchild-verdict CSVs before
and after; scratch is ignored and no tracked file was touched.

## Muse's four proposals (raw answer `muse.answer.md`; scout annotations)

1. **a24 sum-switch catalogue — trade classification beyond24.** Take known a24 trades as
   signed kernel vectors d_i=N(1_R-1_A), their Aut_geom images, canonicalize under Stab(R0),
   and form d_i±d_j. Cancel zero lines, split the remaining signed support into
   incidence-connected components and record sizes24-64. Any component with equal point
   incidence is an independently checkable trade; all components together give total size.
   Scout: fresh, cheap and positive-result friendly, but it mostly produces decomposable
   unions, not a classification. Correct the arithmetic: a same-sign collision gives
   coefficient ±2 (an integer multiset, not an ordinary simple trade); only opposite-sign
   collisions cancel. Discard/redirect same-sign collisions. Components are automatically
   separate trades because no support line crosses components. Finding a genuinely
   indecomposable simple trade beyond24 is much rarer than the model's 20%; odds <1% for a
   sub24 component should be read as already excluded by the capstone. Good secondary probe.

2. **Closest-cover component flips — asymmetric/new covers.** For known B-fixed covers
   s,t, write d=t-s as +1 on t\s and -1 on s\t, split the signed support into
   incidence-connected trades C, and set s'=s+d_C. Then Ns'=Ns=0 and s' is a binary
   100-line cover. The model ranks the other10079 covers by Hamming distance, inspects the
   nearest500, and notes a flipped cover with Bs'!=s' is outside the known B-fixed set.
   Scout: the strongest and most immediately actionable proposal. Two B-fixed covers give
   B-invariant d; B permutes the components. If any component is not B-stable, flipping one
   member of a B-swapped pair yields Bs'!=s', hence a genuine cover outside the known10080
   (assuming that list is exhaustive and all B-fixed), with direct load/B checks as
   certificate. Key correction: paired components each have trade volume at least24, so
   their total difference has Hamming distance >=96; the nearest500 may consist only of
   B-stable a24 switches. Enumerate all ~50.8M unordered known pairs with bitsets (or at
   least all distances>=96), not only the nearest500. If every component in every known
   pair is B-stable, or a flip is B-fixed, classify membership explicitly; negative is not
   a new-cover proof. Scout odds: very high chance the cheap pair census completes; a new
   non-B-fixed cover is plausible but conditional on existence of a swapped component,
   perhaps 20-35%, higher than most other routes because the positive certificate is tiny.

3. **E_- stabilizer screening.** Model claims non-known s has e=s-Bs in E_- and any
   nontrivial H=Stab(s) forces (E_-)^H!=0; then maximal-subgroup ranks plus orbit-restricted
   covers. Scout: as written the necessary condition is not sound for arbitrary H. h in H
   need not commute with B; h fixes s but h e=s-(hBh^-1)s, so e need not be H-invariant. The
   rank test is valid only for H contained in C(B) (then H and B commute and e is
   H-invariant), and trivial-stabilizer covers escape anyway. Do not use nonzero
   (E_-)^H to eliminate general stabilizers without re-proving that H centralizes B or
   passing to the subgroup generated with B and conjugates. Lower priority/needs repair.

4. **Proof-logged a23 partial-spread crosser.** Compute orbits/representatives of the16807
   tuples under the residual stabilizer (Stab(frame)); SAT-encode representatives, emit
   DRAT/LRAT for UNSAT, verify independently and record proof sizes. This could replace
   trust in the16.19B-node specialized backtrack by per-rep machine-checked refutations.
   Scout: worthwhile formal-verification pilot, convergent with DeepSeek#2. First verify
   the residual stabilizer actually has useful orbits; the normalization may already kill
   it. Proof-size blowup is the main risk; prototype one easy tuple and a proof-size
   estimate. Also the CNF encoding/crosser generator and normalization remain trusted unless
   formally checked. Scout odds: pilot likely useful diagnostic, full16807 LRAT run <20%.

## DeepSeek's four proposals (raw answer `deepseek.answer.md`; scout annotations)

1. **Spread-completion of a24 trades.** For known partial-spread a24 trade (R,A), exact-cover
   the remaining208 points by26 lines to get a full50-line spread S_R containing R, and
   likewise S_A containing A. Two spreads S_R,S_A partition all400 points; their signed
   difference cancels c common lines and is a trade of volume50-c. c<26 gives explicit
   volume>24 trade; c=0 gives explicit2-cover S_R union S_A. Scout: fresh, concrete and
   certificate-friendly; distinct from the active U24/U23 census (full-spread completions
   instead of24/23-line recovers). Limits: only spread-composable trades/covers are
   reached; exact covers may be empty or many; a >24 difference is often decomposable;
   c=25/26/24 must be reported as volume25/24/26 (critical capstone boundary). If a
   disjoint pair gives a2-cover, still need B-fixedness/orbit membership to establish new.
   Scout odds: completion diagnostic likely completes; new orbit low-moderate ~10%, new
   larger trade higher (30-50%) but likely decomposable.

2. **LRAT-certified a23 crosser refutation.** CNF encode the16807 fully-fixed homogeneous
   a23 tuples plus checked tuple generator; run proof-logging CDCL (CaDiCaL/FRAT->LRAT),
   benchmark one tuple then batch; independently check LRAT. This is essentially Muse#4;
   two independent models converge, good signal. Value is formal/independently checkable
   replacement for trusted custom backtracking; obstacles are proof blowup, encoding and
   reduction mismatch, generator trust. Pilot first, do not assume SAT proofs fit the582 s
   specialized search. Potential highest formal-verification payoff but heavy.

3. **B-minus code automorphism orbit census.** View C=ker_GF2(M0) as binary [196,84] code
   from the B-pair incidence reduction; compute Aut(C) (or geometric normalizer action),
   canonical-augmentation orbit census of codewords weights24-40, attempt integer
   sign-lifts to ker_Z(N). Orbits give exhaustive low-weight binary kernel list plus
   candidate trades/min-distance or S40 certificate. Scout: fresh algebraic alternative to
   round25 ISD, but verify conventions first: [196,84] follows from196 B-pairs and reduced
   rank112 only after quotienting fixed lines/scalars; mod2 binary words need not lift to
   integer signed vectors e=s-Bs and even lifted kernel words need not complete to binary
   covers. Low weight24-40 may still have huge orbit counts if Aut(C) small. Scout odds low:
   diagnostic/rank feasible, new cover <5%.

4. **B-pair meet-in-middle for covers disjoint from Y0.** Select100 of300 free lines with
   load2 at every point; split free-line B-orbits into balanced blocks, enumerate half
   families with point-load<=2, hash400-point load vectors and join l with2*1-l after
   fixed-line adjustment. Every join explicitly certifies a disjoint cover; exhaustive
   tables would certify none for that split. Scout: weakest. Half-state explosion and
   memory are severe; no symmetry reduction follows from B because every Y0-disjoint cover
   has trivial stabilizer, so a B-invariant solution is impossible and B-pairs only repackage
   the same exponential search. It is a novel enumeration layout but bounded/non-exhaustive
   at realistic memory; does not address the known trivial-stabilizer obstruction. Odds of
   decisive resolution within practical resources <5%; at most a benchmark on a smaller
   relaxed split.

## Scout ranking and bottom line

Both calls succeeded on their single attempts with timeout240: Muse52.87 s/275 words and
DeepSeek182.28 s/266 words. Raw prompt/NDJSON/stderr/metas/answers are saved here. No new
cover, trade, certificate or theorem was produced by scouting; model odds are uncalibrated
guesses and annotations above are scout assessment only. Ranking by tractability x upside:
(1) Muse#2 closest-cover component flips, with the all-pairs/distance>=96 correction—cheapest
possible decisive positive certificate for a genuinely non-B-fixed cover; (2) Muse#1 a24
sum-switch catalogue with same-sign-collision correction—cheap explicit trades beyond24;
(3) DeepSeek#1 spread-completion—fresh, concrete, may yield covers or larger trades;
(4) joint proof-logged/LRAT a23 pilot (Muse#4, DeepSeek#2)—highest formal-verification
value but uncertain proof cost; then lower-confidence DS#3 binary code orbits, Muse#3 E_-
screening (unsound as stated for non-centralizing stabilizers), DS#4 B-pair MITM Y0.
Recommend lead run (1) and (2) as bounded scratch probes first, and a one-tuple LRAT pilot.
