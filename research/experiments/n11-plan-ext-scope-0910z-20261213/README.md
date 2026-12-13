# n11 plan-serving worklist extension scoping 0910Z: minimum extension 26,757 rows (16,406 smaller than the recorded re-selection reference), attribution 26,742 keys / 258 unserved classes + 15 keys / 10 SERVED classes (7791 needs +1 row before its selection can close)

Follow-up to the 0830Z plan-alignment census edition
(`research/experiments/n11-coverage-census-planalign-0830z-20261213/`,
K2260), which established that the frozen update8 joint plan's
requirement R (31,859 required S5s) is only 16.0% addressable through
the current probe worklist. This kit scopes the structural next step
the 0830Z README recorded for the plan lane: a plan-serving worklist
extension. Read-only measurement over the same pinned inputs; no lane
is started, no verdicts are consumed, and the WIN/LOSS adjudication
remains with the chain owner. The standard 11x11 empty board and all
19 central-reply roots remain UNKNOWN.

## Method

`scripts/plan_ext_scope.py` (single deterministic pass, run twice,
all outputs byte-identical) joins the same three pinned artifacts as
the 0830Z plan-alignment run:

- probe-worklist.csv (63,758 rows; sha256 202992f5...)
- repaired-joint-plan-update8.json (frozen update8 joint plan; sha256
  b658290a...; canonical published copy at
  `research/experiments/n11-night-plan-update8-20261016/output/`)
- dependency-graph.json.gz (EXTERNAL, staged local copy of the repo
  file, sha256 54f9c364...; s5_masks 962,525 / s4_cost 34,949)
- the 0830Z census measured set (raw-done-snapshot parts,
  ledger-measured-rows parts, results-170th-kit.md,
  results-180th-shv.md; same pins as the census kit) - used only for
  the per-root WIN-broken selection counts.

## Results (output/plan-ext-scope-run.log, CSVs alongside)

1. **s5_masks index->key is injective** (962,525 indices, 0 duplicated
   "lo:hi" keys), so index-level and key-level addressability coincide;
   the 0830Z index-space settlement is now uniqueness-complete.
2. **Minimum plan-serving extension: 26,757 rows** (one new worklist
   row per plan-required S5 that has none today). The recorded
   2026-11-29 joint greedy re-selection reference needed 43,163 S5s
   (and changes the requirement itself), so the extension is 16,406
   rows smaller and keeps the frozen plan: on this axis "extend the
   worklist" dominates "re-select".
3. **Attribution (new refinement over the 0830Z reading)**: the
   26,757 keys split exactly into 26,742 keys from 258 unserved
   plan-selected classes + **15 keys from 10 SERVED classes** whose
   worklist rows do not cover all their plan-required children
   (overlap 0). Notably **class 7791 - cited by the 0830Z census as a
   "fully plan-aligned" queue class (56/56 plan-required rows) - has
   57 required children, so its selection cannot close through the
   current worklist alone: +1 row.** The other served gaps: 22095
   (+4), 21934 (+3), and 5160/11490/12857/13392/14338/16903/22925
   (+1 each). Conversely, 32 of the 290 unserved classes need 0 new
   rows: their plan-required children are all addressed via other
   serving classes' rows (cross-class coverage).
4. **Per-class costs** (output/plan-ext-classes.csv, 268 classes):
   summed 26,770 rows vs 26,757 unique (duplication 1.000x - the
   selected classes' required children are almost disjoint); min 1 /
   median 107 / max 115 rows; top: 18390 (+115), 24454 (+115),
   10957/11076/14213/14393/18833/20168/21042 (+114).
5. **Per-root extension cost** (output/plan-ext-per-root.csv):
   2,391 (root first=48) to 5,614 (root first=4) rows per root;
   selected classes per root 34-60 with served/unserved splits;
   WIN-broken selections per root 0-6 (root 48: 6, root 5: 5, root
   12: 5, root 49: 4, root 38: 3); LOSS-complete selections: 0
   everywhere (no selected class is fully measured LOSS yet).
6. **Cumulative cover curve** (cheapest-first root order): the first
   10 roots cost 17,527 rows (65.5% of the extension); roots 3 and 4
   add +0 (their unaddressed keys are fully shared with other roots'
   extensions); the last 5 roots add only 534 rows combined. A
   root-by-root extension is therefore nearly additive per root but
   heavily shared at the tail.

## Coordinator reading (measurement, not a verdict)

- A full plan-serving extension (26,757 rows) is the structural
  prerequisite for closing the frozen plan; it is cheaper than the
  recorded re-selection and does not change the requirement.
- If the extension is built incrementally, the cheapest-first root
  order (48, 5, 24, 38, 12, 0, 16, 49, 36, 26, ...) gives the earliest
  fully-addressable roots; note that roots 48/5/12/49 also carry the
  most WIN-broken selections, so they will need re-selection around
  the WINs regardless.
- The 10 served-class gaps (15 rows) are the smallest immediately
  actionable piece: adding them makes the "fully plan-aligned" queue
  classes (8816, 7948, 7791) genuinely closable through the worklist.
  The concrete rows are enumerated in output/plan-ext-served-gaps.csv
  (s5_index + key identify the exact worklist rows to add; the
  worklist itself remains the worklist owner's to extend).

## Reproduce

```sh
# stage the pinned inputs into input/ (sha256s above; the dependency
# graph is the repo file, staged locally, sha256-pinned in the script)
python3 scripts/plan_ext_scope.py   # writes output/, asserts all pins
# run twice; outputs must be byte-identical
```

Verdicts are NOT consumed; every number is a coverage/structure
measurement. The 11x11 empty board and all 19 central-reply roots
remain UNKNOWN.
