"""Round48 refined degree-8 sub-block identities.

For each O6A pair pr, let U_pr = 24 deg-8 points of SA8 lying on the six E[pr]
neutral lines. Weights on U_pr:
  E[pr] lines: 4 each; other E lines: 0 (except EoB lines split 0/2);
  EoB pairs: exactly 2 of their 6 lines have weight 2 (A_{e,pr});
  singletons owned in A\\pr: weight 1 each; owned in pr: 0;
  singletons owned in B: 0 or 2 (H_pr = weight-2 ones, 4 per B owner -> 24);
  MM: 0; Z: only 24 Z_SA lines have weight 2 (Z_pr), others 0.
Summing the 24 demand-2 equations gives the exact identity (fixed P):
  4 E_pr + 2 EoBact_pr + 2 SBhit_pr + 2 z_pr = 40 + 2 |P cap (A\\pr)|
for every completion.  Symmetric SB8 identities for pr in O6B.
Also derive line-level specializations.
"""
import sys, os, json, collections, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import base_model as M

V = json.load(open(os.path.join(HERE, 'newcuts_validation.json')))
Z_SA = set(V['Z_SA_lines']); Z_SB = set(j for j in M.ZVars if j not in Z_SA)
O6A = sorted(pr for pr in M.O6 if pr[0] < 6); O6B = sorted(pr for pr in M.O6 if pr[0] >= 6)
EoA_pairs = sorted(tuple(x) for x in V['EoA_pairs']); EoB_pairs = sorted(tuple(x) for x in V['EoB_pairs'])
inc = {p: [j for j in range(372) if p in M.h1[j] or p in M.h2[j]] for p in range(400)}
onpair = set(p for q in range(12) for p in M.pairs[q]['d2_points'])
deg8 = set(p for p in M.D2 if p not in onpair and len(inc[p]) == 8)
SA8 = set(p for pr in O6A for j in M.E_var[pr] for p in M.h2[j]) & deg8
SB8 = set(p for pr in O6B for j in M.E_var[pr] for p in M.h2[j]) & deg8

def build_block(block):
    """block 'A': SA8 / O6A / EoB / Z_SA / owners in A; block 'B' symmetric."""
    if block == 'A':
        O6, Eo, Zall, ownconst, ownvar = O6A, EoB_pairs, Z_SA, set(range(6)), set(range(6, 12))
        Sset = SA8
    else:
        O6, Eo, Zall, ownconst, ownvar = O6B, EoA_pairs, Z_SB, set(range(6, 12)), set(range(6))
        Sset = SB8
    cuts = []
    for pr in O6:
        U = set(p for j in M.E_var[pr] for p in M.h2[j]) & Sset
        assert len(U) == 24
        # weights
        for j in M.E_var[pr]: assert sum(1 for p in M.h2[j] if p in U) == 4
        for pr2 in M.E_var:
            if pr2 == pr: continue
            for j in M.E_var[pr2]:
                assert sum(1 for p in M.h2[j] if p in U) == 0 or pr2 in Eo
        EoBact = {}
        for e in Eo:
            ws = [sum(1 for p in M.h2[j] if p in U) for j in M.E_var[e]]
            assert set(ws) <= {0, 2} and ws.count(2) == 2
            EoBact[e] = [j for j, w in zip(M.E_var[e], ws) if w == 2]
        H = []
        for j, (own, u, t) in M.sing_meta.items():
            w = sum(1 for p in M.h2[j] if p in U)
            if own in ownconst:
                assert w == (0 if own in pr else 1), (block, pr, own, w)
            else:
                assert w in (0, 2)
                if w == 2: H.append(j)
        hcount = collections.Counter(M.sing_meta[j][0] for j in H)
        assert len(H) == 24 and all(v == 4 for v in hcount.values()) and set(hcount) == ownvar
        Zpr = [j for j in Zall if sum(1 for p in M.h2[j] if p in U) == 2]
        assert len(Zpr) == 24
        for j in M.MM_var.values(): assert sum(1 for p in M.h2[j] if p in U) == 0
        for j in M.ZVars:
            if j not in Zall: assert sum(1 for p in M.h2[j] if p in U) == 0
        cuts.append(dict(block=block, pr=list(pr), U=sorted(U), EoBact={('%d%d' % e): v for e, v in EoBact.items()}, H=sorted(H), Z=sorted(Zpr)))
    return cuts

cutsA = build_block('A'); cutsB = build_block('B')

# line-level refinement: single E[pr] line covers 4 points of U.
# Not needed for first validation beyond weight assertions above.

def main():
    t0 = time.time()
    masks = []
    with open(os.path.join(M.ROOT, 'research/experiments/w37-known-anchor-census-round41-20261227/generated_raw_masks.tsv')) as f:
        for line in f:
            if line.startswith('#') or not line.strip(): continue
            _, hx = line.rstrip('\n').split('\t'); masks.append(int(hx, 16))
    fails = collections.Counter(); dist = collections.Counter(); worst = 0
    for mask in masks:
        sel = [((mask >> M.cand[j]) & 1) for j in range(372)]
        P = {q for q in range(12) if sel[M.pvar[q]]}
        for c in cutsA + cutsB:
            pr = tuple(c['pr'])
            if c['block'] == 'A': others = M.A - set(pr)
            else: others = M.B - set(pr)
            lhs = 4 * sum(sel[j] for j in M.E_var[pr])
            lhs += 2 * sum(v for js in c['EoBact'].values() for j in js for v in [sel[j]])
            lhs += 2 * sum(sel[j] for j in c['H'])
            lhs += 2 * sum(sel[j] for j in c['Z'])
            # A-owner (or B-owner for block B) contribution: owners in same block not in pr have weight1 on U
            lhs += sum(2 - 2 * (1 if q in P else 0) for q in sorted(others))
            rhs = 48
            if lhs != rhs:
                fails[(c['block'], pr)] += 1
            dist[lhs] += 1
    print('masks', len(masks), 'elapsed', round(time.time() - t0, 2))
    print('failures', dict(fails) if fails else 'NONE')
    print('LHS values', dict(sorted(dist.items())))
    # cross-check alternative formulation RHS 40+2|P cap (block\pr)|
    bad = 0
    for mask in masks:
        sel = [((mask >> M.cand[j]) & 1) for j in range(372)]
        P = {q for q in range(12) if sel[M.pvar[q]]}
        for c in cutsA + cutsB:
            pr = tuple(c['pr']); blk = set(M.A if c['block'] == 'A' else M.B); others = blk - set(pr)
            lhs = 4 * sum(sel[j] for j in M.E_var[pr]) + 2 * sum(sel[j] for js in c['EoBact'].values() for j in js) + 2 * sum(sel[j] for j in c['H']) + 2 * sum(sel[j] for j in c['Z'])
            rhs = 40 + 2 * len(P & others)
            if lhs != rhs: bad += 1
    print('alternative formulation failures', bad)
    json.dump({'cutsA': cutsA, 'cutsB': cutsB, 'validation': {'masks': len(masks), 'failures': sum(fails.values())}}, open(os.path.join(HERE, 'refined_cuts_validation.json'), 'w'), indent=1)
    # compact print for report
    for c in cutsA + cutsB:
        pr = tuple(c['pr'])
        print('CUT %s pr=%s |EoBact|=%d lines, |H|=%d, |Z|=%d, #Eopairs=%d' % (c['block'], pr, sum(len(v) for v in c['EoBact'].values()), len(c['H']), len(c['Z']), len(c['EoBact'])))

if __name__ == '__main__':
    main()
