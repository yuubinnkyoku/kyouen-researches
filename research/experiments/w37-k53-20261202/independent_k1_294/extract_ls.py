"""Extract the best independent set found by local_search.py into a label file."""
import json
import sys

src = sys.argv[1] if len(sys.argv) > 1 else "ls_294.log"
dst = sys.argv[2] if len(sys.argv) > 2 else "w294_ls31.txt"
best = None
for ln in open(src, encoding="utf-8"):
    if '"improve"' in ln:
        d = json.loads(ln)
        if best is None or d["size"] > best["size"]:
            best = d
print("best size", best["size"])
with open(dst, "w", encoding="utf-8") as f:
    f.write(str(best["size"]) + "\n")
    for v in sorted(best["set"]):
        f.write(f"{v}\n")
