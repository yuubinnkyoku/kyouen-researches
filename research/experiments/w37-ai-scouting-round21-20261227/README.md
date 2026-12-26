# Round 21 AI scouting (task-96)

Scratch only; no tracked edits, no commits. Prompt and both model attempts were run on
2026-12-27 (JST) with the tracked round-19 `run_one.ps1` runner copied into each model's
work directory. The prompt is 291 words (1964 chars, SHA-256
`4b64851c04280995a7f7f58cd9d0822803dc37d5b42c8a14268486f8a576b5ff`).

## Attempts

| tag | model | command | timeout | wall | exit | text events | answer | status |
|---|---|---|---:|---:|---:|---:|---|---|
| muse | `opencode/muse-ember-1.1-free#max` | `opencode run --standalone --auto -m ... --format json` via stdin | 240s | 127.81s | 0 | 1 | 305 words / 2075 chars | **success** |
| deepseek attempt 1 | `opencode/deepseek-v4.1-flash-free` | same | 240s | 18.57s | 1 | 0 | empty | transport failure: `ETIMEDOUT: Unable to connect...` |
| deepseek attempt 2 (final files) | `opencode/deepseek-v4.1-flash-free` | same | 210s | 18.48s | 1 | 0 | empty | transport failure: `ETIMEDOUT: Unable to connect...` |

Attempts ran sequentially (the tool dispatcher started the second command after the first
finished). DeepSeek never reached generation: both failures were quick connection errors,
not the previous 241s generation timeout. Attempt 1's raw stdout was overwritten by
attempt 2; its start/end/wall/exit/error are recorded above from the captured tool output.
No further retry was made within the scouting timebox.

## Artifacts

- `prompt.txt` — prompt sent to both models (291 words).
- `muse/muse.raw.stdout.jsonl` — raw NDJSON stdout (3121 bytes, 3 events: step_start, text, step_finish).
- `muse/muse.raw.stderr.txt` — empty.
- `muse/muse.meta.json` — timing, hash, counts, extraction metadata.
- `muse/muse.answer.md` — extracted final text, verbatim 305 words.
- `deepseek/deepseek.raw.stdout.jsonl` — raw NDJSON stdout of final attempt (178 bytes; one error event).
- `deepseek/deepseek.raw.stderr.txt` — empty.
- `deepseek/deepseek.meta.json` — metadata for final attempt.
- `deepseek/deepseek.answer.md` — empty (no text events).
- `muse/run_one.ps1`, `deepseek/run_one.ps1` — copies of tracked round-19 runner (unmodified).

## Muse's four proposals (verbatim text is in `muse/muse.answer.md`)

1. **(C) Partial-spread a=20 exact backtracking.** Fix A1, use Stab(A1) on the 343 lines skew
   to it, backtrack A to 20 internally skew lines with B-completion pruning; certificate pair or
   exhaustive search log. Muse odds: 20% exclusion, 3% example.
2. **(A) Sp(4,7)-congruence classes of symmetric forms A / quadrics Q_A.** For each class form
   `S_t` of isotropic lines meeting Q_A in exactly t=1 or t=2 points; test 400x8 incidences,
   require |S_t|=100 and point degrees 2, then compare spectrum/Aut with known covers. Muse
   odds: 3% new, 25% known hit.
3. **(B) Y0-seeded Weisfeiler-Leman quotient pair-LP.** Aggregate selected dual points per cell
   (`x_i`) and selected collinear pairs per cell pair (`a_ij`), impose line-cell two-point/one-pair
   and degree constraints; rational LP, Farkas certificate if infeasible. Muse odds: 10%
   exclusion.
4. **(A) C4-character meet-in-the-middle on the repaired balanced C4 slice.** Fix each of 120
   short pairs; Fourier-split the equations by C4 characters and solve only components with
   <=24 orbits. Muse odds: 8% any cover, 3% new, <=12h.

## Independent scout assessment (model claims unverified)

Ranked by leverage/newness, with calibrated skepticism:

1. **Partial-spread a20 (C) is the most useful target.** It attacks the exact open gap left by
   the conditional a>=20 bound. The structural restatement is sound: partial-spread trade sides
   A,B are each 20 pairwise-skew lines, every point of the 160-point support lies on one A-line
   and one B-line, so the A-B intersection graph is 8-regular bipartite on 20+20 vertices. Fixing
   A1 is valid (Sp is transitive on lines; 343 lines are skew to A1), and a bounded exact search
   would either exhibit a trade or, if finished, exclude partial a20. Main pitfalls: the search
   tree of 19-tuples from 343 lines is enormous and `Stab(A1)` is large, so canonical symmetry
   breaking and strong partial meet-degree pruning are essential; lack of completion is not a
   negative. I would cap nodes/time, report only exhaustive negatives, and treat 20% exclusion
   as optimistic (my range ~5-15%); finding a trade ~1-3%. Run alongside, not instead of, the
   pending a20 nonpartial compact suite.
2. **Symplectic-congruence quadric families (A) are the freshest constructive idea.** If a
   complete list of congruence classes can be obtained cheaply, scanning S1/S2 is a genuinely
   different algebraic population from swapped/random covers and is cheap per class (400x8
   incidences, filter |S|=100 and degrees2). Pitfalls: deriving a proven-complete class list of
   symmetric forms under Sp-congruence (not GL-congruence) is nontrivial; `expect dozens` is
   unverified; a symmetric valid cover would by K3446 already be in the known orbit unless its
   Aut is trivial. New information is plausible only if a valid S_t has new profile/trivial Aut.
   Odds of new profile ~2-5%, cost perhaps 1-3h plus classification derivation; a low-cost
   side scan, not the main bet.
3. **Y0 WL pair-LP (B) is rigorous only if the quotient constraints are carefully proven to
   contain every integral Y0-disjoint cover.** A rational Farkas certificate would be an exact
   exclusion, which is high value, but pair-aggregated LPs typically admit fractional solutions
   and may be feasible even when the integral problem is empty. Validate the LP derivation on
   small known 2-covers/Y0 to ensure no integral solution is cut off; rational solving of the
   cell LP may be heavier than stated. My exclusion odds are lower than 10% (~3-7%); still worth
   a quick implementation because infeasibility is decisive and it complements, rather than
   repeats, the active local-neighborhood work.
4. **C4 character split is adjacent to an already active worker task (task-93, balanced C4
   slice), not a fully fresh route.** The Fourier/meet-in-middle formulation could be a fallback
   if CP-SAT enumeration stalls, but the condition `largest component <=24 orbits` is likely
   false for a dense orbit-incidence matrix; if it fails, the idea gives nothing. Only run if
   task-93 reports the slice still unresolved; priority is below 1-3.

Muse's ideas were generated from the prompt alone and none was computationally verified here.
No candidate cover, trade, LP certificate, or lower bound was produced by this scouting task.
