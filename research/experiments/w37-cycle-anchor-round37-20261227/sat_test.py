from pysat.solvers import SolverNames, Cadical195, Glucose4
print('cadical',SolverNames.cadical195)
import sys,json,time
from pathlib import Path
HERE=Path('scratch/cycle-anchor-round37').resolve(); ROOT=HERE.parents[1]
sys.path.insert(0,str(ROOT/'research/experiments/w37-global-spreads-round30-20261227'))
from geom30 import build
geo=build(); through=geo['through']; lines=geo['lines']
j=json.loads((HERE/'anchor_hints.json').read_text())
keys={'c4':0x1c8200200,'c5':0x70200200200}
def lit(l,val=True): return (l+1) if val else -(l+1)
base=[]
# exactly 2 of 8 per point
for p in range(400):
    th=through[p]
    # at most 2: every triple has a false
    for i in range(8):
        for k in range(i+1,8):
            for m in range(k+1,8): base.append([-(th[i]+1),-(th[k]+1),-(th[m]+1)])
    # at least 2: every 7-subset has a true
    for i in range(8):
        base.append([(th[k]+1) for k in range(8) if k!=i])
print('base clauses',len(base))
for mode in ['c4','c5']:
    key=keys[mode]; n=4 if mode=='c4' else 5
    anch=[(key>>(9*i))&511 for i in range(n)]
    t=time.time(); s=Cadical195(bootstrap_with=base); 
    for l in anch: s.add_clause([l+1])
    st=s.solve(); el=time.time()-t
    print(mode,'anchor',anch,'status',st,'elapsed',round(el,3),flush=True)
    if st:
        model=s.get_model(); m=sum(1<<(v-1) for v in model if v>0)
        print(' pop',m.bit_count(),'loadsok?',end=' ')
        loads=[0]*400
        for l in range(400):
            if (m>>l)&1:
                for p in lines[l]: loads[p]+=1
        print(set(loads))
        h=j[mode][0]['hex']
        print(' known hint match?',m==int(h,16),'in known10080?',h==f'{m:0100x}')
    s.delete()
