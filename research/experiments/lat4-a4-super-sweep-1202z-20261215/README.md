# lat4-a4-super-sweep-1202z-20261215 — A4/A4* superlattice family sweep + K2395 independent re-verification [fast lane s11]

## What this is

Three things in one kit, all pure JavaScript (Node), no dependencies,
exact integer/rational arithmetic with every product guarded
(`assert |a*b| < 2^52` makes float multiplication exact), deterministic
(fixed LCG, no time, no other randomness), sha256 self-tested:

1. **(A) K2393 12-lattice repro with the corrected on-set window.**
   The K2393 kit's on-set window was centered at `num/den` instead of
   the true center `c* = 2D*num/den` (the K2395 correction; proof
   sketch in the script header). With the fixed window all 12
   published rows reproduce exactly, including the **retracted D4G
   row** `ach = {2,4,8,16}` (K2395 correction confirmed by
   independent re-derivation).
2. **(F) K2395 independent re-verification.** All **732 published
   superlattice rows** (Z4/D4 parents, index m in {2,3,4,5}; CSVs
   `lattices-m234.csv`, `lattices-m5.csv` of the K2395 kit) are
   re-computed from scratch by this kit's own enumeration + census:
   per-lattice `ach`, `f_vector`, `rho2`, `detGram`,
   `relevant_count`, `cstar_equals_relevant`, `cell_types` all
   match (732/732), the aggregate hard checks match
   (`ach_union`, per-value hit counts, cstar-all), and the
   published witness examples re-verify in this kit's window
   (on-set size, `min == R^2`, and the `R^2 = |c|^2/(2m)^2`
   convention). This closes the reproducibility gap left by the
   half-published K2395 kit (its script/README/MANIFEST were never
   pushed; its output is now independently confirmed).
3. **(C/D) NEW: complete superlattice family sweeps for the A4 and
   A4\* parents.** For each parent P in {A4, A4\*} and each index
   m in {2,3,4,5}, **all** superlattices L ⊇ P of index m are
   enumerated via the S1 correspondence (order-m subgroups of
   (Z/m)^4; counts 15/40/155/156, each verified against the
   closed-form subgroup counts: cyclic (m^4−m^{4/…} elements of
   order m)/φ(m), plus for m=4 the 35 Klein subgroups =
   2-dim subspaces of F_2^4; 155 = the index-4 HNF count) and
   census-computed: **366 lattices per parent, 732 new lattices**,
   each with certified `ach(L)` (L1–L4 as in K2393), L-normalized
   `rho2_L`/`detGram_L`, full cell-type inventory, and witnesses
   (true-L center `c = x/xd` in the parent ambient space, true
   `R^2 = |c|^2`, on-set as ambient integer vectors over
   denominator `scale`).

## Headline results (details in item K2399)

- **{11, 13, 14, 15} are realized by NONE of the 732 A4/A4\*
  superlattices** (rank-4 open values stay open; combined with
  K2395's Z4/D4 sweep, 1464 superlattices over 4 parents, none
  achieves 11/13/14/15).
- Family unions: `ach` values achieved by the A4 family = by the
  A4\* family = **{2,3,4,5,6,7,8,9,10,12}**. Notably **16 is not
  achieved** by either family (Z4/D4 families did achieve 16), and
  **10 is achieved** (45 A4-m4 lattices, 6 A4\*-m5 lattices) —
  superlattice-family witnesses for 10 ∈ ach(4) beyond K2393's
  A4-hypersimplex and ZPYR witnesses.
- 7 ∈ ach(4) gains 160 new superlattice-family witnesses (e.g.
  A4-m3c-00: c = (14,−31,14,9,−6)/45, R² = 98/135, on-set 7).
- 4 cell types not present in the K2393 or K2395 inventories:
  (6,15,18,9), (8,18,17,7), (9,20,18,7), (9,24,24,9).
- Anchor consistency: A4\* itself appears in the A4 sweep as
  A4-m5c-100 (gens (1,2,3,4)) with ach = {2,3,4,5},
  f = (120,240,150,30), rho2 = 2/5, detGram = 1/5 — exactly the
  K2393 A4s row (hard check).

## Disclosed changes vs the K2393 core

1. **Window fix** (correctness, from K2395, re-derived here):
   the on-set window center is `c* = 2D*num/den`, not `num/den`.
2. **Speed-only preskip** in `verticesOf`: 4-subsets whose first
   three points have rank < 3 cannot yield a vertex; skipping them
   cannot change the output. Result-equivalence is verified
   empirically by the 12-lattice repro and the 732-row K2395
   cross-check (this kit = the first full-window-correct
   re-verification of that data).
3. **Resumable sweep/assemble driver** (environment, not
   mathematics): the sandbox caps one bash call at ~300 s and kills
   background processes between calls, so each run is a sequence of
   `sweep` chunks appending one JSON line per lattice to
   `<rundir>/results.jsonl` (re-invocation skips done names;
   a SIGKILLed append can leave at most one torn tail line, which
   is detected and dropped), followed by one `assemble` invocation
   that re-verifies the completed file and writes the canonical
   outputs. Per-chunk certification failures are folded into
   per-item records (`item_check_failures` must be 0 for every
   row), so no certification can be lost across chunk boundaries.

## Determinism / receipts

Three independent runs (sweep chunks + assemble each):
`results.jsonl` byte-identical across runs
(sha256 67c23ab58fea6b34013bcb1003f3da9e8f2cbce0df7f2df654089a44b062c16b),
`a4super-log.json` byte-identical
(sha256 9cff4f55e2eebfef428193b625e3fa57f9446a8d4f77d0fd1e7117718587b6c8),
CSVs byte-identical. `run{1,2,3}.log` are canonical deterministic
reconstructions from `results.jsonl` (they differ only in the run
number in the header line); the raw chunked progress logs with
wall-clock timings are not published. `results.jsonl` itself
(~971 KB per run) is not published; it is regenerated by
`node scripts/lat4_a4_super_sweep.js sweep <rundir>` and its
sha256 is recorded in each receipt. checks=7485 failures=0 per
assemble (plus per-item certification inside every sweep chunk;
total item count 1476 = 12 repro + 732 cross + 732 new).

## Scope (epistemic)

- Each lattice's `ach(L)` is certified universal **on that lattice**
  (L1–L4 as in K2393). The family statement "{11,13,14,15} not
  achieved within the A4/A4\* index-≤5 superlattice families" is a
  **finite completed census** over 732 fully enumerated lattices
  (family completeness = S1 + subgroup counting, hard-checked),
  NOT a universal claim about rank-4 lattices.
- 11×11 empty board: UNKNOWN (unchanged). No verdicts consumed.
- check.py / build.py not run (no repo checkout; fast-lane
  convention, disclosed). PC unreachable (scheduled task).

## Files

- `scripts/lat4_a4_super_sweep.js` — the whole kit (header comments
  document the two disclosed core changes and the driver).
  Usage: `node scripts/lat4_a4_super_sweep.js sweep <rundir>` and
  `node scripts/lat4_a4_super_sweep.js assemble <rundir> <runidx> <outdir>`.
- `output/a4super-log.json` — summary log: repro12, K2395 cross
  aggregates, per-m family summaries, value-hit tables, anchor,
  witness examples (k = 7, 9, 10, 12).
- `output/lattices-a4.csv`, `output/lattices-a4s.csv` — per-lattice
  rows (same column scheme as the K2395 CSVs: name, parent,
  index_m, gens, kind, ach, f_vector, rho2, detGram,
  relevant_count, cstar_equals_relevant, cell_types).
- `output/run{1,2,3}.log/.err`, `output/receipt-run{1,2,3}.txt`.
- `MANIFEST-sha256`.
