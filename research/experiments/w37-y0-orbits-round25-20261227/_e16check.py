import json
j=json.load(open(r"scratch/y0-orbits-round25/stab_results.json"))
G=j["group"]; fp=[tuple(p) for p in G["free_perms"]]; orders=[m["order"] for m in G["matrices"]]
def compose(a,b): return tuple(a[b[i]] for i in range(len(b)))
labels=["E16_0","E16_1","E16_2","E16_3"]
E=j["E16"]; ai=E["all_images"]
# assign labels to all8 sorted hex: tracked or newA/ B
hexes=sorted(ai)
ids={h:("T%d"%ai[h]["tracked_idx"] if ai[h]["tracked_idx"] is not None else "N"+str(k)) for k,h in enumerate(hexes)}
def lab(h): return ids[h]
def imgmask(mask,hi): return tuple(sorted(fp[hi][i] for i in mask))
def loc(h):
 v=int(h,16); o=[i for i in range(400) if (v>>i)&1]; return tuple(sorted(o))
# free local mapping not needed: use hex directly by converting image fp on local; instead map hex via index in all_images
# For permutation action, use canonical original mask -> local via geom
import sys; sys.path.insert(0,r"scratch/y0-orbits-round25"); from geom import Geom
g=Geom(); f2o={o:i for i,o in enumerate(g.free_to_orig)}
def maskloc(h): return tuple(sorted(f2o[o] for o in loc(h)))
loc_of={h:maskloc(h) for h in hexes}
# image hex function: apply free perm to local then map back to hex
def hexof(m): return g.mask_hex(list(m))
print("E16 images labels:")
for h in hexes:
 a=ai[h]; print(" ",lab(h),"tracked",a["tracked_idx"],"low103",a["low_points_line103"],"low117",a["low_points_line117"],"low",a["low"][:4],"hex",h[:28])
print("orbits of tracked seeds:")
orbmap={}
for i,r in enumerate(E["seeds"]):
 mem=[lab(h) for h in r["orbit_hexes"]]; print(" tracked",i,"orbit",mem)
print("explicit stabilizers for all E16 images:")
for h in hexes:
 locm=loc_of[h]
 stab=[hi for hi in range(16) if tuple(sorted(fp[hi][k] for k in locm))==locm]
 print(" ",lab(h),"stab",stab,"orders",[orders[x] for x in stab])
# check closure of each stab and whether normal
def closure(gens):
 s={tuple(range(300))}; fr=[tuple(range(300))]
 while fr:
  nx=[]
  for w in fr:
   for gp in gens:
    wg=compose(gp,w)
    if wg not in s: s.add(wg); nx.append(wg)
  fr=nx
 return s
for h in hexes:
 locm=loc_of[h]; stab=[hi for hi in range(16) if tuple(sorted(fp[hi][k] for k in locm))==locm]
 cl=closure([fp[x] for x in stab]); assert len(cl)==len(stab)
# stabilizers equal for labels:
for name in ["T0","T1","T2","T3"]:
 h=[h for h in hexes if ids[h]==name][0]; locm=loc_of[h]; stab=frozenset(hi for hi in range(16) if tuple(sorted(fp[hi][k] for k in locm))==locm)
 print(name,"stab frozen",sorted(stab),"conjugates:")
 conj=set()
 for gidx in range(16):
  # conjugate of subgroup by g: g * stab * g^-1 as permutation index; find inverse of fp[gidx]
  gp=fp[gidx]; inv=tuple(gp.index(i) for i in range(300))
  c=set()
  for hi in stab:
   cp=compose(gp,compose(fp[hi],inv))
   c.add(fp.index(cp))
  conj.add(frozenset(c))
 print("   conjugates",[sorted(c) for c in conj])
