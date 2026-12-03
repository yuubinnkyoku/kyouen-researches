# n11 k314 worklist first-principles reproduction (2026-12-03, 89th host)

`output/worklist-facts-441-703.csv` — probe-worklist rows 441..703
(263 rows) extracted from the byte-exact reproduction of the
55th-host refresh against the k314-end chain cache.

Method (all on a host with no direct network and no compilers):

1. The joint S5 dependency graph was rebuilt from first principles
   with a faithful clone of the published build_dependency_graph.py
   and sha-verified inputs (opening-analysis b4a4c18e, ranking
   38a196d6, current-exact-s5.cache c469eff0, independent.py
   954d3a10, extra_replies_per_first=0). All seven published
   counts reproduced exactly; the rebuilt gz has the exact
   published size (16,001,318 bytes) and differs only in the gzip
   header mtime.
2. The published refresh-k314-end-fifty-fifth.py was rerun
   UNMODIFIED against the rebuilt graph and the logs-only rebuilt
   chain-k314-end.cache (81bd431e, script pin check passed), with
   pinned update8/board/policy/quarantine inputs. probe-worklist.csv
   reproduced sha `202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`
   byte-exact (63,758 rows); closure-classes 96140035 and
   per-root-coverage b7ba6fc1 also match; refresh-summary matches
   except the graph gzip-mtime sha field.
3. in_chain_* columns were derived by machine-checking each row's
   exact key against the r434-end chain state (1ba11d8e, 7,654
   rows). Verdicts: 1=WIN, 2=LOSS. Rows 435..438 are
   adoption-pending on top of r434-end (88th host log f901662b).

No verdict is adopted here; standard 11x11 empty board UNKNOWN.
All cache rows are pre-adoption scratch unless adopted by the
chain owner.

