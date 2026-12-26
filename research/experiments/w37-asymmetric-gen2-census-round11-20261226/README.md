# asym-gen2-round11 — scratch-only exact Aut census of gen2 m4 covers (task-47)

Read `REPORT.md` for the full bottom line, tables, validation and limits.
`census_summary.json` is the authoritative machine-readable summary.

**Headline (all exhaustive complete, both line graph and coloured incidence graph):**
11,524 gen2 masks; orders `{1:1646, 2:8382, 4:1296, 6:54, 8:146}`; line vs bip agree 11,524/11,524.
Trivial stabiliser = **1,646 masks = 823 pairs = 24 profile classes**: 598 masks in 14 NEW-ONLY
classes (`22,23,50,51,56,57,83,85,119,120,122,123,125,126`) + 1,048 masks in 10 round9-profile
classes (`16,17,18,19,34,35,38,39,40,41`). All 147 profile classes are homogeneous in Aut order
on both graphs; all 5,762 complement pairs have the same order on both members.
New exact orders beyond round9's {1,2,4}: six known-profile-match classes with order6 (54 masks)
and four NEW-ONLY classes with order8 (146 masks).

**Evidence / validation:**
* C exact port of tracked custom IR validated against tracked round10 on 1,670/1,670 masks
  (count, complete, nodes both graphs identical).
* Tracked Python IR run on all 1,510 NEW-ONLY masks (663.5 s, 16 workers): 1,510/1,510 agreement
  with C on count, complete, nodes and exact orders both graphs.
* 24 trivial-class witness JSON files, each independently directly confirmed by the tracked Python
  enumerator (24/24 identity only both graphs, matching nodes) and C; root NetworkX confirms mask0.

**Quick files:**
* `census_summary.json`, `census_gen2_all.tsv`, `witnesses/index.json`, `witnesses/class*.json`
* `trivial_gen2_hex.txt` (all 1,646), `trivial_gen2_aut.jsonl.gz` (lines + both Aut records)
* `REPORT.md` (methods, reproduce commands, limits)

Scratch-only; tracked files untouched; ~17 MB.
