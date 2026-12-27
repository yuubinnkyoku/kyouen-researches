import json, pathlib, collections
root=pathlib.Path(r"research/experiments")
j=json.load(open(r"scratch/y0-orbits-round25/stab_results.json"))
allimgs=j["E24"]["new_E24_images_outside_tracked3"]
print("unique new E24 count",len(allimgs),len(set(a["hex"] for a in allimgs)))
rs=json.load(open(root/"w37-y0-plateau-round21-20261227/results_summary.json"))
print("round21 E24_new_masks",type(rs["E24_new_masks"]),len(rs["E24_new_masks"]))
print(str(rs["E24_new_masks"])[:800])
print("distinct_E24_observed_after_round21_at_least",rs["distinct_E24_observed_after_round21_at_least"],"round19 census",rs["round19_known_E24_census_rebuilt"])
# search exact full hex across tracked y0 files
files=[]
for d in root.glob("w37-y0-*"):
    for p in d.rglob("*"):
        if p.is_file() and p.stat().st_size<20_000_000 and p.suffix.lower() in (".json",".txt",".md",".tsv",".jsonl",".csv"):
            files.append(p)
hits=collections.defaultdict(list)
notfound=[]
for a in allimgs:
    h=a["hex"]; hit=[]
    for p in files:
        try:t=p.read_text(encoding="utf-8",errors="ignore")
        except:continue
        if h in t: hit.append(str(p.relative_to(root)))
    if hit: hits[h]=hit
    else: notfound.append(h)
print("files scanned",len(files),"exact hits",len(hits),"not found",len(notfound))
byfile=collections.Counter()
for h,v in hits.items():
 for f in v: byfile[f]+=1
for f,c in byfile.most_common(15): print(" ",c,f)
