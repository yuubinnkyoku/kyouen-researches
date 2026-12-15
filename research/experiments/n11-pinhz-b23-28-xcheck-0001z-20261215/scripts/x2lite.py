#!/usr/bin/env python3
"""x2lite.py <repo-root> -- independent (mount-less) cross-check of the
pin-horizon kits b23-b28 against their claim logs, as run by the 0001z
third-party xcheck (2026-12-15). Zero import of kit code; parses the
claim logs and kit raws independently. Expects a checkout whose
research/experiments/ and research/log/ hold the six kits and claims."""
import re, sys, os
ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
E = os.path.join(ROOT, "research/experiments")
L = os.path.join(ROOT, "research/log")
KITS = {
  23: ("n11-pinhorizon23-side-2050z-20261214", "2026-12-14-n11-pinhorizon23-side-claim-2050z.md"),
  24: ("n11-pinhorizon24-side-2010z-20261214", "2026-12-14-n11-pinhorizon24-side-claim-2010z.md"),
  25: ("n11-pinhorizon25-side-2050z-20261214", "2026-12-14-n11-pinhorizon25-side-claim-2050z.md"),
  26: ("n11-pinhorizon26-side-2010z-20261214", "2026-12-14-n11-pinhorizon26-side-claim-2010z.md"),
  27: ("n11-pinhorizon27-side-2115z-20261214", "2026-12-14-n11-pinhorizon27-side-claim-2115z.md"),
  28: ("n11-pinhorizon28-side-2139z-20261214", "2026-12-14-n11-pinhorizon28-side-claim-2139z.md"),
}
checks = 0; bad = []
def CK(cond, label):
    global checks
    checks += 1
    if not cond: bad.append(label)
def parse_claim(path):
    txt = open(path).read()
    rows = []
    for m in re.finditer(r"- (r\d+) \(partner (r\d+), ([^)]*)\):\n\s+gate `([^`]+)`;\n\s+third `([^`]+)`", txt):
        rows.append({"row": m.group(1), "partner": m.group(2), "lane": m.group(3),
                     "gate": m.group(4), "third": m.group(5)})
    tbl = {}
    for m in re.finditer(r"\| (r\d+) \| (r\d+) \| ([0-9]+):([0-9]+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \((\d+)(?:st|nd|rd|th)\)", txt):
        tbl[m.group(1)] = {"partner": m.group(2), "lo": m.group(3), "hi": m.group(4),
                           "s5": m.group(5), "legal": m.group(6), "rowclass": m.group(7),
                           "pclass": m.group(8), "lane_ord": m.group(9)}
    return rows, tbl
all_far_rows = {}
for N, (K, C) in KITS.items():
    kd = os.path.join(E, K)
    rows, tbl = parse_claim(os.path.join(L, C))
    CK(len(rows) == 6, f"b{N}: claim has 6 row blocks (got {len(rows)})")
    for r in rows:
        rid, pid = r["row"], r["partner"]
        all_far_rows.setdefault(rid, []).append(N)
        t = tbl.get(rid)
        CK(t is not None, f"b{N} {rid}: claim table row present")
        if not t: continue
        CK(t["partner"] == pid, f"b{N} {rid}: table partner == block partner")
        g = r["gate"].split(",")
        CK(len(g) == 5, f"b{N} {rid}: gate pin 5 fields")
        gf = open(f"{kd}/output/{rid}.gate.fields4-8").read().strip()
        CK(gf == r["gate"], f"b{N} {rid}: gate.fields4-8 == claim pin")
        for pp in range(1, 5):
            po = open(f"{kd}/output/{rid}.15000000.pp{pp}.out").read()
            line = [l for l in po.splitlines() if l.startswith("replay,")][0]
            f = line.split(",")
            CK(",".join(f[3:8]) == r["gate"], f"b{N} {rid}: pp{pp} fields4-8 == pin")
            CK(f[9] == t["lo"] and f[10] == t["hi"], f"b{N} {rid}: pp{pp} key lo/hi == table")
        dn = open(f"{kd}/output/{rid}.done").read().split()
        CK(dn[0] == g[3] and dn[1] == g[4] and dn[2] == g[2], f"b{N} {rid}: done marker == pin")
        ta = open(f"{kd}/output/{rid}.third.A.15000000").read().strip().split(",")
        tb = open(f"{kd}/output/{rid}.third.B.15000000").read().strip().split(",")
        CK(len(ta) >= 13 and len(tb) >= 13, f"b{N} {rid}: third lines complete")
        def core(f): return f[2:8] + f[9:]
        CK(core(ta) == core(tb), f"b{N} {rid}: third A/B pair-identical")
        CK(",".join(core(ta)) == r["third"], f"b{N} {rid}: third A core == claim pin")
        wit = open(f"{kd}/input/{pid}.third.A.15000000.witness").read().strip().split(",")
        CK(len(wit) >= 13, f"b{N} {rid}: witness complete")
        CK(core(wit) == core(ta), f"b{N} {rid}: witness core == far-row third core")
        CK(wit[1] == pid[1:], f"b{N} {rid}: witness id == partner")
        td = open(f"{kd}/output/{rid}.third.done").read().split()
        CK(td[0] == ta[5] and td[1] == ta[6] and td[2] == "15000000" and td[3] == "pair-identical",
           f"b{N} {rid}: third.done consistent")
        CK(ta[5] == wit[5], f"b{N} {rid}: WIN/LOSS form agreement far vs partner")
        CK(ta[5] == g[3], f"b{N} {rid}: gate result == third result")
        ic = open(f"{kd}/input/{rid}.input.csv").read().strip().split(",")
        CK(ic[0] == "target" and ic[3] == t["lo"] and ic[4] == t["hi"] and ic[5] == t["legal"],
           f"b{N} {rid}: input.csv key == claim table")
        wl = open(f"{kd}/input/worklist-lines-for-{rid}.txt").read().strip().splitlines()
        hdr = wl[0].split(",")
        CK(hdr[0] == "probe_order", f"b{N} {rid}: worklist header")
        ents = [dict(zip(hdr, l.split(","))) for l in wl[1:]]
        CK(len(ents) == 2, f"b{N} {rid}: group exactly-2-member")
        ids = {e["probe_order"] for e in ents}
        CK(rid[1:] in ids and pid[1:] in ids, f"b{N} {rid}: far+partner in worklist group")
        keys = {(e["s5_index"], e["lo"], e["hi"], e["legal"]) for e in ents}
        CK(len(keys) == 1, f"b{N} {rid}: group shares exact string key")
        k = list(keys)[0]
        CK(k[1] == t["lo"] and k[2] == t["hi"] and k[0] == t["s5"] and k[3] == t["legal"],
           f"b{N} {rid}: group key == claim table")
        for e in ents:
            if e["probe_order"] == rid[1:]:
                CK(e["serving_class"] == t["rowclass"], f"b{N} {rid}: row class == table")
for rid, kits in all_far_rows.items():
    CK(len(kits) == 1, f"row {rid} appears in multiple kits: {kits}")
for N, (K, C) in KITS.items():
    ml = open(os.path.join(E, K, "output/measure.log")).read()
    CK(f"PINHZ{N}_START" in ml, f"b{N}: START in measure.log")
    CK(f"PINHZ{N}_DONE" in ml, f"b{N}: DONE in measure.log")
print(f"X2LITE_OK checks={checks} BAD={len(bad)}")
for b in bad[:30]: print("BAD", b)
sys.exit(1 if bad else 0)
