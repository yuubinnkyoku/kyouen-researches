import json, pathlib, struct, hashlib
root = pathlib.Path(r"C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches")
out = root / "scratch/known-anchor-gen-round41"
inp = out / "inputs"
d = json.load(open(inp / "anchor_stats.json"))
lines = d["lines"]
assert len(lines)==400 and all(len(l)==8 and len(set(l))==8 for l in lines)
with open(out/"lines_400x8.u16","wb") as f:
    for l in lines:
        f.write(struct.pack("<8H", *l))
# seeds: first occurrence per label in targets10080_labeled.txt
labels = {}
rows = []
for i, line in enumerate(open(inp/"targets10080_labeled.txt")):
    parts=line.split()
    assert len(parts)==2
    hx, lab=parts
    assert len(hx)==100, (i,len(hx))
    rows.append((hx,lab,i))
    if lab not in labels: labels[lab]=(hx,i)
print("label first rows:", {k:(v[1],v[0][:16]) for k,v in sorted(labels.items())})
with open(out/"seeds.tsv","w") as f:
    f.write("#label\trow_index_0based\tmask_hex\tfirst16hexdigits\n")
    for lab in sorted(labels):
        hx,i=labels[lab]
        f.write(f"{lab}\t{i}\t{hx}\n")
# also make binary seed masks (7 u64 LE each) + labels for convenience
with open(out/"seeds.bin","wb") as f:
    for lab in sorted(labels):
        hx,i=labels[lab]
        m=int(hx,16)
        assert m < (1<<400)
        f.write(struct.pack("<7Q", *[(m>>(64*w))&((1<<64)-1) for w in range(7)]))
print("Y0 hex check:", hex(int(d["Y0"],16))[:24], "X0 len", len(d["X0"]), "C4", d["C4"], "sat", d["sat"])
# hashes
for name in ["seeds.tsv","lines_400x8.u16"]:
    print(name, hashlib.sha256(open(out/name,"rb").read()).hexdigest())
