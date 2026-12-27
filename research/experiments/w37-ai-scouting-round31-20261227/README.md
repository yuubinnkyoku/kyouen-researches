# Round31 AI scouting — root-curated final answers

Both models were queried once concurrently through the tracked round17 runner (`timeout240`). Both returned exit0 with no retry and no tool calls/errors. Session-observed run metrics:

- Muse (`opencode/muse-ember-1.1-free#max`): exit0, wall **49.25 s**, **274 words**, four proposals.
- DeepSeek (`opencode/deepseek-v4.1-flash-free`): exit0, wall **179.01 s**, **225 words**, four proposals.

This directory is a **root-curated salvage of the final answer text only**, stored directly from the session-visible outputs. The worker's raw stdout/meta/runner logs had been in gitignored scratch and were removed during round31 cleanup before being copied here; no raw stream or raw SHA is claimed for this directory. Metrics above are from the scout's completion report, not recomputed hashes.

## Proposals and scout verdicts

**Muse**

1. **Cross-cancelling amalgam a28+a20→a42.** Scout found a stated arithmetic error: three opposite-sign cancellations give `a=48−3=45`, not42; a42 needs `c=6`. Not implemented.
2. **Three-cover Venn switch.** Under-specified “128 region reassignments”; not implemented.
3. **Four-block complement extension.** Vacuous as stated: a nonempty 4-line equal-incidence block would be a size4 trade below the conditional minimum-trade bound. Not implemented.
4. **C5/C7 orbit-union covers.** Low-odds invariant ansatz; not implemented.

**DeepSeek**

1. **Asymmetric orbit census.** Sound high-cost idea: trivial-stabilizer hits would be new; canonical augmentation huge. Not implemented round31.
2. **Fixed-Y0 boxed Graver/E0 extraction.** Boxed-move lemma correct but intermediate covers can always overlap Y0, so a complete move list would not prove E0 absence. Not implemented.
3. **Overlap recombination / third completions of known pairs.** Sound; related to the ordinary cover-difference catalogue completed as K3542, but third completions not exhaustively solved.
4. **a25+a25 cancellation to non-S0 sizes29–41.** Conditional on min24, a genuinely new size29–41 trade would be indecomposable; orbit large. Not implemented.

## Actual round31 discoveries

The main positive breakthrough — the analytic `a=42` restricted S0-contained trade family `c=0,2,5` (K3541) — came from the corrected direct-model workers, **not from these AI proposals**. The ordinary-trade explicit catalogue (K3542) and target19 DRAT closure (K3543) were likewise separate worker tasks. No AI proposal was promoted as a result claim; the two answer files are kept for provenance of ideas and pitfalls only.
