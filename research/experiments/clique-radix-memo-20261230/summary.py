from collections import defaultdict
from pathlib import Path
import sys
D=defaultdict(list)
for l in Path(sys.argv[1] if len(sys.argv)>1 else 'audit.txt').read_text().splitlines():
 if l.startswith('O2 '): _,i,b,x=l.split()
 if l.startswith('3 ') and len(l.split()) in (10,12):
  s,m,*row=l.split();D[b,x,m].append(list(map(float,row)))
for (b,x,m),A in D.items():
 assert len(A)==3
 print(b,x,m,'paired',*[f'{min(v):.3f}..{max(v):.3f}' for v in list(zip(*A))[len(A[0])//2:]])
