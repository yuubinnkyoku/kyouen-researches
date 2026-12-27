import numpy as np, json, random, time
from pathlib import Path
HERE=Path('scratch/cycle-anchor-round37').resolve(); ROOT=HERE.parents[1]
P=np.fromfile(ROOT/'research/experiments/w37-cegar-asym-round19-20261226/out/transvections.bin',dtype='<u2').reshape(2400,400)
keys={'c4':0x1c8200200,'c5':0x70200200200}
closure=json.loads((ROOT/'research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json').read_text())['mask_hex']
out={}
for mode in ['c4','c5']:
    key=keys[mode]; n=4 if mode=='c4' else 5
    anch=[(key>>(9*i))&511 for i in range(n)]
    am=sum(1<<l for l in anch)
    rng=random.Random(12345+len(anch))
    t0=time.time(); found=[]
    # test several starting literal covers (low idx, mid orbit)
    for si,start in enumerate([0,7,9,12,34,3023,4032,7055,100,500,1000,2000]):
        cur=[l for l in range(400) if (int(closure[start],16)>>l)&1]
        for step in range(1,2000000):
            r=rng.randrange(2400); row=P[r]
            cur=[int(row[l]) for l in cur]
            # check containment
            cm=0
            for l in cur: cm|=1<<l
            if cm&am==am:
                found.append(dict(start_idx=start,steps=step,hex=f'{cm:0100x}',initial_hex=closure[start]))
                print(mode,'HIT',start,step,'elapsed',round(time.time()-t0,2),flush=True)
                break
        if found: break
    out[mode]=found
    print(mode,'done found',len(found),flush=True)
(HERE/'anchor_hints.json').write_text(json.dumps(out,indent=1)+'\n')
