import json, sys
sys.path.insert(0, r"scratch/y0-orbits-round25")
from geom import Geom
g=Geom()
j=json.load(open(r"scratch/y0-orbits-round25/stab_results.json"))
fp=j["group"]["free_perms"]
def local_from_hex(h):
    v=int(h,16); orig=[i for i in range(400) if (v>>i)&1]
    f2o={o:i for i,o in enumerate(g.free_to_orig)}
    return [f2o[o] for o in orig]
def img(mask,hi):
    return tuple(sorted(fp[hi][i] for i in mask))
def bits(mask): return tuple(1 if i in set(mask) else 0 for i in range(300))
def canon(mask):
    orb=[img(mask,hi) for hi in range(16)]
    uniq={tuple(x):x for x in orb}
    return min(uniq, key=lambda m: bits(m)), uniq
hints=json.load(open(r"scratch/y0-orbits-round25/tracked_hints.json"))
print("E16 tracked:")
for i,h in enumerate(hints["e16"]):
    m=local_from_hex(h)
    c,uniq=canon(m)
    print(i,"orbit distinct",len(uniq),"canonical bits first20",bits(c)[:20],"canonical",g.mask_hex(c)[:24],"stabilizes?",all(tuple(sorted(fp[hi][k] for k in m))==tuple(sorted(m)) for hi in [0]))
    print("   canonical is tracked?",c in [local_from_hex(x) for x in hints["e16"]],"index",next((k for k,x in enumerate(hints["e16"]) if local_from_hex(x)==c),None))
    # which g maps m to canonical
    print("   g mapping to canon:",[hi for hi in range(16) if tuple(sorted(fp[hi][k] for k in m))==c])
