import json,sys
from pathlib import Path
HERE=Path('scratch/cycle-anchor-round37').resolve(); ROOT=HERE.parents[1]
sys.path.insert(0,str(ROOT/'research/experiments/w37-global-spreads-round30-20261227'))
from geom30 import build
geo=build(); through=geo['through']; lines=geo['lines']
j=json.loads((HERE/'anchor_hints.json').read_text())
keys={'c4':0x1c8200200,'c5':0x70200200200}
for mode in ['c4','c5']:
    key=keys[mode]; n=4 if mode=='c4' else 5
    anch=[(key>>(9*i))&511 for i in range(n)]
    h=j[mode][0]['hex']; hm=int(h,16)
    loads=[0]*400
    ls=[l for l in range(400) if (hm>>l)&1]
    for l in ls:
        for p in lines[l]: loads[p]+=1
    print(mode,'anchor',anch,'hint size',len(ls),'loadsset',set(loads),'anchors_in_hint',[ (hm>>l)&1 for l in anch], 'anchor_hexcheck', format(hm,'0100x')==h)
