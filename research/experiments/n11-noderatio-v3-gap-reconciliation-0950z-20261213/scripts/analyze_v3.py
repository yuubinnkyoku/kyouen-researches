#!/usr/bin/env python3
"""Corrected cross-lane noderatio + cap-adequacy analysis (snapshot donedump 09:24Z + live refresh).

.done formats (verified against raw files):
  gate:  "v nodes cap"            v in {1,2} = resolved at cap; v=0 + 4th field 'indef' = gate INDET at cap
  third: "v nodes cap pair-identical"  confirmed at cap
         "0 nodes cap indef"           third INDET at cap (cap = max attempted)
"""
import re, statistics, json

dump = {}
with open("donedump.txt") as f:
    for line in f:
        path, _, rest = line.rstrip("\n").partition("\t")
        m = re.match(r".*(_n11-[^/]+)/output/r(\d+)\.(third\.)?done$", path)
        if not m:
            continue
        lane, row, is_third = m.group(1), int(m.group(2)), bool(m.group(3))
        dump.setdefault((lane, row), {})["third" if is_third else "gate"] = rest.strip()

rows = []
for (lane, row), v in dump.items():
    g, t = v.get("gate"), v.get("third")
    if not g:
        continue
    gp = g.split()
    gv, gn, gc = gp[0], int(gp[1]), int(gp[2])
    rec = dict(lane=lane, row=row, gv=gv, gn=gn, gc=gc)
    if t:
        tp = t.split()
        tv, tn, tc, tm = tp[0], int(tp[1]), int(tp[2]), tp[3]
        rec.update(tv=tv, tn=tn, tc=tc, tmark=tm)
    rows.append(rec)

CONF = [r for r in rows if r["gv"] in ("1", "2") and r.get("tmark") == "pair-identical"]
THIRD_INDEF = [r for r in rows if r["gv"] in ("1", "2") and r.get("tmark") == "indef"]
GATE_INDEF = [r for r in rows if r["gv"] == "0"]
THIRD_PENDING = [r for r in rows if r["gv"] in ("1", "2") and "tmark" not in r]

print(f"total gate rows: {len(rows)}")
print(f"  CONFIRMED (gate resolved + third pair-identical): {len(CONF)}")
print(f"  THIRD_INDEF backlog (gate resolved, third INDET at max cap -> needs 2x third): {len(THIRD_INDEF)}")
print(f"  GATE_INDEF (needs 2x gate): {len(GATE_INDEF)}")
print(f"  THIRD_PENDING (gate resolved, third not yet run): {len(THIRD_PENDING)}")

# --- ratio stats over all confirmed rows ---
vals = [(r["tn"] / r["gn"], r) for r in CONF]
vs = sorted(x[0] for x in vals)
n = len(vs)
print(f"\n== third/gate noderatio over all {n} confirmed rows ==")
print(f"mean={statistics.mean(vs):.4f} sd={statistics.pstdev(vs):.4f} min={vs[0]:.4f} max={vs[-1]:.4f}")
for p in (0.001, 0.01, 0.05, 0.5, 0.95, 0.99):
    print(f"  p{int(p*100):03d}: {vs[min(n-1, int(p*n))]:.4f}")

for cap in (15_000_000, 30_000_000):
    sub = [r["tn"] / r["gn"] for r in CONF if r["gc"] == cap]
    if sub:
        print(f"gate cap {cap//1_000_000}M: n={len(sub)} mean={statistics.mean(sub):.4f} sd={statistics.pstdev(sub):.4f} max={max(sub):.4f}")

# --- third escalation frequency: third cap vs gate cap ---
esc = [r for r in CONF if r["tc"] == 2 * r["gc"]]
same = [r for r in CONF if r["tc"] == r["gc"]]
print(f"\nthird resolved at gate cap: {len(same)}; needed 2x escalation: {len(esc)} ({100*len(esc)/len(CONF):.1f}%)")
for cap in (15_000_000, 30_000_000):
    e = [r for r in esc if r["gc"] == cap]
    s = [r for r in same if r["gc"] == cap]
    if e or s:
        print(f"  gate {cap//1_000_000}M: escalated {len(e)} / {len(e)+len(s)} ({100*len(e)/(len(e)+len(s)):.1f}%)")

# --- boundary: third-at-gate-cap success vs gate node count ---
print("\n== boundary analysis: third-at-C outcome vs gate nodes ==")
for cap in (15_000_000, 30_000_000):
    ok = [r["gn"] for r in same if r["gc"] == cap]
    fail = [r["gn"] for r in esc if r["gc"] == cap] + [r["gn"] for r in THIRD_INDEF if r["gc"] == cap]
    fail = sorted(set(fail))
    if ok:
        print(f"gate cap {cap//1_000_000}M: third-at-cap OK max gate nodes = {max(ok):,}")
    if fail:
        print(f"gate cap {cap//1_000_000}M: third-at-cap FAIL min gate nodes = {min(fail):,} (n={len(fail)})")

# --- indef backlog detail ---
print(f"\n== THIRD_INDEF backlog ({len(THIRD_INDEF)} rows, need 60M third) ==")
for r in sorted(THIRD_INDEF, key=lambda r: (r["lane"], r["row"])):
    print(f"  {r['lane']} r{r['row']}: gate v={r['gv']} nodes={r['gn']:,} cap={r['gc']:,} third cap={r['tc']:,}")
print(f"\n== GATE_INDEF ({len(GATE_INDEF)} rows, need 60M gate) ==")
for r in sorted(GATE_INDEF, key=lambda r: (r["lane"], r["row"])):
    print(f"  {r['lane']} r{r['row']}: gate nodes={r['gn']:,} cap={r['gc']:,}")

# --- projected 60M third cost for backlog ---
tot = sum(r["gn"] for r in THIRD_INDEF)
print(f"\nbacklog gate nodes total: {tot:,}; projected 60M third pair cost ~ 2*1.19*gate = {2*1.19*tot:,.0f} nodes")

json.dump(rows, open("rows_v3.json", "w"))
print("\nwrote rows_v3.json")
