import sys,json
from collections import Counter
from pathlib import Path
ROOT=Path('.').resolve()
sys.path.insert(0,str(ROOT/'research/experiments/w37-3ovoid-plane-20261205'))
import wplane
lines=[tuple(L) for L in wplane.build(7)['iso_lines']]
hexs='0x51081092252050062144228068034026114110434030c0482604600682284110608a289100c48201a0a202a1128c10891148'
m=int(hexs,16); S=[l for l in range(400) if (m>>l)&1]
assert len(S)==100
pt_lines=[[] for _ in range(400)]
for l,L in enumerate(lines):
    for p in L: pt_lines[p].append(l)
loads=[0]*400
for l in S:
    for p in lines[l]: loads[p]+=1
assert all(v==2 for v in loads),Counter(loads)
pos={l:i for i,l in enumerate(S)}
adj=[0]*100
for p in range(400):
    mem=[pos[l] for l in pt_lines[p] if l in pos]
    for i in range(len(mem)):
        for j in range(i+1,len(mem)):
            a,b=mem[i],mem[j]; adj[a]|=1<<b; adj[b]|=1<<a
deg=Counter(a.bit_count() for a in adj); print('degree',deg)
h=Counter(); edges=0
for i in range(100):
    ai=adj[i]
    for j in range(i+1,100):
        if not ((ai>>j)&1):
            h[(ai & adj[j]).bit_count()]+=1
print('skew CN hist',dict(sorted(h.items())),'pairs',sum(h.values()))
prof={0:2356,1:1664,2:456,3:72,4:2}; profB={0:2296,1:1744,2:476,3:32,4:2}; profY={0:2422,1:1592,2:416,3:104,4:16}
print('matches', 'H_A' if dict(h)==prof else '', 'H_B' if dict(h)==profB else '', 'Y0-type' if dict(h)==profY else '', 'OTHER' if dict(h) not in (prof,profB,profY) else '')
y0=json.load(open('research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json'))['solution']
y0mask=sum(1<<int(l) for l in y0)
print('overlapY0',(m&y0mask).bit_count(), 'balance(2):',hashlib if False else '')
import hashlib
print('sha256',hashlib.sha256(m.to_bytes(50,'little')).hexdigest())

