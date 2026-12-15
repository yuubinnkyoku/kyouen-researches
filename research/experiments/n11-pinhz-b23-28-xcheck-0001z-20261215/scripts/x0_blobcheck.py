import hashlib, json, os, sys
BASE = "/home/user/kwork/xcheck0001z"
kits = ["n11-pinhorizon23-side-2050z-20261214","n11-pinhorizon24-side-2010z-20261214",
        "n11-pinhorizon25-side-2050z-20261214","n11-pinhorizon26-side-2010z-20261214",
        "n11-pinhorizon27-side-2115z-20261214","n11-pinhorizon28-side-2139z-20261214"]
def blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\x00" % len(data) + data).hexdigest()
total = 0; bad = []; okc = 0
for K in kits:
    listing = json.load(open(f"{BASE}/listing-{K}.json"))
    for sub, arr in listing.items():
        for e in arr:
            if e.get("type") != "file": continue
            rel = ("" if sub == "root" else sub + "/") + e["name"]
            p = f"{BASE}/kits/{K}/{rel}"
            total += 1
            if not os.path.exists(p):
                bad.append((K, rel, "MISSING")); continue
            data = open(p, "rb").read()
            if len(data) != e["size"] or blob_sha(data) != e["sha"]:
                bad.append((K, rel, f"len {len(data)}!={e['size']} sha {blob_sha(data)[:12]}!={e['sha'][:12]}"))
            else: okc += 1
print(f"X0_BLOBCHECK files={total} OK={okc} BAD={len(bad)}")
for b in bad[:20]: print("BAD", b)
sys.exit(1 if bad else 0)
