# n11 first-child convergence (1240z, 2026-12-20): why some
class-11735 battery keys have identical df-pn node counts

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** This kit explains a measurement
  phenomenon (node-count collisions across distinct roots); it
  changes no WIN/LOSS adjudication. Adjudication is the chain
  owner's only.
- check.py / build.py not run (no repo checkout; n11-lane
  convention). PC unreachable (scheduled task).

## Finding

In the class-11735 battery (58 cost children, all LOSS(2) two-impl,
see `n11-11735-battery-0955z-20261220`), two pairs of DISTINCT
roots produced bit-identical gate node counts:

- 203505 and 407191: 1,580,948 nodes each (third: 1,754,322 each)
- 406893 and 382550: 1,989,139 nodes each (third: 2,224,593 each)

Cross-key node collisions in a two-impl-verified battery could be
mistaken for an engine defect (e.g. a TT/hash bug collapsing
distinct positions). They are not. The mechanism, verified by
direct DFS instrumentation:

**Criterion.** Two roots produce identical node counts iff
(a) their root move ordering selects the same first-explored
child AND (b) that child refutes the root immediately (the child
is LOSS at this AND root, so the solve of the root = the solve of
the single shared child). If the shared first child is WIN, the
root keeps exploring and the counts diverge.

Root ordering here: pris, then child legal-count ascending, then
canonical-key lex (lessB: b3,b2,b1,b0). The first child is cheap
to compute (a single legalFor enumeration per child), so the
criterion is a usable pre-computation: keys that will collide can
be predicted before any expensive solve.

## Evidence (all four shared-first-child groups in the battery)

| first child (canonical) | keys | root children expanded | gate nodes | collision |
|---|---|---|---|---|
| 67108864\|402669568\|268435457\|0 | 203505, 407191 | 1 / 1 | 1,580,948 = 1,580,948 | YES |
| 67174400\|268435456\|67109904\|0 | 406893, 382550 | 1 / 1 | 1,989,139 = 1,989,139 | YES |
| 81920\|268435456\|1072\|0 | 407001, 364477 | 9 / 7 | 2,278,996 vs 5,067,219 | NO |
| 65536\|2432696320\|1040\|0 | 382066, 70674 | 4 / 3 | 2,308,761 vs 3,441,781 | NO |

- `root_children_expanded` is measured by instrumenting exactProp:
  stones strictly increase along a DFS path, so every stones==6
  visited node is a direct child of the 5-stone root; the number
  of distinct stones==6 canonical keys is the number of children
  the root expanded before its verdict was decided
  (`scripts/root_children_count.js`, outputs in
  `output/rootchildren-*.txt`; the re-solved node counts match the
  published gate measurements exactly).
- rootChildren=1 means the single explored child decided the root;
  since all these roots are LOSS(2) AND nodes, that child is LOSS
  (refutation). rootChildren>1 means the first child was WIN and
  the root continued.
- Exactly 2 node collisions exist among the 58 keys (gate and
  third both), and exactly 2 shared-first-child groups have
  rootChildren=1. No other pair of keys shares a first child
  (54 distinct first-child positions over 58 keys).

## Files

- `scripts/predict_first_child.js` - computes each key's
  first-explored child from root ordering (no solve; one legalFor
  per candidate cell) and writes
  `output/firstchild-predictions-58.csv`; prints
  PREDICTED_COLLISION lines for shared-first-child groups.
- `scripts/root_children_count.js` - runs the full pinned
  exact-replay solve for one root and reports the root's expanded
  direct children (canonical keys + first-visit order) without
  writing the full DFS trace to disk.
- `scripts/trace_one.js` - full DFS trace dumper (one node per
  line; used in the discovery phase; large outputs, not published).
- `scripts/jsreplay.js` - pinned engine (sha256
  845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df),
  identical to the battery kit.
- `input/keys-11735.txt` - the 58 battery keys (same file as the
  battery kit).
- `output/firstchild-predictions-58.csv` - per-key first child
  (cell, legal, canonical key, terminal flag).
- `output/collision-census-58.csv` - per-key: measured gate/third
  nodes, first child, shared-first-child group, root children
  expanded (traced keys), observed node collision.
- `output/rootchildren-<kid>.txt` - child-count traces for the 8
  keys of the four groups.

## Why this matters (audit + cost)

- Audit: gate/third node-count collisions across distinct keys in
  this battery are benign and now fully explained; an auditor
  seeing 203505==407191 need not suspect a hashing defect.
- Cost (proposal, chain owner's judgment): the first child is
  computable in milliseconds. In future batteries, keys whose
  first child is shared with an already-measured key AND whose
  first child is LOSS-decisive (rootChildren=1 equivalence class)
  could reuse the sibling's measurement instead of re-solving,
  subject to a protocol change (verdict reuse across distinct
  roots). This kit only documents the mechanism; no protocol
  change is made here.

## Reproduce

```sh
node scripts/predict_first_child.js          # prediction CSV + collision groups
node scripts/root_children_count.js <lo> <hi>  # per-root expanded children
```

Both use only the pinned jsreplay.js engine and the published
keys file; node counts reproduce the battery gate measurements
bit-exactly (deterministic engine, fresh-cold TT).
