"""Connected mixed-rank witness outside the K8082 global orientation gate."""
from verify import Model,raw,safe,components,idx,ones
from itertools import permutations
T=[14,17,1,1,98,16,16];C=[1,1,1,1,2,1,1]
# Order s1,s2,s3, x1,x2,x3, z1,z2.
P=[(1<<1)|(1<<4),4,8,7,13,11,48,80]
a=Model(T,C,P);E=a.forbidden();U=(1<<8)-1
assert [e for e in E if e.bit_count()>2]==[193]  # s1,z1,z2
A=[sum(e^(1<<i) for e in E if e.bit_count()==2 and e>>i&1) for i in range(8)]
primal=[0]*8
for e in E:
 for b in ones(e):primal[idx(b)]|=e^b
assert list(components(primal,U))==[U]
safe6=[63&~(A[i]|1<<i) for i in range(6)]
for q in permutations(range(6)):
 r={v:i for i,v in enumerate(q)};o=[sum(b for b in ones(safe6[i]) if r[idx(b)]>r[i]) for i in range(6)]
 assert any(o[idx(b)]&~o[i] for i in range(6) for b in ones(o[i]))
g=raw(8,E);n=0
for s in safe(8,E):assert a.value(s)==g(s);n+=1
print(f'connected mixed witness: {len(E)} minimal edges, {n} safe states, SG {g(0)}, leaves {a.L}, max capacity {a.c}; no transitive orientation among 720 orders on induced net')
