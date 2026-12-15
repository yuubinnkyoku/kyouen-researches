#!/usr/bin/env python3
"""x3lite.py -- series-wide claim-level duplicate-claim scan (repo-only).
Extracts far rows from all pin-horizon claim commit messages and finds
duplicate claims; classifies against known disclosed reclaims/overlaps."""
import json, re, sys
msgs = json.load(open("claimmsgs.json"))
claims = []
for m in msgs:
    t = m["msg"]
    if re.match(r"claim \(", t) or re.match(r"log: \d{4}z claim:", t):
        if "orphan-reclaim" in t or "orphan reclaim" in t or "reclaim" in t.lower():
            kind = "reclaim"
        elif "xcheck" in t.lower():
            kind = "xcheck"
        else:
            kind = "batch"
        # extract far rows: left-hand tokens of == (possibly rA+rB==rC or rA/rB==rC)
        far = []
        for mm in re.finditer(r"((?:r\d+[+/]?)+)==(r\d+)", t):
            left = mm.group(1)
            far += re.findall(r"r\d+", left)
        if far:
            claims.append({"sha": m["sha"], "date": m["date"], "kind": kind, "far": far, "msg": t[:100]})
rows = {}
for c in claims:
    if c["kind"] == "xcheck":
        continue  # xcheck claims re-state rows of existing kits, not new measurements
    for r in c["far"]:
        rows.setdefault(r, []).append(c)
dups = {r: cs for r, cs in rows.items() if len(cs) > 1}
print(f"X3LITE claims={len(claims)} far-rows={len(rows)} dup-rows={len(dups)}")
for r, cs in sorted(dups.items()):
    print(f"DUP {r}: " + " | ".join(f"{c['sha'][:8]} {c['date'][11:19]} {c['kind']}" for c in cs))
total_far = sum(len(c["far"]) for c in claims)
print(f"total far-row claims={total_far}")
