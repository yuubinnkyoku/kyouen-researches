#!/usr/bin/env python3
"""dump_ledger.py -- walk knowledge mount, dump every r<row>.done/.third.done
measurement with its source dir into a JSON ledger (for the dup audit)."""
import os, re, json, sys

KM = "/home/user/knowledge/kyouen-research"
done_re = re.compile(r"^r(\d+)\.done$")
ledger = {}
n_dirs = 0
for root, dirs, files in os.walk(KM):
    if root == KM:
        dirs[:] = [d for d in dirs if d.startswith("_n11")]
    n_dirs += 1
    for fn in files:
        m = done_re.match(fn)
        if not m:
            continue
        row = int(m.group(1))
        path = os.path.join(root, fn)
        try:
            with open(path) as f:
                parts = f.read().split()
        except Exception:
            continue
        if len(parts) < 3:
            continue
        try:
            gres, gnodes, gcap = int(parts[0]), int(parts[1]), int(parts[2])
        except ValueError:
            continue
        gindef = "indef" in parts
        tres = tnodes = tcap = None
        tpair = None
        tp = os.path.join(root, f"r{row}.third.done")
        if os.path.exists(tp):
            try:
                with open(tp) as f:
                    t = f.read().split()
                if len(t) >= 3:
                    tres, tnodes, tcap = int(t[0]), int(t[1]), int(t[2])
                    tpair = "pair-identical" if "pair-identical" in t else ("indef" if "indef" in t else "other")
            except Exception:
                pass
        ledger.setdefault(row, []).append({
            "src": os.path.relpath(root, KM),
            "gate": [gres, gnodes, gcap, gindef],
            "third": [tres, tnodes, tcap, tpair] if tres is not None else None,
        })
out = sys.argv[1] if len(sys.argv) > 1 else "ledger.json"
with open(out, "w") as f:
    json.dump({"dirs_walked": n_dirs, "rows": ledger}, f)
print(f"dirs_walked={n_dirs} rows_with_measurements={len(ledger)}", flush=True)
