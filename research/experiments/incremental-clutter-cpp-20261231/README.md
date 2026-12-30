# Phase 54 finite residual C++ full-SG comparison
Source checkout f071546e. Reproduce with:
```sh
python extract.py /path/to/repo > source.sha256
g++ -O3 -std=c++17 bench.cpp -o /tmp/p54-bench
/tmp/p54-bench fixed27.txt holdout36.txt fresh36.txt new36.txt > validated-results.txt
python summarize.py validated-results.txt > validated-summary.md
g++ -O1 -g -std=c++17 -fsanitize=undefined -fno-sanitize-recover=all bench.cpp -o /tmp/p54-ubsan
/tmp/p54-ubsan fixed27.txt holdout36.txt fresh36.txt new36.txt >ubsan.txt 2>ubsan.stderr
```
Input format: first line count; each row group id, n, m, followed by m decimal bit masks. New group converted from source JSON rows with group id 0. Input parser rejects unary/empty/out-of-range masks, rank >4, n outside 0..31, missing rows or extra tokens. Although masks support up to 31 labels, the dense direct baseline has exponential allocation; do not run on large boards. Frozen fixture max n=20.
Methods 0/raw: incident-edge checks and hash memo; 1/core: K8168 cross-containment; 2/direct: adaptation of K8122 pair-mask/higher-edge direct-array loop to full mex (not original P/N short circuit). No imported timing comparisons. All methods start at empty selection, no extra overlays or preloaded cache, independently initialized per fixture. Root and root+children timed separately. Raw traversal enumerates legal states; exact all-state comparison and initial root comparison precede timings with separate objects. Seven repetitions, method order rotated, setup included, same fixture order within repetition. Results timings are medians over the entire collection, not per case; sub-millisecond groups are sensitive to noise. Old results predate additional validation; validated-* is final. UBSan completed with zero stderr. No claim outside these finite fixtures.

## Independent parent replay
Source hashes matched all four original fixtures and byte-for-byte extraction. Parent g++14.2.0 `-O3 -std=c++17` replay produced the same all-state audit counts; timings in parent-summary.md. Full-SG dense direct comparator is an adaptation of the K8122 occupancy loop, not the original P/N early-stop mode or a claim of the strongest global solver. In parent replay new36 root setup-inclusive median raw hash/core/direct = 0.946/1.266/0.368 ms, root+children = 0.947/2.159/0.353 ms. Core is slower in all eight cells in both paired runs although memo keys are substantially fewer. Do not adopt by default on these small cases.

Independent Python uses checks against *all* forbidden edges at every candidate, not the indexed incident loops. Generate C++ raw state table outside the repo and compare every item:
```sh
g++ -O2 -std=c++17 state_dump.cpp -o /tmp/p54-state-dump
/tmp/p54-state-dump fixed27.txt holdout36.txt fresh36.txt new36.txt > /tmp/p54-state-dump.tsv
python compare_all.py /tmp/p54-state-dump.tsv | cmp - compare_all.txt
python independent.py | cmp - independent.txt
```
Table SHA-256 7488cb3f999b610f93567153bc424632b57e1bda0c4f40b9a35bd23ac726d20a. Exact key/value agreement for every 21,757 legal state in 135 roots, 63,160 legal transitions; no reliance on an aggregate checksum alone. `compare_all.py` separately verifies the table's complete state key set. The C++ audit compares all raw states against direct and core. Memo states are 8,750 core vs 21,757 raw (59.8% fewer), not visitation or timing equivalence. The finite evidence cannot imply improved asymptotic time, early-game 11×11 P/N, or speed relative to an optimized P/N short circuit.
