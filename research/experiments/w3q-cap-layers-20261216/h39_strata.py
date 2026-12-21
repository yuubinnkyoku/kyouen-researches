import json, time, geom, layers
t = time.time()
b = geom.hermitian(3)
cs = layers.strata_census(b, nmax=3)
d = {"%s|%d" % (blk, size): c for (blk, size), c in sorted(cs.items())}
json.dump(d, open("output/h39_strata.json", "w", encoding="utf-8", newline="\n"), indent=1, sort_keys=True)
print(json.dumps(d, sort_keys=True))
print("secs", round(time.time()-t, 1))