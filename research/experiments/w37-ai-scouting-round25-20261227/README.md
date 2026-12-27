# Round25 AI scouting (task-116) — scratch only

No tracked edits and no commits by this scout. Everything new is under gitignored
`scratch/opencode-round25-ai/`. The runner is the tracked round17 script copied verbatim.
No mathematical search was run here: the only computation was two bounded model calls plus
hash/JSON metadata inspection. Model answers are unverified proposals, not certificates.

## Prompt and runner

- `prompt.txt`: 2,243 characters, 325 whitespace words, SHA-256
  `0087446855ced9edeaa46870c0ed1e8796628ff07e6be80fe48df64238e62ece`.
  It states the round25 frontier given by lead (conditional general trade lower bound a>=23;
  nonpartial a23 1650/1650 INFEASIBLE; partial a21/a22 excluded over 16807 tuples each;
  active partial a23 TARGET23 NN15 capstone and the a24 consequence; k82 B-minus candidate
  corrected to known-orbit transport; reduced ranks; bounded Y0 exact-cover/local-search),
  and asks for <=4 ranked fresh concrete finite computations with first computation,
  certificate/proof value, pitfalls and honest odds, answer <=350 words, no tools/essay.
- `run_one.ps1`: verbatim copy (4,118 bytes) of tracked
  `research/experiments/w37-ai-scouting-round17-20261226/run_one.ps1`, SHA-256
  `d7437fc0b7f0022bea8696b529fc7262d5b31ab8fba95337eede45a0b1f14d0c` for both source
  and copy. Command: `opencode run --standalone --auto -m <model> --format json`, prompt
  on stdin, timeout 240 s, extraction of only `type=text` events, cwd `work/`.
- Both calls launched concurrently at 2026-12-27 14:58:36 JST as background processes,
  each exactly once.

## Results

| tag | model | exit | timed_out | wall_sec | raw lines | text events | stdout bytes | answer |
|---|---|---:|---|---:|---:|---:|---:|---|
| muse | `opencode/muse-ember-1.1-free#max` | 0 | false | 53.90 | 3 | 1 | 3,397 | 2,352 bytes, 306 words |
| deepseek | `opencode/deepseek-v4.1-flash-free` | 1 | true | 242.10 | 1 | 0 | 305 | 0 bytes, 0 words |

Muse was a genuine successful generation: raw JSONL has exactly `step_start`, one `text`,
`step_finish`; raw stderr 0 bytes; no error events. Quota/service was therefore usable after
the overnight gap. DeepSeek's wrapper emitted only one `step_start` event (305 bytes), no text,
no finish, no error and no stderr, and was killed by the runner at the 240 s budget
(`timed_out=true`, `wall_sec=242.1`, runner metadata `exit_code=1`). This is a no-output
timeout, not a transport error like round24 and not a mathematical negative. No retry was
made (each model called once; timebox).

Artifacts for each tag: `<tag>.raw.stdout.jsonl`, `<tag>.raw.stderr.txt`, `<tag>.meta.json`,
`<tag>.answer.md`, plus wrapper capture `<tag>.runner.stdout.txt` / `.stderr.txt`.
SHA-256: prompt `0087446855ced9edeaa46870c0ed1e8796628ff07e6be80fe48df64238e62ece`;
muse raw stdout `f832205ee0f2b6efce1244a3f978ca1e64807c5432abd01259fe8449417dce7a`,
answer `6a49be8c69cf3795e3efd832284235c46b7efbea93d19200734aab9a90f8b2a5`,
meta `f0d4902804ecf426cfcdf19cb4d755d50c77d322dce68a6f27b3102713d07073`;
deepseek raw stdout `e1ee443ebc0636c06eaae598337729bf513cbe065d03d0bb0bc20d570d1d7c21`,
meta `160fc954f233fc63cb0d92842c226b8fa0f444156d7f37c12bd71c20ff46eec4`.
All stderr files and the DeepSeek answer are 0 bytes (empty SHA-256 `e3b0c442...b855`).

## Muse's four proposals (raw answer in `muse.answer.md`; scout annotations)

1. **Fixed-union partial a23/a24 census.** Given a known explicit a24 partial trade
   (R24,A24) with union U24 of 192 points, enumerate isotropic lines inside U24 and run
   checkpointed DLX exact covers: U24 by 24 pairwise-skew lines other than R24, and each of
   its 24 sub-unions U23 (delete one R24 line) by 23 pairwise-skew lines. First computation:
   line counts |ell subset U24| and |ell subset U23|. Any cover found is an explicit new
   partial trade (a24 sharing U24, or decisive positive partial a23); full enumeration
   classifies trades on that union only. Pitfalls: candidate-line explosion, quotient by
   Stab(U), and U23 may admit no 23-cover even when U24 has several 24-covers. Muse odds:
   50% U24 completes, 20% new a24, <5% a23. Scout: most concrete/tractable idea; need the
   tracked explicit a24 pair materialized and verify sides are pairwise skew.
2. **B-minus short codewords via information-set decoding.** On the 84-dimensional
   anti-invariant eigenspace Lambda = {e: e_Bi=-e_i, He=-8e}, seek short ternary codewords
   using Stern/Lee-Brickell ISD over F_p, then test whether some w lifts to a binary cover
   s. Certificate candidates: e=s-Bs, or a positively verified cover. Pitfalls: dim84
   search is huge; most codewords need not lift; weight convention must be stated (k=82 is
   support size = 41 selected swapped pairs, so Muse's "pair-weight 24" would be support
   48, not k=24). Scout: fresh algorithmic angle for a dead-ended CP-SAT search, but the
   answer's claim that a non-B-fixed completion is "provably outside the known span" is
   wrong if read as outside the known Sp orbit: k82 is already a known-orbit transport.
   Require positive orbit/transport classification, not only non-B-fixedness. Muse odds:
   15% weight-24 codeword, 5% new cover.
3. **Y0-disjoint orbital DLX with dynamic stabilizer branching.** On the 300 free lines
   solve Ns=2*1 by exact cover, but first compute Stab_Sp4(7)(Y0), its orbits on the 300
   lines, and the rank of E_-8 restricted to Y0 coordinates; branch orbit-wise under
   partial-choice stabilizers with checkpoints. A found s certifies a disjoint cover;
   only a completed canonical tree certifies fixed-Y0 nonexistence. Scout: round24's
   bounded capacity-2 search did not implement symmetry breaking (its REPORT lists it as
   future work), so this is a legitimate upgrade, but if Stab(Y0) is small/trivial pruning
   may be weak and the tree still explodes. Muse odds: 90% diagnostic, 10% resolution.
4. **spwalk transport cosets / move-difference lattice.** Build the graph of the literal
   10080 known B-fixed covers with elementary spwalk switches, union-find its components,
   and compute ranks/cosets of move differences in the 91-dimensional B-invariant
   eigenspace; locate k82 as sanity check. A nontrivial coset invariant would restrict
   transport by these moves. Pitfalls: moves may generate the full lattice; edge
   enumeration costly; and failure to connect by this move graph is not by itself proof
   of a new Sp orbit unless the moves are shown to generate all known-orbit transports.
   Scout: useful diagnostic/obstruction probe, weakest as a route to an actual new cover;
   k82 already showed the danger of treating non-B-fixedness as newness. Muse odds:
   30% invariant, 5% new cover.

## Bottom line

One of two calls succeeded: Muse returned four concrete ideas (306 words); DeepSeek returned
no text within 240 s. No evidence or certificate was produced here; all odds are the model's.
Scout ranking by tractability/upside for the requested frontiers: #1 fixed-union a23/a24
census, #3 Y0 orbital DLX, #2 B-minus ISD (with orbit-membership and weight corrections),
#4 spwalk cosets. DeepSeek contributed nothing to rank.
