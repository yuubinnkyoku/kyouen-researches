# Round28 AI scouting (task-132) — scratch only

No tracked edits and no commits by this scout. Everything new is under gitignored
`scratch/opencode-round28-ai/`. The runner is the tracked round17 script copied verbatim.
No mathematical search was run here: the only computation was bounded model calls plus
hash/JSON metadata inspection. Model answers are unverified proposals, not certificates.

## Prompt and runner

- `prompt.txt`: 2,957 bytes, 393 whitespace words, SHA-256
  `b60069002124bcab8de08355201c3237ecbdd480ce5bf5903e19c2af78bed454`.
  It gives the round28 frontier from lead: minimum trade volume exactly24 conditional
  computationally (a>=15 strict bound; all trades a<24 excluded conditional; nonpartial a23
  infeasible; partial-spread homogeneous fully-fixed 16807 tuples exhausted and ALL 16807
  normalized tuples individually DRAT VERIFIED by drat-trim with RAT core0, xz proofs
  357.8MB, ledger tracked); all partial-spread a20–a23 = 67,228 rows independently reproduced
  by a separate enumerator with zero mismatches; no capstone formal proof beyond these DRAT
  certificates. New negatives: known a24 fixed-union U24/U23 census found no extra;
  orbit-wide component flips over known 10080 covers checked exhaustively for negative literal
  10080 and on a 26k nonB-fixed sample; Y0 HiGHS MILP reached 11 runs, timeouts, elastic62
  near-solution. Active round28 explicitly excluded: DRAT extension to all a21 and a22 proofs;
  spread-completion of explicit a24 trades to spreads (volume>24 trades / possible c0
  2-covers); internal spread-pair census of known 10080 covers and disjoint partner search.
  Earlier tried/dead schemes and round<=27 proposals were listed to avoid repetition. The ask:
  <=4 NEW ranked concrete ideas on genuinely new asymmetric non-B-fixed 2-cover construction,
  fixed-Y0 E0 routes, trade classification a>=25, or rigorous/independently checkable proofs
  beyond DRAT, each with exact object, first finite computation, certificate/proof value,
  pitfalls and honest odds, answer <=350 words, no tools/essay.
- `run_one.ps1`: verbatim copy (4,118 bytes) of tracked
  `research/experiments/w37-ai-scouting-round17-20261226/run_one.ps1`, SHA-256
  `d7437fc0b7f0022bea8696b529fc7262d5b31ab8fba95337eede45a0b1f14d0c` for both source and copy.
  Command: `opencode run --standalone --auto -m <model> --format json`, prompt on stdin,
  timeout240 s, extraction of only `type=text` events, cwd `work/`.
- Both models were launched concurrently at 2026-12-27 17:19:10 JST as detached background
  processes, once initially. Muse completed on its first attempt. DeepSeek's first attempt
  timed out at 240 s; the one allowed retry was launched at 17:24:07 JST and failed on
  transport after 8.37 s. No further retries were made.

## Results

| tag | model | attempt | exit | timed_out | wall_sec | raw lines | text events | stdout bytes | answer |
|---|---|---:|---:|---|---:|---:|---:|---:|---|
| muse | `opencode/muse-ember-1.1-free#max` | 1 | 0 | false | 163.68 | 3 | 1 | 3,657 | 2,585 bytes file, 2,583 chars, 312 words |
| deepseek.attempt1 | `opencode/deepseek-v4.1-flash-free` | 1 | 1 | true | 240.72 | 1 | 0 | 305 | empty (0 bytes) |
| deepseek | `opencode/deepseek-v4.1-flash-free` | retry | 1 | false | 8.37 | 1 | 0 | 178 | empty (0 bytes) |

Muse is a genuine successful generation: raw JSONL has exactly `step_start`, one `text`,
`step_finish`; raw stderr 0 bytes; no error events. The text event is 2,582 chars; the
answer file has 2,583 chars (trailing newline), 312 words, obeys <=350 words and has exactly
4 ranked ideas. Its meta SHA-256 is `63d5ab1520abb0ad78419c06c51fae6a972bc31ac329805597b00473cf242`.
Its raw stdout SHA-256 is `4a5ef0ddf3413c612cd5f8bff25494c4a4cf04f04c707bde42b7ed2438df660d`;
answer `08bdde9150c8f7676287ed6e5b0822863c151574c2f79e750a5d368cdb4cb3aa`.

DeepSeek attempt1 (archived as `deepseek.attempt1.*`, runner pid 12232): started
2026-12-27T17:19:11.7739382+09:00, ended 17:23:12.4987214+09:00; raw JSONL contains only one
`step_start` event with session id `ses_d496aeabaffeEAXWZD23rVKD9v`, no text, no error event;
stderr 0 bytes; answer file empty. Meta SHA-256
`11801494ce45cf079278b585f8ae569f9c7b866d96c21b2df21b331dfb1187c5`, raw stdout
`a8a98d0efe6dd9724d9d5723f17485550f9a0f50e7644896634d21796267075b`.

DeepSeek retry (files without attempt suffix, runner pid 22192): started
2026-12-27T17:24:10.8487918+09:00, ended 17:24:19.2208331+09:00; raw JSONL is a single
`type:"error"` event: `Transport: ETIMEDOUT: Unable to connect. Is the computer able to
access the url?`; stderr 0 bytes; answer file empty. Meta SHA-256
`0b6c9e0fa6b0040277e3d3ec1f0b13c8420c8c82dad5b5dad9df642b2d5f1e24`, raw stdout
`bb53fe81b298be02fac9b7b24295adc3b0cd0708bc3afd7848d8b3139dd7e389`. Thus there is no
DeepSeek proposal set this round; both failures are CLI/transport side, not length or content
rejections. Metas record exact start/end, hashes, counts and errors. Both model stderr files
and all runner stderr files are 0 bytes (empty SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`). Per-tag artifacts:
`<tag>.raw.stdout.jsonl`, `<tag>.raw.stderr.txt`, `<tag>.meta.json`, `<tag>.answer.md`, plus
detached-wrapper captures `<tag>.runner.stdout.txt` / `.runner.stderr.txt` / `.runner.pid`.
`git status --short` showed the same 18 pre-existing modified CSV entries before and after;
scratch is ignored (`git status --short --ignored -- scratch` shows `!! scratch/`) and no
tracked file was touched.

## Muse's four proposals (raw answer `muse.answer.md`; scout annotations)

1. **Extendable partial-spread moment proof.** Object: R subset Desarguesian spread S0 in
   F49^2, |R|=a, A-lines graphs x->a_i x+b_i x^7, b_i in F7, after choosing L0,Linf notin R.
   First computation: exact F7/F49 linear algebra: power sums over u in mu8 give
   sum b_i^j=0 for j=1..6, hence n0 == a mod7, n_{s!=0} == 0; a genuine trade forces n0=0,
   so 7|a. Thus extendable a=25,26,27,29,... excluded; a=28 reduced to 126 b-count patterns
   (n0=0, 7|n_s), then impose k<=7 moments (M_{s,1}=0 etc.). Certificate: human-checkable
   Vandermonde/DFT proof, no SAT. Pitfalls stated: unextendable R (as a24 examples) escapes.
   Odds: 95% non-multiples formalized; 40% extendable a28 settled.
   Scout: the most targeted genuinely new idea here, directly relevant to active
   spread-completion rather than a repeat of a24 sum-switch/nearest-cover work. It is an
   arithmetic obstruction, not a construction. Do not trust the stated derivation yet: the
   graph parametrization of the A-lines, the mu8 power-sum identities over F49, and especially
   "genuine trade forces n0=0" must be checked by hand against the known a24 positive examples
   and the a23 crosser definitions. If valid it cheaply rules out every extendable trade whose
   size is not a multiple of 7 and collapses a28 to a 126-pattern finite check; unextendable
   trades (including the explicit a24 examples if they are such) remain untouched. Narrow but
   high proof value per unit work.

2. **Full spread-orbit disjoint pairs.** Object: Desarguesian spread S0 in 400 lines,
   G=PSp4(7), orbit O=G.S0. First computation: GAP stabilizer of S0 (degree 400), coset
   representatives, hash all 50-sets; build graph with edges = disjoint spreads; list pairs,
   test Bs!=s and not among known 10080. Certificate: explicit 100 lines with all point loads
   2; orbit completeness from [G:Stab]. Pitfalls admitted: orbit size/GAP cost unknown; pairs
   may all be known/B-fixed; completeness for all spreads needs classification. Odds: 30%
   orbit completes; 20% new non-B-fixed cover.
   Scout: essentially a re-proposal of the round27 disjoint-spread-pair census and adjacent
   to active round28 internal spread-pair/disjoint-partner search and round26
   spread-completion; only the full G-orbit instead of known-cover-internal spreads is new,
   and that orbit size/stabilizer computation is unbounded here. A union of two disjoint
   50-line spreads is directly checkable, but decomposable covers only; orbit members may be
   transports of known covers. Low freshness, low priority unless lead confirms the active
   census does not already range over the Desarguesian orbit.

3. **Lean kernel replay of a23 DRAT rows.** Object: W(3,7) regenerated in Lean from the
   F7^4 symplectic model; 16,807 normalized crosser tuples. First computation: bitset DLX
   no-completion checker, `#eval checkAll=true`, timing; then kernel `decide` reflection
   theorem. Certificate: Lean-kernel proof with no trust in SAT/drat-trim or the input
   incidence matrix. Pitfalls stated: kernel Nat/bitwise slowness, proof-term blowup, DLX
   soundness formalization effort. Odds: 50% a23 replay; 25% extend a20–a22.
   Scout: genuinely different proof-trust route beyond DRAT and not in the prior lists. It
   is an independent foundation check, not new mathematics: it replays already DRAT-verified
   a23 homogeneous partial-spread tuples, so it cannot by itself extend coverage to a>=25,
   nonpartial trades, or asymmetric covers. Formalizing W(3,7), DLX correctness and a
   reflection theorem is heavy; a bounded pilot should replay one tuple or a tiny slice first
   to measure kernel reduction cost before promising all 16807. Medium priority for rigor if
   lead values a second trusted base; low direct discovery odds.

4. **Symmetric-map clique census through a fixed pair.** Object: nonsingular self-adjoint
   maps L_{a,b}(x)=a x+b x^7 (a in F49, b in F7; 294 maps) for decomposition L0+Linf. First
   computation: graph edge iff delta_a+delta_b u !=0 for all u in mu8 (disjoint graphs);
   enumerate 48-cliques with bitset Tomita branch-and-bound. Certificate: clique lists plus
   finite-field singularity criterion, independently verifiable; G-translates supply
   disjoint-pair candidates beyond item2. Pitfalls stated: clique explosion; slice covers
   only spreads containing L0,Linf. Odds: 40% census completes; 15% exotic spread/pair beyond
   item2.
   Scout: a bounded positive-construction probe for new spreads through a fixed pair, and
   distinct from round27's symmetric-matrix fibre trade census (here spreads are 48-cliques
   in a 294-vertex disjointness graph, not trade fibres). Validate the 294-map count, the
   self-adjoint/graph condition, and whether fixed L0,Linf lies in a known stabilizer; even a
   complete list gives only spreads containing that pair and still needs disjoint-pair and
   non-B-fixed filtering. Tomita enumeration may be tiny or explosive; medium-low priority.

## DeepSeek

No proposals: attempt1 stalled at `step_start` until the 240 s kill; the single retry failed
in 8.37 s with a transport ETIMEDOUT and produced only an error event. Raw attempts and metas
are preserved as documented above, with empty answer files. No third call was attempted.

## Scout ranking and bottom line

Only Muse returned an answer (one successful call, 163.68 s, 312 words, four ideas);
DeepSeek contributed no usable output this round. Raw prompt/NDJSON/stderr/metas/answers
(including both failed DeepSeek attempts) are saved here. No new cover, trade, certificate
or theorem was produced by scouting; model odds are uncalibrated guesses and annotations
above are scout assessment only. Ranking by tractability x upside:
(1) Muse#1 extendable partial-spread moment proof—cheapest targeted new arithmetic idea,
directly useful for active spread-completion if its algebra survives hand verification on
known a24 examples; (2) Muse#3 Lean kernel replay—only genuinely independent proof-trust
idea beyond DRAT, but replays already-verified a23 and is formalization-heavy; (3) Muse#4
fixed-pair symmetric-map clique census—concrete bounded search for exotic spreads through a
fixed pair, limited slice and uncertain clique blowup; (4) Muse#2 full spread-orbit disjoint
pairs—mostly repeats active/prior spread-pair/spread-completion work with an unbounded orbit
precomputation. Recommend lead first validate Muse#1's moment identities on the explicit a24
trades (cheap hand/exact-linear-algebra check), and treat the other three as secondary;
do not launch broad Desarguesian-orbit or GAP stabilizer work without a size estimate.
