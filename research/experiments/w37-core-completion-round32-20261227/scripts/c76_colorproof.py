import sys,json
from pathlib import Path
import numpy as np, networkx as nx
ROOT=Path(__file__).resolve().parents[3]; EXP=ROOT/'research/experiments'
sys.path.insert(0,str(EXP/'w37-quotient-exact-20261206')); sys.path.insert(0,str(EXP/'w37-drat-a20-round29-20261227'))
import common
pts,lines,through,pop=common.get_geom()
A=np.zeros((400,400),dtype=np.uint8)
for li,L in enumerate(lines):
    for p in L:A[p,li]=1
oc=json.loads((EXP/'w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json').read_text())
masks=[int(h,16) for h in oc['mask_hex']]
wj=json.loads((EXP/'w37-covertrade-catalogue-round31-20261227/witnesses.json').read_text())
w={x['overlap']:x for x in wj['witnesses']}
for c in [76,72,68,67,65,64]:
    ww=w[c]; s,t=masks[ww['s_index']],masks[ww['t_index']]; C=s&t
    Cl=[l for l in range(400) if C>>l&1]
    incC=A[:,Cl].sum(axis=1).astype(int); d=2-incC
    sat=d==0
    cand=[l for l in range(400) if not(C>>l&1) and not (A[sat].sum(axis=0)>0)[l]]
    print('c',c,'n',len(cand))
    if c==76:
        G=nx.Graph(); G.add_nodes_from(cand)
        for p in range(400):
            if d[p]==1:
                ls=[l for l in through[p] if l in set(cand)]
                assert len(ls)==2,(p,ls)
                G.add_edge(*ls)
        comps=list(nx.connected_components(G))
        print('  candidate graph vertices',G.number_of_nodes(),'edges',G.number_of_edges(),'components',len(comps),'sizes',[len(x) for x in comps],'bipartite',nx.is_bipartite(G))
        col=nx.algorithms.bipartite.color(G)
        # check both side selections
        N=masks[ww['s_index']]&~C; P=masks[ww['t_index']]&~C
        Nl=[l for l in cand if N>>l&1]; Pl=[l for l in cand if P>>l&1]
        print('  P,N partition candidates',len(Pl),len(Nl),set(Pl)|set(Nl)==set(cand),set(Pl)&set(Nl)==set())
        print('  P equals one color class?', all(col[l]==col[Pl[0]] for l in Pl), 'N other?', all(col[l]==col[Nl[0]] for l in Nl))
        for k,comp in enumerate(comps):
            cs=sorted(comp); print('  comp',k,'size',len(cs),'Pcount',sum(1 for l in cs if l in set(Pl)),'Ncount',sum(1 for l in cs if l in set(Nl)),'lines',cs)
        print('  solutions=2^components=',2**len(comps))
