# Overlapping private-filler capacity parity

Normalize the residual forbidden family on live candidates U: remove singleton-forbidden vertices and edges that contain them, then delete supersets. A certified block (B,r) has every (r+1)-subset of B as a minimal edge, and at least r private filler vertices whose incident minimal edges all have rank r+1 and are contained in B. An isolated vertex is a capacity-1 block.

For any maximal legal residual T, |T∩B|≤r. If |T∩B|<r, some private filler p is not selected. Adding p cannot complete an incident forbidden edge, hence T was not maximal. Thus |T∩B|=r simultaneously for all certified blocks, even when they overlap. If the all-ones indicator 1_U is in the GF(2) row span of block indicators, solve Σ λ_j 1_Bj=1_U by Gaussian elimination. All maximal T satisfy |T| mod2 = Σ λ_j r_j mod2. Every descendant S has all maximal extensions of that same total parity. Backward induction gives SG(S)=(Σ λ_j r_j−|S|) mod2: every legal successor has the opposite bit, and any nonterminal has at least one successor. In particular a terminal with no successor has bit zero. This is a parity certificate, not an XOR decomposition of overlapping subgames. If no row combination exists, return unknown.

Candidates can be recovered from each private filler by taking the union of its same-rank incident edges and checking that the number of internal edges of that rank is the relevant binomial coefficient. The count certifies completeness because all are distinct subsets of B. For r+1≤|B| a private filler sees every other vertex in its block; for |B|=r with no internal edges, the individual isolated vertex certificates suffice. Collect centers for each candidate, retain only blocks with sufficient fillers, and eliminate over GF(2). All work is polynomial in explicit input size; no terminal enumeration in recognition. The finite audit compares the method to the disjoint candidate partition gate of K8116.

Strict generalization: k blocks each consisting of one common vertex a and r separate private fillers; forbid each whole (r+1)-block and nothing else. For odd k≥3, Σ 1_B=1_U. Terminal sizes are rk when a is absent or (r−1)k+1 when present, distinct same-parity lengths. There are at least 2^(rk) legal subsets and a polynomial certificate; no disjoint partition into these certified blocks. For even k this certificate fails and the terminal parities differ, but that does not determine the game's SG. This is an abstract forbidden hypergraph family, not a geometric realization claim.

## Frozen case audit

Node.js v24.24.0; fixture ../packed-dispatch-20261230/output/cases.txt, exact Git blob c22c52e69517a1c8b216816c95f03649225de154. All 27 boards, 6367 legal states, independent raw recursive mex. Disjoint gate 4216, overlap 4289 (+73, of which 24 have ≥6 live moves); root both 1/27. All certified values match raw. Synthetic r=1,2,3 and k=2..5 (n≤16) independently checked; for r3,k5, 49575 legal states all certified versus 32768 by the disjoint gate.

## Actual short-circuit paths

Compare on identical cases, per-case cold memo, ascending moves, root only then root+all singleton queries sharing that case's memo. Counts of newly requested states include gate hits, exclude memo hits. Routes: none/free/rank1/full/GF2. Root 2413/2105/1588/1583/1561; root+children 4313/3928/3110/3082/3008. Ordinary candidate tests 19175/7942/4410/4370/4269 and 33287/15458/8647/8454/8145 respectively. Rank1 captures 517/522 and 818/846 of full gate's marginal node reduction beyond free parity. All outcomes match. Repeated rotated cold timings are coarse Date.now() medians, not a compiled strong-array or production benchmark. In both the hosted and the local run the overall gates remain slower than ungated search.

Incremental live set update: after a legal b, t=S∪{b}, A(t) is A(S) minus b, original forbidden-pair neighbors of b, and each singleton e\t from original higher-rank forbidden edges incident to b. Illegal moves remain illegal by monotonicity, and a newly illegal x must complete an edge containing the new move b. Hence the formula is exact and A need not be part of the memo key. Check every arrival path to all 6367 states against full raw legality tests. The rank1 incremental variant reconstructs pair adjacency from surviving residuals, and rejects candidate private centers touching high edges unless those edges already contain a pair obstruction. This avoids full minimization; certified values and outcomes checked independently. Routes none/free/rank1/GF2-rank1, root 2413/2105/1588/1566, root+children 4313/3928/3110/3043. No compiled speedup, production adoption, or 11×11 solution claimed.

Reproduce:
```sh
f=../packed-dispatch-20261230/output/cases.txt
git hash-object "$f"
node audit.js "$f" > audit.replay.json
diff -u audit.json audit.replay.json
node gate.js "$f" > gate.replay.json
node incremental.js "$f" > incremental.replay.json
python3 - <<'PY'
import json
for name in ("gate", "incremental"):
    a=json.load(open(name+".json"))
    b=json.load(open(name+".replay.json"))
    print(name,a.pop("times_ms_median"),b.pop("times_ms_median"))
    assert a==b
PY
```
