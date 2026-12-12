#!/usr/bin/env python3
# gen_x1_1520z.py — 1520z kit の輸送ピン検証記録（fix 3f0ba36f 後の状態）。
import json, hashlib, os
from datetime import datetime, timezone

now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
base = "/home/user/kit1520z"
x1 = {"check": "X1_1520z_transport_pins", "ts": now, "files": {}}
for root, dirs, files in os.walk(base):
    dirs.sort()
    for fn in sorted(files):
        p = os.path.join(root, fn)
        rel = os.path.relpath(p, base)
        x1["files"][rel] = hashlib.sha256(open(p, "rb").read()).hexdigest()
man = {}
for line in open(os.path.join(base, "MANIFEST-sha256")):
    if line.startswith("#"):
        continue
    parts = line.split()
    if len(parts) == 2:
        man[parts[1]] = parts[0]
mismatches = {k: {"local": x1["files"].get(k), "published": v}
              for k, v in man.items() if x1["files"].get(k) != v}
x1["published_manifest"] = man
x1["mismatches"] = mismatches
x1["history"] = [
    "initial fetch (~15:31Z, state after [2/3]): scripts/embed_gen.py sha256 20058af8... "
    "did NOT match MANIFEST pin bbb99818... (8/9 files matched)",
    "lane self-fix commit 3f0ba36f (15:32:23Z) replaced embed_gen.py with the "
    "MANIFEST-pin version; re-fetch confirms 9/9",
]
x1["result"] = "PASS" if not mismatches and set(man) == set(x1["files"]) - {"MANIFEST-sha256"} else "FAIL"
json.dump(x1, open("/home/user/kit1520z-xcheck/output/x1_1520z_pins.json", "w"), indent=1)
print("X1(1520z):", x1["result"], "| files:", len(x1["files"]) - 1, "| manifest:", len(man))
