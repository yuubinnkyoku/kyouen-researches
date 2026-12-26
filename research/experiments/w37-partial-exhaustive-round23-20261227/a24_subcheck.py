import sys,json,itertools,time
sys.path.insert(0,'.')
import common
pts,lines,through,pop=common.get_geom()
h=json.load(open('research/experiments/w37-partial-a20-norm-round22-20261227/a24_hint_normalized.json'))
A=h['A']; R=h['R']; print(len(A),len(R))
# test 20-subsets of A and R with equal union
def pm(ls):
    m=0
    for l in ls:
        for p in lines[l]: m|=1<<p
    return m
subsA={}
t=time.time()
for sub in itertools.combinations(A,20):
    m=pm(sub); subsA.setdefault(m,[]).append(sub)
print('A subsets',len(subsA),'time',time.time()-t)
found=[]
for sub in itertools.combinations(R,20):
    m=pm(sub)
    if m in subsA:
        for a in subsA[m]: found.append((a,sub))
print('matching 20-subsets:',len(found))
for a,r in found[:5]:
    print('A',a);print('R',r)

