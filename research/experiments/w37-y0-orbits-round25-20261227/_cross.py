import json, pathlib, re
root=pathlib.Path(r"research/experiments")
j=json.load(open(r"scratch/y0-orbits-round25/stab_results.json"))
newE16=[a for a in j["E16"]["new_E16_images_outside_tracked4"]]
allE24=j["E24"]["new_E24_images_outside_tracked3"]
# gather tracked files of y0 experiments, small text/json only
files=[]
for d in root.glob("w37-y0-*"):
    for p in d.rglob("*"):
        if p.is_file() and p.stat().st_size<5_000_000 and p.suffix.lower() in (".json",".txt",".md",".tsv",".jsonl",".csv"):
            files.append(p)
print("tracked y0 candidate files",len(files))
def found(hexs,prefixlen=20):
    pref={h[:prefixlen]:h for h in hexs}
    hits={h:[] for h in hexs}
    for p in files:
        try: t=p.read_text(encoding="utf-8",errors="ignore")
        except: continue
        for pr,h in pref.items():
            if pr in t:
                hits[h].append(str(p.relative_to(root)))
    return hits
print("=== new E16 (4) hits in tracked y0 files")
h=found([a["hex"] for a in newE16],16)
for k,v in h.items(): print(k[:20],len(v),v[:4])
print("=== new E24 images outside tracked3 hits")
h24=found([a["hex"] for a in allE24],16)
notfound=[k for k,v in h24.items() if not v]
print("total",len(allE24),"already appear in tracked files",len(allE24)-len(notfound),"not appearing",len(notfound))
for k in notfound[:10]: print("  absent",k[:24])
# round21 results_summary details
rs=json.load(open(root/"w37-y0-plateau-round21-20261227/results_summary.json"))
print("round21 keys",list(rs.keys())[:30])
for k in rs:
    if "E24" in k or "E16" in k or "hex" in k.lower():
        v=rs[k]
        print(" key",k,type(v).__name__, (len(v) if hasattr(v,"__len__") else ""))
