# Determinism record — m=66-on-66 grind batch 1

- Canonical records contain no timings; the engine is deterministic (fixed iteration order, no randomness).
- Batch 1 was produced across 3 process runs (initial run + 2 resume windows of 285 s). Resume skips complete idxs; records append in canonical idx order.
- Page-level byte-identity: 3 independent re-runs — idx 10241–10999 (759 records), idx 30000–30799 (800), idx 80000–80799 (800) — are byte-identical (`cmp`) to the corresponding records of the batch output. An earlier independent page run (idx 10241–10999, executed before the batch) is also byte-identical to the batch slice and to the re-run.
- Census cross-check: every batch run recomputed the XR2 enumeration per idx and compared against the published census66on66 compact table: 89,797 rows compared, 0 mismatches.
- Integrity: 79,055 records, 0 duplicate idx, record sums equal engine summary (closed 5,884,592 / cyclic 0 / leaves 647,151,550), exact idx partition with the ≥1e6 stratum (overlap 0, union 89,797).
- A full second batch run was not executed (compute cost ~10 min); reproducibility is covered by the page-level byte-identity checks above.
