import json
p=json.load(open("orbit_counts_partial.json"))
nz=p["nonzero"]
tot=0
for k,v in sorted(nz.items(), key=lambda kv:-kv[1]["orbit_size"]):
    print(k, "size",v["orbit_size"],"count",v["count"],"nreq",v["nreq"])
    tot+=v["orbit_size"]*v["count"]
print("weighted overcount:",tot)
