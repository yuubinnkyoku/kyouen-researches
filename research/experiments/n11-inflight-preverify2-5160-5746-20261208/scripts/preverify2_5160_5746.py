#!/usr/bin/env python3
"""preverify2_5160_5746.py -- second in-flight pre-verify snapshot (~17:44Z)
of the class-5160 and class-5746 lanes. Read-only; from-scratch parser
(same checks as the 17:21Z preverify 1e745dba, plus r1412 external
resolution disclosure vs the 224th-kit-adjacent lane record)."""
import os, sys, re

BASE = "/home/user/kwork/pv2"
LANES = {
    "5160": dict(dir=f"{BASE}/snap5160", rows=range(1396, 1451), wl="/home/user/kwork/pv/lane5160/input/probe-worklist.csv"),
    "5746": dict(dir=f"{BASE}/snap5746", rows=range(5390, 5448), wl="/home/user/kwork/pv/lane5746/input/probe-worklist.csv"),
}
ANCHORS = {
    ("5746", 5390): dict(expect="LOSS", gate_nodes=2237400, third_nodes=2535639, partner="r140"),
    ("5746", 5391): dict(expect="WIN", gate_nodes=8120312, third_nodes=9415663, partner="r178"),
}

def parse_worklist(path):
    wl = {}
    with open(path) as f:
        for line in f:
            parts = line.strip().split(",")
            if not parts or not parts[0].isdigit():
                continue
            wl[int(parts[0])] = dict(key=parts[2], cap=parts[3], legal=parts[4])
    return wl

def gate_passes(outdir, row):
    res = {}
    for fn in os.listdir(outdir):
        m = re.match(rf"^r{row}\.(\d+)\.pp([1-4])\.out$", fn)
        if not m:
            continue
        cap, pno = int(m.group(1)), int(m.group(2))
        txt = open(os.path.join(outdir, fn), errors="replace").read()
        if "# replay_done" not in txt:
            continue
        for line in txt.splitlines():
            if line.startswith("replay,"):
                res.setdefault(cap, {})[pno] = line.split(",")
    return res

def third_pairs(outdir, row):
    files = {}
    for fn in os.listdir(outdir):
        m = re.match(rf"^r{row}\.third\.([AB])\.(\d+)$", fn)
        if m:
            files[(m.group(1), int(m.group(2)))] = fn
    pairs = {}
    for (side, cap), fn in files.items():
        for line in open(os.path.join(outdir, fn), errors="replace"):
            if line.startswith("third,"):
                pairs.setdefault(cap, {})[side] = line.split(",")
                break
    return {cap: v for cap, v in pairs.items() if "A" in v and "B" in v}

def verdict(res):
    return {1: "WIN", 2: "LOSS", 0: "INDET"}.get(int(res), f"res{res}")

report = []
bad = 0
for lane, cfg in LANES.items():
    outdir = os.path.join(cfg["dir"], "output")
    wl = parse_worklist(cfg["wl"])
    seg = {"lane": lane, "win": [], "loss": [], "indef": [], "pending": [], "rows": {}}
    for row in cfg["rows"]:
        w = wl.get(row)
        if w is None:
            continue
        gp = gate_passes(outdir, row)
        tp = third_pairs(outdir, row)
        done_marker = os.path.exists(os.path.join(outdir, f"r{row}.done"))
        if not gp:
            seg["pending"].append(row)
            continue
        cap = max(gp)
        passes = gp[cap]
        sigs = {",".join(p[3:8]) for p in passes.values()}
        rowbad = []
        inflight = (not done_marker) and (len(passes) < 4 or not tp)
        if len(passes) != 4 or len(sigs) != 1:
            if not inflight:
                rowbad.append(f"gate not 4/4 node-exact at cap {cap}: {len(passes)} passes, {len(sigs)} sigs")
        f = list(passes.values())[0]
        key_ok = f[9] == w["key"] and f[10] == w["cap"]
        legal_ok = f[3] == w["legal"]
        if not key_ok: rowbad.append("gate key mismatch")
        if not legal_ok: rowbad.append("gate legal mismatch")
        gres = int(f[6]); gnodes = int(f[7])
        tres = tnodes = None
        if tp:
            tcap = max(tp)
            a, b = tp[tcap]["A"], tp[tcap]["B"]
            na, nb = a[:8] + a[9:], b[:8] + b[9:]
            if na != nb:
                rowbad.append(f"third A/B not node-identical at cap {tcap}")
            tres = int(a[5]); tnodes = int(a[6])
            if a[9] != w["key"] or a[10] != w["cap"]:
                rowbad.append("third key mismatch")
            if a[3] != w["legal"]:
                rowbad.append("third legal mismatch")
            if tres != gres:
                rowbad.append(f"two-impl disagreement gate={gres} third={tres}")
        anc = ANCHORS.get((lane, row))
        ancnote = ""
        if anc:
            ok = verdict(gres) == anc["expect"] and gnodes == anc["gate_nodes"] and tnodes == anc["third_nodes"]
            ancnote = f" anchor={anc['partner']} {'MATCH node-exact' if ok else 'MISMATCH'}"
            if not ok:
                rowbad.append(f"dupkey anchor mismatch vs {anc['partner']}")
        v = verdict(gres) if tres == gres or tres is None else "CONFLICT"
        if tres is None and gres == 0:
            v = "INDET"
        seg["rows"][row] = dict(cap=cap, gres=gres, gnodes=gnodes, tres=tres, tnodes=tnodes,
                                third_cap=max(tp) if tp else None, bad=rowbad, anchor=ancnote)
        if rowbad:
            bad += 1
        if v == "WIN": seg["win"].append(row)
        elif v == "LOSS": seg["loss"].append(row)
        elif v == "INDET": seg["indef"].append(row)
    report.append(seg)

lines = []
for seg in report:
    lines.append(f"== lane {seg['lane']}: WIN {len(seg['win'])} {seg['win']}")
    lines.append(f"   LOSS {len(seg['loss'])} {seg['loss']}")
    lines.append(f"   INDEF {len(seg['indef'])} {seg['indef']}")
    lines.append(f"   PENDING/no-gate {len(seg['pending'])} (first/last: {seg['pending'][:3]}...{seg['pending'][-2:] if seg['pending'] else []})")
    for row, r in sorted(seg["rows"].items()):
        flag = " **BAD** " + "; ".join(r["bad"]) if r["bad"] else ""
        lines.append(f"   r{row}: {verdict(r['gres'])}@{r['cap']} gate_nodes={r['gnodes']}"
                     f" | third {'res'+str(r['tres'])+'@'+str(r['tnodes']) if r['tres'] is not None else 'none'}"
                     f"{'@'+str(r['third_cap']) if r['third_cap'] else ''}{r['anchor']}{flag}")
print("\n".join(lines))
print(f"\nTOTAL BAD rows: {bad}")
sys.exit(1 if bad else 0)
