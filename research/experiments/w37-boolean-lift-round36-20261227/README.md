# boolean-lift-round36 (task-170)

Exact Boolean elementary-symmetric lift of W(3,7) line-side 2-covers.
See `REPORT.md` for results and limits; scripts in `scripts/`, evidence in
`results/` and `results/runs/`.

Headline: `(e1,e2,e4)=(0,1,0)` iff degree 2 pointwise; with weight 100, `e2=1`
alone is already exact.  Tseitin CNF + exact cardinality was built and solved in
bounded arms; 2 distinct validated models (literal `known1428` H_A and Y0, the
latter spwalk-hits `known1428` at step 115394), both known.  No new cover found;
all other arms time out without UNSAT.  ~0.30 MB scratch only.
