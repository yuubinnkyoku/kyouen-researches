from statistics import median
from collections import defaultdict
import sys
m=defaultdict(list);n={};chk={}
for l in open(sys.argv[1]):
 if l.startswith('AUDIT'):continue
 f,j,r,a,t,k,c=l.split()
 m[f,j,a].append(float(t));n[f,a]=k
 assert chk.setdefault((f,j),c)==c
print('dataset joint raw_ms core_ms direct_ms raw_states core_states (median 7; setup included; rotated)')
for f in ['fixed27','holdout36','fresh36','new36']:
 for j in '01':
  k=f+'.txt';assert all(len(m[k,j,a])==7 for a in '012')
  print(f,j,*[round(median(m[k,j,a]),3) for a in '012'],n[k,'0'],n[k,'1'])
