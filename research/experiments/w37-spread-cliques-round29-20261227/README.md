# spread-cliques-round29 (task-136)

Exhaustive fixed-axis 48-clique census of the 294 nonsingular self-adjoint maps
`φ_{a,b}(x)=a x+b x^7` over `F49`.

**Result: exactly 21 cliques, all already tracked (pack indices `0..20`): one
standard `S0` (index 8) and 20 nonstandard `[6,7,7,7,7,7,7]` cliques (indices
`0..7,9..20`). ZERO new spreads in this slice; no new disjoint-spread pair material.**

Evidence at a glance:

* 343 maps: 294 nonsingular (`b=0,a≠0`:48; each `b≠0`:41) and 49 singular. Exact
  rule: `b=0` singular iff `a=0`; `b≠0` singular iff `a∈b·μ8` iff `a≠0`, `-a/b∈μ8`.
* 294-vertex graph `G`, 37,023 edges, degrees `{251:168, 253:126}`. Edge iff
  `Δφ` nonsingular; three criteria (algebra, direct F7 determinant, geometric
  skew of tracked wplane lines) agree on all 43,071 pairs.
* Complement `H` is 7-partite by `b` (`48,41^6`) and is the disjointness graph of
  8-direction affine lines `D={(u,1):u∈μ8}`. A 48-clique must hit all `8·48=384`
  noncentral lines once: exact cover with 384 columns, 294 rows (row degree 8).
* Exhaustive bitset DLX: 21 solutions, 25,957 nodes, 1,627 dead ends, no cap.
  Independent Python bitset rerun: same 21 sets, same node/dead-end counts.
* All 21 mapped through the round28 certificate model to tracked wplane line
  indices with `L0=57`, `L∞=0`; each 50-line set validated to partition all 400
  points into loads `{1:400}` and equals tracked spread `0..20` one-to-one.
* Double count: 68,600 skew line pairs × local 21 / C(50,2)=1,225 gives **1,176**,
  exactly the tracked round6 complete total (which reports 0 disjoint pairs).

Files: `REPORT.md` full write-up; `results.json` machine-readable counts/hashes/
cliques; `cliques_lines.json` explicit 50-line lists for all 21; sources
`build_model.py`, `build_lines.py`, `exactcover.cpp`, `verify.py`; intermediate
`model.json`, `lines_model.json`, `lines_matrix.txt`, `graph_edges.txt`,
`vertices.txt`, `cliques_all.bin`.

Scratch only, about 0.85 MB, no tracked edits/commits. Reproduction commands are
in `REPORT.md` §6.
