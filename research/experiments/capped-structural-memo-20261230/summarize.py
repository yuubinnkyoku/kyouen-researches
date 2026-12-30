"""Paired ratios only. Report range of within-process medians, do not divide unpaired time summaries."""
from collections import defaultdict
from pathlib import Path
import sys
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent
def span(a):return f'{min(a):.3f}..{max(a):.3f}'
d=defaultdict(list);cnt={}
for line in (p/'audit.txt').read_text().splitlines():
 a=line.split()
 if not a:continue
 if a[0]=='O2':f=a[-1]
 if a[0]=='counts':
  key=(f,int(a[1]),int(a[2]));v=tuple(map(int,a[3:]));assert cnt.setdefault(key,v)==v
 if a[0]=='tim':
  d[f,int(a[1]),int(a[2])].append(tuple(map(float,a[a.index('paired')+1:a.index('vsClique')])))
print('active n>=16; all or M>4096; columns: direct/time for 2way,4way,nohint1,nohint2,q32x1024,q16x1024,q16x2048,2wayQ16,Phase46flat1,unrestrictedClique,Phase44threshold,q32x2048x2way')
for key,rows in d.items():
 assert len(rows)==3
 print(*key,*[span([r[j] for r in rows]) for j in range(1,13)])
print('first 3 active suites joint pooled (misses, slot probes, hint attempts, hint slot probes, MTF shifts for hits):')
for j in range(9):
 z=[cnt[f,2,j] for f in ('fixed27','holdout36','fresh36.txt')]
 print(j,*map(sum,zip(*z)))
d=defaultdict(list)
for line in (p/'hybrid-audit.txt').read_text().splitlines():
 a=line.split()
 if not a:continue
 if a[0]=='O2':f=a[-1]
 if a[0]=='hy':d[f,int(a[1])].append(tuple(map(float,a[a.index('paired')+1:])))
print('whole suite relative to capped structural policy (flat-direct / unrestricted-clique / q16x2048 / K8132 in numerator independently):')
for key,rows in d.items():
 assert len(rows)==3
 print(*key,*[span([r[j] for r in rows]) for j in range(4)])
