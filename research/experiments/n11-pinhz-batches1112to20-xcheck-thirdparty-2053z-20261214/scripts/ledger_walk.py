#!/usr/bin/env python3
"""Independent ledger walk (dumper convention: r<N>.done / r<N>.esc.done /
r<N>.third.done markers, _n11* dirs only). Collects per-row measurement evidence
for the obligation recount. Checkpoints to ledger_walk.json so it can resume."""
import json, os, re, sys

M = "/home/user/knowledge/kyouen-research"
OUT = "/home/user/kwork/xck2053z/ledger_walk.json"
ckpt = {}
if os.path.exists(OUT):
    ckpt = json.load(open(OUT))
done_dirs = set(ckpt.get("done_dirs", []))
rows = ckpt.get("rows", {})

tops = sorted(d for d in os.listdir(M) if d.startswith("_n11") and os.path.isdir(os.path.join(M, d)))
todo = [d for d in tops if d not in done_dirs]
LIMIT = int(sys.argv[1]) if len(sys.argv) > 1 else 120
pat = re.compile(r"r(\d+)\.(done|esc\.done|third\.done)$")
pppat = re.compile(r"r(\d+)\.15000000\.pp([1-4])\.out$")
thirdpat = re.compile(r"r(\d+)\.third\.[AB]\.15000000$")
for d in todo[:LIMIT]:
    done_dirs.add(d)
    base = os.path.join(M, d)
    for root, dirs, files in os.walk(base):
        # skip heavy non-measurement subtrees (bin/, third/)
        dirs[:] = [x for x in dirs if x not in ("bin",)]
        for nm in files:
            m = pat.match(nm)
            if m:
                rid = m.group(1); kind = m.group(2)
                e = rows.setdefault(rid, {"done": [], "esc": [], "third": [], "pp": 0, "thirdAB": 0})
                slot = "done" if kind == "done" else ("esc" if kind == "esc.done" else "third")
                e[slot].append(f"{d}:{os.path.relpath(root, base)}")
                continue
            m = pppat.match(nm)
            if m:
                e = rows.setdefault(m.group(1), {"done": [], "esc": [], "third": [], "pp": 0, "thirdAB": 0})
                e["pp"] += 1
                continue
            m = thirdpat.match(nm)
            if m:
                e = rows.setdefault(m.group(1), {"done": [], "esc": [], "third": [], "pp": 0, "thirdAB": 0})
                e["thirdAB"] += 1
json.dump({"done_dirs": sorted(done_dirs), "rows": rows, "total_top": len(tops)}, open(OUT, "w"))
print(f"walked {min(LIMIT, len(todo))} this round; cumulative {len(done_dirs)}/{len(tops)} top dirs; rows with evidence: {len(rows)}")
