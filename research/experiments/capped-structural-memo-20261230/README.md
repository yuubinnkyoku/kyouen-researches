# Exact 4 KiB memo fallback: associativity control, factored tags and capped structural layout

## Question

Compare three exact ways to store normal-play P/N on the same finite downward-closed placement game: a small set-associative occupancy table, a bucket plus a lossless quotient tag, and a memory-first policy using a pair-clique mixed-radix address. The budget here is **at most 4,096 bytes of logical memo slot payload**, not total RSS (CSR edges and order, vector metadata, call stack and source input are extra). One orientation/game/cache per case; fresh setup, solve and teardown included, input/oracle excluded. Tested n≤20 only. No production changes or long unknown-board search.

K8132 already establishes a bounded full-tag cache with on-demand retrograde N seeds at every immediate predecessor of a proved P. Phase46 already establishes clique mixed-radix direct addressing, incremental address addition/subtraction, and contiguous incidence compilation. We reuse those results and exact sources (pinned input.sha256 and Phase46 prepare.sh). This study is a **same-budget timing control and practical memory-limited encoding**, not a new general game, associativity or information-theoretic theorem. No claimed reduction in worst-case search time from eviction. Latest main checked 9fef983acf01920ffec5ab073ef4d7d9f9eb2af7; no checkout edits or adoption.

## associativity involves more than the number of misses

In a w-way set with w=1,2,4 and a total of 1024 32-bit entries, select a set using the same multiplicative word indexing as K8132, using 10−log2(w) high bits. Store the full occupancy tag s+1 and the Boolean answer in each nonempty slot. On an exact hit move to front; on a computed miss result insert at front, dropping the tail if necessary. On a mathematically exact predecessor hint, append only to the first empty slot if not already there, never evict or displace a computed hit. Search stops at first empty slot. Occupied slots stay a prefix. Fresh computed writes use the original key after returning from recursive calls (no retained pointer to an old resident). No outcome can be obtained from a different label set. Replacement may cost extra recomputation; termination follows from strictly increasing occupied popcount, not bounded table occupancy. The one-step witness rule certifies N only, never SG=1 and never all deeper ancestors. Compare also at identical order with hints disabled.

At the K8132 dispatch domain (n≥16) in fixed27, seed41 holdout36, seed44 fresh36: 6+11+7 active cases. For root followed by all original-order singleton queries with shared memo, pooled misses/probes exactly reproduced the independent counts:

| ways | misses | lookup slot probes | hint slot probes | hit-shifted slots |
|--:|--:|--:|--:|--:|
| 1 | 4,205 | 7,278 | 5,076 | 0 |
| 2 | 3,757 | 8,193 | 5,814 | 525 |
| 4 | 3,697 | 10,297 | 7,229 | 1,386 |

The last column excludes shifts on computed insertion; hint attempts/probes are separately counted. The miss reduction of 10.65% from one to two ways is **not** a time reduction. On separate transfer seed 4720261230 (9/36 meet threshold), paired median speedup of 2-way over direct is **0.945–0.977** for root and **0.912–0.975** for root + all singleton children. Four-way is 0.893–0.916 and 0.879–0.896. The first holdout is near parity and sometimes favors 2-way (1.009–1.058 / 0.985–1.027); fixed27 and most other rows favor direct. No recommendation to change all fallback lookups to two ways. These ranges are on the active subset, not a full-dispatch all-board timing.

## Exact factored tags at the same budget

For a key x in [0,M), permute the padded b-bit domain, b=ceil(log2 M), by y=(multiplier*x) mod 2^b with odd 2654435761 (uint32 operations in this implementation). Choose a bucket by upper k bits, store low b−k bits as a quotient/remainder tag plus Boolean. For b<k use the whole short key as the bucket and no additional key bits. The two pieces determine y and thereby x exactly, since an odd multiplier is invertible modulo 2^b. A **bucket** can collide and evict, but a different resident cannot yield a **false hit**: no probabilistic fingerprints. Code stores ((remainder+1)<<1)|win, using zero for empty; validate its maximum before allocation/use. A slot with D possible keys needs at least 2D+1 distinguishable symbols if empty and both Boolean values for each candidate must be represented without per-slot side metadata. This conditional count is not a universal space lower bound for a board-aware solver.

For ordinary occupancy M=2^n (n≤20), a direct-mapped 2048-slot table uses exact 16-bit entries, 4 KiB. A 1024-slot 32-bit control at the same b-bit permutation and a 1024-slot 16-bit control separate the index change from slot width and from doubling the number of entries; an extra 32-bit 2048-slot 2-way control uses 8 KiB and is not a budget match. In the same three-suite counts the 2048x16 direct route gives 3,832 misses / 6,711 probes, vs old direct 4,205 / 7,278 (changing index too). The same-hash 1024x16 and 1024x32 routes have identical state traces (4,005 / 6,917). Transfer root 0.984–1.001x and joint 1.040–1.061x vs old direct; holdout-specific evidence only. Full proof tag round trips for every key at n=1..20 and three layouts are independently tested using modular inversion. No role in data security.

## Capped structural policy

Compute the frozen Phase46 greedy clique digits and M=product(|C_i|+1). Child/predecessor code = key ± weight[vertex], because at most one occupied label per clique. This is a bijection on the Cartesian product of the per-clique domains, not necessarily on legal clutters when remaining prohibitions exist. Compile all original pair and higher incidence constraints separately, unchanged. Early guard M≤(2^n)/(next_radix) before multiplying, n≤20; wider boards would require a separate checked key and product design.

The new **memory-first** rule was frozen in hybrid-plan.txt before generating seed 4720261231. Choose the least elaborate native representation that fits each range, without looking at the SG, density, or observed speed:

* M≤4,096: one byte at the exact key (0 unknown,1 P,2 N).
* 4,096<M≤16,384: two bits at the exact key, 16 cells per uint32 word; ceil(M/16) words. Update just that field. Still collision-free and no eviction.
* Larger, b≤18: direct-mapped 4,096 byte cells; high 12 bits bucket, low b−12 bits of the bijective b-bit permutation of the mixed key + exact Boolean. At b=18, maximum encoded value 129, fitting 8 bits; b=19 would need up to 257 and is explicitly not allowed here.
* Otherwise: direct-mapped 2,048 uint16 cells, high 11 bits bucket, exact low tag. For our n≤20 at most 9 key bits in remainder, maximum encoded value 1,025. Both bounded branches accept reverse hints only in empty slots. All four routes allocate only the chosen memo (plus shared metadata). This is not a 4KiB bound on original incidence or all process memory.

When comparing to Phase46's unbounded flat clique byte table one should **expect** a tradeoff, not an automatic improvement. Every comparable query uses the same external ID order, K8125 permutation, shared flat incidence, and identical win criterion. Primary subset tests include actual Phase46 flatBound/flatClique and Phase44 threshold baselines; the new policy test reports **all** cases, including those below n=16. Each baseline uses a fresh cache from scratch; this does not establish gains on hot long-lived caches or across games. There was no sweep of memory thresholds.

| whole seed 4720261231, 36 new cases | root speed ratio vs capped policy | root + children speed ratio vs capped policy |
|---|---:|---:|
| Phase46 flat direct 4 KiB / capped | 1.049–1.092 | 1.166–1.203 |
| unrestricted flat clique / capped | 1.000–1.011 | 0.930–0.946 |
| occupancy 16-bit direct 2,048 / capped | 0.978–1.008 | 1.053–1.080 |
| K8132 threshold / capped | 2.000–2.097 | 1.730–1.820 |

Ratios are baseline time divided by test time, not ratios of independently taken medians. Thus at equal 4 KiB ceiling, the capped structural variant beats Phase46 flat direct on this batch, but is about 5–7% *slower* than unrestricted flat clique for all children. The ~2x vs K8132 includes the earlier layout improvement and cannot be attributed to factored tags. **31/1/4/0** boards executed the 4 routes respectively; these data test a *policy*, not a causal claim that its four byte-tag hash cases individually improved. The wider uint16 branch was not needed on the geometric suites. Its collisions are checked over padded domains and on two artificial complete-rank-three clutters (n=19,20; 402 legal states, 761 arcs; no long search). For all six geometric suites see summary.txt; the independent seed's mix is related to the previous generator, not new hardware or unrelated geometry.

## Reproduction and verification

In these commands P46 and P44 are the Phase46 and Phase44 experiment source directories. Phase46 prepare.sh extracts pinned baseline Git blobs. input.sha256 pins the Phase46 code and seed46 data; the single generated patch to flat.inc allows subclass initialization without allocating a second memo and preserves R=0,1,2 constructor behavior. Temporary build outputs do not modify the checkout.

    sh verify.sh REPO P46 P44 > replay.txt
    sh verify-hybrid.sh REPO P46 P44 > replay-hybrid.txt
    sh verify-large-tag.sh REPO P46 P44 > replay-large-tag.txt
    sha256sum -c MANIFEST.sha256

Rebuild via C++17 g++ -O2 and -O1 -fsanitize=undefined -fno-sanitize-recover=all, assertions on. Both new seeds have all 36 complete selected-prefix coordinate sets checked unique and disjoint from the earlier 7x7 fixtures (not proof of no isomorphic residuals); regenerate deterministic .txt and .json and compare bytes. The independent raw oracle checks occupancy legality against every original edge, computes mex over every legal child, and passes each legal state and independently computed parent live mask to the candidate caches; cold root and original-order singleton requests independently compared. 7,020 small clutters /116,416 legal states /205,276 arcs, and six geometric suites total **207 /33,820 /99,136**, all checked for newly introduced exact backends. A word-level direct codec test checks every address up to 20 labels, packed neighbors, colliding tags and non-evicting hints. Raw check and counters are outside timing. Benchmark suite 1 uses forward/backward balanced cyclic orders, suite 2 all 120 variant orders; eight batches per observation, three separate processes per sample. Include allocate, clear, compile incidence, permutation, solve and destroy; shared CPU, not core-pinned. Untimed fields and invariants deterministic; timed values not byte-reproducible. To summarize a parent replay, put its two timing logs in a fresh directory as audit.txt and hybrid-audit.txt and run python3 summarize.py that-directory. No claim of universal speed or asymptotic solver gain.
