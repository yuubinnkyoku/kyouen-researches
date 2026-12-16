#!/usr/bin/env python3
"""compare_controls.py — width85 xcheck (1430z): compare re-run controls with the
published kit outputs. CTRL-A/CTRL-B states are compared byte-wise with elapsedMs
stripped (machine timing); ACCT/AUDIT/SURV outputs are compared as raw bytes."""
import json, hashlib, sys

def strip(p):
    d = json.load(open(p)); d.pop("elapsedMs", None)
    return json.dumps(d, sort_keys=True)

checks = []
def chk(name, ok, detail=""):
    checks.append(f"{'PASS' if ok else 'BAD'} {name} {detail}")

a = [strip(f"output_xcheck/state_w26_L12_run{i}.json") for i in (1,2,3)]
chk("CTRLA-3x-byte-identical", a[0]==a[1]==a[2])
chk("CTRLA-vs-published", a[0]==strip("output/state_w26_L12_ctrlA.json"))
d = json.load(open("output_xcheck/state_w26_L12_run1.json"))
chk("CTRLA-verdict-fields", d["done"] and d["survivors"]==1 and d["leaves"]==1 and d["totalNodes"]==1270, f"surv={d['survivors']} nodes={d['totalNodes']}")

b = [strip(f"output_xcheck/state_w69_L17_run{i}.json") for i in (1,2,3)]
chk("CTRLB-3x-byte-identical", b[0]==b[1]==b[2])
chk("CTRLB-vs-published", b[0]==strip("output/state_w69_L17_ctrlB.json"))
d = json.load(open("output_xcheck/state_w69_L17_run1.json"))
chk("CTRLB-verdict-fields", d["done"] and d["survivors"]==0 and d["totalNodes"]==122980751 and len(d["chunks"])==52 and d.get("capEscalations",0)==0, f"nodes={d['totalNodes']} chunks={len(d['chunks'])}")

for tag, pat, pubf in [("ACCT","output_xcheck/acct_L18_run{}.json","output/acct_L18.json"),
                       ("AUDIT","output_xcheck/audit_run{}.json","output/audit_log.json"),
                       ("SURV","output_xcheck/ctrlA_survivor_run{}.json","output/ctrlA_survivor_check.json")]:
    xs = [open(pat.format(i),"rb").read() for i in (1,2,3)]
    chk(f"{tag}-3x-byte-identical", xs[0]==xs[1]==xs[2])
    chk(f"{tag}-vs-published", xs[0]==open(pubf,"rb").read())

print("\n".join(checks))
nb = sum(1 for c in checks if c.startswith("BAD"))
print(f"SUMMARY: PASS={len(checks)-nb} BAD={nb}")
sys.exit(1 if nb else 0)
