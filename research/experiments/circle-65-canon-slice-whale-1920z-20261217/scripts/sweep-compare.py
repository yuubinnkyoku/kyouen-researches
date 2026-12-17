import json, subprocess, itertools, hashlib
clusters = {
  1: [269442, 269443, 269445, 269450],
  6: [9, 11],
  9: [96581, 96583],
  11: [269386, 269388],
  13: [269372, 269374],
  17: [96563, 96565],
  19: [269356, 269358],
  23: [269338, 269340],
}
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
results = []
allpass = True
for cl, members in sorted(clusters.items()):
    pairs = []
    for a, b in itertools.combinations(members, 2):
        r = subprocess.run(["node","xcheck-tree.js",f"sweep/pa-{a}.jsonl",f"sweep/pa-{b}.jsonl"],capture_output=True,text=True)
        d = json.loads(r.stdout)
        pairs.append({"pair": f"{a} vs {b}", "splits": d["commonSplits"], "mismatch": d["mismatch"], "onlyA": d["onlyA"], "onlyB": d["onlyB"], "identical": d["identical"]})
        if not d["identical"]: allpass = False
    sizes = {str(m): {"bytes": len(open(f"sweep/pa-{m}.jsonl","rb").read()), "sha256": sha(f"sweep/pa-{m}.jsonl")} for m in members}
    results.append({"cluster": cl, "members": members, "pairs": pairs, "phaseARecords": sizes})
out = {
 "mode": "whale-band-split-tree-sweep",
 "thresh": 10000000000,
 "method": "fresh-start phase A (canon65par.js canon-slice65 --thresh 1e10 --only empty, DP only) per orbit, then pairwise c0/c1 map comparison within each same-e cluster (xcheck-tree.js)",
 "clustersSweptThisSession": sorted(clusters.keys()),
 "priorEvidence": {
   "cluster 0": "96597 vs 96599, 3872/3872 at thresh 1e9, this session (xcheck-96597-96599-split-tree.json)",
   "cluster 2": "269466 vs 269468, 461/461 (kit circle-65-whale-record-audit-1840z)",
   "cluster 5": "269410/269412/269414/269416 all pairwise 1203/1203 at thresh 1e10 (kit circle-65-slice-parallel-1840z)"},
 "result": results,
 "allClustersIdentical": allpass,
 "note": "single-member clusters (3,4,7,8,10,12,14,15,16,18,20,21,22,24,25,26,27,28,29,30) have no same-e comparison partner; nothing to verify beyond e invariance (enforced by canon-plan65 orbit construction)",
 "regenerable": "all pa-*.jsonl are deterministic pure-DP products regenerable in seconds from plan65; sweep/pa-*.jsonl not published individually (summary + sha256s here; recipe = scripts/sweep-phaseA.sh + xcheck-tree.js)"
}
open("whale-band-split-tree-sweep.json","w").write(json.dumps(out, indent=1) + "\n")
print(json.dumps({"allClustersIdentical": allpass, "clusters": [(r["cluster"], [(p["pair"], p["splits"], p["identical"]) for p in r["pairs"]]) for r in results]}, indent=1))
