import sys,json
sys.path.insert(0,'scratch/partial-backtrack-round23')
import common
pts,lines,through,pop=common.get_geom()
h=json.load(open('research/experiments/w37-partial-a20-norm-round22-20261227/a24_hint_normalized.json'))
P=h['A']; R=h['R']
def meet(a,b): return bool(set(lines[a])&set(lines[b]))
crossers=[l for l in R if l!=0 and set(lines[l])&set(lines[0])]
print('crossers',crossers)
print('P skew line0?',all(not meet(l,0) for l in P if l!=0))
Z0=set()
for c in crossers:
    Z0|=set(lines[c])-set(lines[0])
print('|Z0|',len(Z0))
C=[l for l in P if l!=0 and set(lines[l])&Z0]
print('positive-r P lines k=',len(C),'r per line',[len(set(lines[l])&Z0) for l in C],'sumr',sum(len(set(lines[l])&Z0) for l in C))
D=[l for l in P if l!=0 and l not in C]
print('D r0 lines',len(D),D)
NC=set()
for l in C: NC|=set(lines[l])-Z0
print('|NC|',len(NC), 'expected',8*len(C)-56)
print('D disjoint NC?',all(not(set(lines[d])&NC) for d in D), 'D skew C?',all(not meet(d,c) for d in D for c in C))
Nextra=[l for l in R if l not in crossers]
print('N_extra',len(Nextra))
Rpts=set()
for l in D: Rpts|=set(lines[l])
Z1=NC|Rpts
print('|Z1|',len(Z1),'N_extra pts subset Z1?',all(set(lines[l])<=Z1 for l in Nextra), 'D disjoint N_extra?',not(set(D)&set(Nextra)))
print('C12 size',343-len([1 for l in range(400) if any(meet(l,c) for c in [0]+crossers)]), 'expected formula')
# lines skew line0 and all crossers count
c12=[l for l in range(400) if all(not meet(l,c) for c in [0]+crossers)]
print('c12 actual',len(c12))
print('D subset c12?',all(d in c12 for d in D),'Nextra subset c12?',all(l in c12 for l in Nextra))
# check any C line also in c12? no
print('C∩c12',len(set(C)&set(c12)))
# exact cover sanity for a24: candidates c12\D fully in Z1 count
cand=[l for l in c12 if l not in D and set(lines[l])<=Z1]
print('cand N lines',len(cand),'Nextra subset',all(l in cand for l in Nextra))
