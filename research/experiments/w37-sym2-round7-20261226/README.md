# scratch/sym2-round7

Round7 root curation note: this tracked copy contains `README.md`, `REPORT.md`,
the compact `output/B_fixed_census_union.json` and `systems_m2_summary.json`,
and `src/` sources. Large raw `.sol`/logs/bin remain untracked scratch and are
deleted after curation. References to `systems/`, `logs/`, `bin/` below are the
original scratch work layout, not all shipped here.

Scratch-only round7 census of involution-invariant line-side 2-covers of W(3,7).
No tracked files changed, no commits. See [REPORT.md](REPORT.md) for full evidence,
tables, exact timeouts and honest incompleteness labels.

- `src/` — builders, copied tracked C enumerator, independent verifiers, CP-SAT/HiGHS probes.
- `systems/` — m2 line-side quotient dumps for A_a,A_b,B_pseudo,C_outer,D_class4 and B cubes.
- `logs/` — raw logs and `.sol` bitstrings; `out/` — machine-readable summaries/candidates.
- `bin/` — compiled own `quotient_search.exe`.

Headline: B_pseudo >=8894 distinct verified covers (6/7 cubes exhausted exactly =7280;
cube000 900s timeout gives >=1614). Old1428 all contained; 7466 new masks; profiles
H_A3548,H_B2680,Y0_type2666 only; min Y0 overlap5. A_a,A_b,D: CP-SAT210s UNKNOWN/0,
HiGHS MILP no incumbent (UNKNOWN).
