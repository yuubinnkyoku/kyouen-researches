#!/usr/bin/env python3
# THIRD-PARTY lane-side obligations checker for the class-11779 lane.
# Independently authored by the 03:00z long-term-lane session (2026-12-12);
# NOT the owning session's obligations_lane_side.py (not consulted).
# Input pins: obligations-11779.csv fetched from repo main
# (research/experiments/n11-11779-obligations-prereg-0050z-20261212/input/,
# sha256 9ecbedf6faaa720f0ad4c50a6f6f7fb2d1a659775383cf91bdb2e383ae505626,
# verified byte-exact at fetch time).
# Primary raws: knowledge-root lane dir _n11-188th-class11779-lane/output/
# (read-only, shared mount).
# Semantics (from the prereg kit README S2 battery, applied to the LANE side):
#   per obligation row: gate .done == pin; pp1-pp4 replays 4/4 node-exact
#   (result, nodes, budget) with the obligation's ledger key in every replay;
#   .done == pp replay values (marker consistency); third.A == third.B on
#   machine fields (pair-identity); third.done == pin; third.A/B == third.done
#   values; ledger key in both third raws.
# No verdict is consumed; rows remain adoption-pending scratch; WIN/LOSS
# adjudication is chain-owner only. 11x11 empty board: UNKNOWN.
import hashlib, sys, os

HERE = os.path.dirname(os.path.abspath(__file__))
LANE = "/home/user/knowledge/kyouen-research/_n11-188th-class11779-lane/output"
CSV = os.path.join(HERE, "..", "input", "obligations-11779.csv")

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def main():
    # pin the CSV
    got = sha(CSV)
    assert got == "9ecbedf6faaa720f0ad4c50a6f6f7fb2d1a659775383cf91bdb2e383ae505626", "CSV sha mismatch: " + got
    obs = []
    for line in open(CSV):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        f = line.split(",")
        # id,row,kind,ledger_group_key,partner_row,partner_class,partner_lane,gate_expect,third_expect,source
        # gate_expect/third_expect contain spaces but no commas
        obs.append({"id": f[0], "row": f[1], "kind": f[2], "key": f[3],
                    "gate": f[7], "third": f[8]})
    ok = bad = 0
    def rec(cond, label):
        nonlocal ok, bad
        if cond: ok += 1
        else:
            bad += 1
            print("BAD:", label)
    print("csv_sha256_pin OK (9ecbedf6...)")
    rec(len(obs) == 6, "obligation count == 6")
    for ob in obs:
        row, key = ob["row"], ob["key"]
        klo, khi = key.split(":")
        p_done = os.path.join(LANE, "r%s.done" % row)
        p_tdone = os.path.join(LANE, "r%s.third.done" % row)
        rec(os.path.exists(p_done), "%s .done exists" % ob["id"])
        rec(os.path.exists(p_tdone), "%s .third.done exists" % ob["id"])
        done = open(p_done).read().strip()
        tdone = open(p_tdone).read().strip()
        rec(done == ob["gate"], "%s gate .done == pin (%r vs %r)" % (ob["id"], done, ob["gate"]))
        rec(tdone == ob["third"], "%s third .done == pin (%r vs %r)" % (ob["id"], tdone, ob["third"]))
        g_res, g_nodes, g_budget = ob["gate"].split()[:3]
        t_fields = ob["third"].split()
        t_res, t_nodes, t_budget = t_fields[0], t_fields[1], t_fields[2]
        # pp1-pp4 replays
        for pp in (1, 2, 3, 4):
            p = os.path.join(LANE, "r%s.15000000.pp%d.out" % (row, pp))
            replays = [l for l in open(p).read().splitlines() if l.startswith("replay,")]
            rec(len(replays) == 1, "%s pp%d exactly one replay line" % (ob["id"], pp))
            if not replays: continue
            g = replays[0].split(",")
            # id,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi
            rec(g[5] == g_budget, "%s pp%d budget" % (ob["id"], pp))
            rec(g[6] == g_res, "%s pp%d result" % (ob["id"], pp))
            rec(g[7] == g_nodes, "%s pp%d nodes (%s vs %s)" % (ob["id"], pp, g[7], g_nodes))
            rec(g[9] == klo and g[10] == khi, "%s pp%d ledger key" % (ob["id"], pp))
        # third A/B
        vals = {}
        for side in ("A", "B"):
            p = os.path.join(LANE, "r%s.third.%s.15000000" % (row, side))
            lines = [l for l in open(p).read().splitlines() if l.startswith("third,")]
            rec(len(lines) == 1, "%s third.%s exactly one line" % (ob["id"], side))
            if not lines: continue
            g = lines[0].split(",")
            # third,row,stones,legal,is_or,result,nodes,?,?,wall,key_lo,key_hi,...
            vals[side] = (g[5], g[6], g[9], g[10])
            rec(g[5] == t_res, "%s third.%s result" % (ob["id"], side))
            rec(g[6] == t_nodes, "%s third.%s nodes" % (ob["id"], side))
            rec(g[9] == klo and g[10] == khi, "%s third.%s ledger key" % (ob["id"], side))
        if "A" in vals and "B" in vals:
            rec(vals["A"] == vals["B"], "%s third A/B pair-identity" % ob["id"])
    print("FINAL11779LANESIDE_XCHECK OK=%d BAD=%d" % (ok, bad))
    sys.exit(0 if bad == 0 else 1)

main()
