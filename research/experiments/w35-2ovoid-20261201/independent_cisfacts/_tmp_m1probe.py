import time
from stage2_search import build_masks, search_m1
t=time.time()
masks = build_masks()
print("masks", masks["v"], masks["b"], "in", round(time.time()-t,2), "s")
# short probe of the m=1 search: 20 s cap, see node growth
r = search_m1(masks, time_cap=20.0)
print({k: (v if k!="sols" else len(v)) for k,v in r.items()})
