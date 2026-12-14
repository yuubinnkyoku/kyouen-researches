#!/usr/bin/env python3
"""X3: cross-context duplicate-measurement scan for the 19 far rows (+19 partners)
discharged in pin-horizon batches 18/19/20, across all pin-horizon banks and
third60m/esc battery dirs in the mount. A far row appearing in ANY other bank or
battery (b1-b22, third60m, esc) is a potential double-measurement; values must
be node-exact at the same cap or verdict-consistent at other caps."""
import json, os, re, sys

M = "/home/user/knowledge/kyouen-research"
pins = json.load(open("pins.json"))
far = set(); partners = set()
for n in ("11","12","18","19","20"):
    for p in pins[n]:
        far.add(p["row"]); partners.add(p["partner"])
targets = {f"r{r}": ("far", r) for r in far} | {f"r{r}": ("partner", r) for r in partners}

hits = []
dirs = [d for d in os.listdir(M) if re.match(r"(_n11-pinhorizon.*bank|-n11.*third60m.*battery|_n11.*third60m.*battery|_n11.*esc.*battery|_n11-.*-battery)", d)]
print("scan dirs:", len(dirs))
for d in sorted(dirs):
    full = os.path.join(M, d)
    try:
        names = os.listdir(full)
    except Exception:
        continue
    for nm in names:
        m = re.match(r"r(\d+)\.(done|third\.done)$", nm)
        if m and f"r{m.group(1)}" in targets:
            kind, rid = targets[f"r{m.group(1)}"]
            val = open(os.path.join(full, nm)).read().strip()
            hits.append({"dir": d, "row": m.group(1), "kind": kind, "marker": nm, "value": val})
# also scan the three kits' own banks (expected: exactly the 19 far rows)
own = {"_n11-pinhorizon11-side-1808z-20261214-bank","_n11-pinhorizon12-side-1808z-20261214-bank","_n11-pinhorizon18-side-1930z-20261214-bank","_n11-pinhorizon19-side-2010z-20261214-bank","_n11-pinhorizon20-side-1930z-20261214-bank"}
dup = {}
for h in hits:
    dup.setdefault((h["kind"], h["row"]), []).append((h["dir"], h["marker"], h["value"]))
conflicts = []
for (kind, row), lst in sorted(dup.items()):
    if kind == "far":
        ownbanks = [x for x in lst if x[0] in own]
        others = [x for x in lst if x[0] not in own]
        if others:
            conflicts.append(("FAR row in non-own context", row, others))
    else:
        # partner rows may appear in batteries; record for verdict-consistency
        pass
print(json.dumps({"hits": len(hits), "far_rows_with_hits": sorted(set(r for (k,r) in dup if k=="far")),
                 "partner_rows_with_hits": sorted(set(r for (k,r) in dup if k=="partner")),
                 "conflicts": conflicts}, indent=1))
json.dump({"hits": hits, "conflicts": conflicts}, open("x3_report.json","w"), indent=1)
