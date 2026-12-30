"""Parse per-process timing records; report ranges of median paired speedups, never ratios of unpaired medians."""
from pathlib import Path
from collections import defaultdict
import sys
def records(file):
 out=defaultdict(list)
 on=False
 for line in Path(file).read_text().splitlines():
  if line.startswith('O2 process'):group=line.split()[-1];on=False
  elif line.startswith('UBSan') or line.startswith('suite mode baselineMiss'):on=False
  elif line.startswith('suite mode us['):on=True
  elif on and line[0].isdigit():
   s,m,*row=line.split();out[group,int(s),int(m)].append(list(map(float,row)))
 return out
def emit(file,cols,sites):
 D=records(file)
 print(Path(file).name, 'ranges of paired medians over three processes')
 for g in sorted(set(k[0] for k in D)):
  for s in sites:
   for m in [0,2]:
    a=D[g,s,m];assert len(a)==3
    print(g,'suite',s,'mode',m,*[f'{min(row[c] for row in a):.3f}..{max(row[c] for row in a):.3f}' for c in cols])
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
emit(root/'audit.txt',range(5,10),[0,1,2])
emit(root/'permuted-audit.txt',range(4,8),[0,1,2])
emit(root/'transfer-audit.txt',range(3,6),[2,3])
