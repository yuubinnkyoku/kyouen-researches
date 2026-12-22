#!/usr/bin/env python3
# compare_xcheck_1620z.py -- machine comparison of the 1620z fresh-cold
# reproduction raws against the published expected values (transcribed from
# the 14568/16246 closure evidence on main: per-key raws
# gate-*/third-*/legal-*, costchild-verdict-16246.csv, closure audit outputs
# and closure claims). Checks every replay and third field except wall time.
# ttHits on the k18cal third bracket is recorded but NOT pinned (host-
# sensitive field per the 1450z lesson); nodes + ttOverwrites are pinned.
import sys, re

RAW = "output/raw"
FAILS = 0
CHECKS = 0

def check(name, cond, detail=""):
    global FAILS, CHECKS
    CHECKS += 1
    if cond:
        print(f"PASS {name} {detail}")
    else:
        FAILS += 1
        print(f"FAIL {name} {detail}")

def rows(path):
    try:
        with open(path) as f:
            return [ln.rstrip("\n").rstrip("\r") for ln in f if ln.strip()]
    except FileNotFoundError:
        return []

def gate_fields(line):
    # kid,cap,pp, then replay,order,stones,legal,is_or,budget,result,nodes,wall,lo,hi
    p = line.split(",")
    return p[3:]  # drop kid,cap,pp prefix

def third_fields(line):
    # kid,cap,tag, then third,row,stones,legal,legalX,result,nodes,ttHits,wall,lo,hi,status,quads,ttOv,memo
    p = line.split(",")
    return p[3:]

# ---- k18cal bracket (published lineage pins) ----
g = rows(f"{RAW}/k18cal-gate.txt")
check("k18cal-gate-rows", len(g) == 2, f"n={len(g)}")
gn = sorted({gate_fields(r)[7] for r in g if gate_fields(r)[0] == "replay"})
gres = sorted({gate_fields(r)[6] for r in g if gate_fields(r)[0] == "replay"})
check("k18cal-gate-node-exact", gn == ["2794769"], f"{gn}")
check("k18cal-gate-pin", gres == ["2"], f"result={gres}")
for r in g:
    f = gate_fields(r)
    if f[0] != "replay":
        continue
    check(f"k18cal-gate-fields {r.split(',')[2]}",
          f[1:] == ["0", "5", "88", "0", "15000000", "2", "2794769", f[8], "1152921504606848033", "268435456"],
          "order,stones,legal,is_or,budget,result,nodes,lo,hi (wall exempt)")

t = rows(f"{RAW}/k18cal-third.txt")
check("k18cal-third-rows", len(t) == 2, f"n={len(t)}")
tn, tov, tres, tstat = set(), set(), set(), set()
tth = set()
for r in t:
    f = third_fields(r)
    check(f"k18cal-third-fields {r.split(',')[2]}",
          f[1:8] == ["k18cal", "5", "88", "88", "2", "3206199", f[7]] and f[9:15] == ["1152921504606848033", "268435456", "clean", "quads=95670", "ttOverwrites=66792", "memoPower=22"],
          "row,stones,legal,legalX,result,nodes,ttHits,lo,hi,status,quads,ttOv,memo (wall exempt)")
    tn.add(f[6]); tov.add(f[13]); tres.add(f[5]); tstat.add(f[11]); tth.add(f[7])
check("k18cal-third-pin", tn == {"3206199"} and tov == {"ttOverwrites=66792"} and tres == {"2"} and tstat == {"clean"},
      f"nodes={tn} ttOv={tov} result={tres} status={tstat} ttHits(unpinned)={tth}")

# ---- expected values per key (transcribed from published evidence) ----
EXP = {
    "392668": {
        "lo": "1225119836133130240", "hi": "34", "legal": "98",
        "gate": {"order": "0", "stones": "5", "is_or": "0", "budget": "15000000",
                 "result": "1", "nodes": "11207327"},
        "third15": {"stones": "5", "legal": "98", "legalX": "98", "result": "1",
                    "nodes": "13273523", "ttHits": "7004539", "status": "clean",
                    "quads": "quads=95670", "ttOv": "ttOverwrites=9079219", "memo": "memoPower=22"},
    },
    "547560": {
        "lo": "1153203082696327168", "hi": "0", "legal": "84",
        "gate": {"order": "0", "stones": "5", "is_or": "0", "budget": "15000000",
                 "result": "1", "nodes": "2839890"},
        "third15": {"stones": "5", "legal": "84", "legalX": "84", "result": "1",
                    "nodes": "3280150", "ttHits": "1788585", "status": "clean",
                    "quads": "quads=95670", "ttOv": "ttOverwrites=76155", "memo": "memoPower=22"},
    },
    "528105": {
        "lo": "1153203013976854528", "hi": "0", "legal": "88",
        "gate": {"order": "0", "stones": "5", "is_or": "0", "budget": "15000000",
                 "result": "1", "nodes": "6911397"},
        "third15": {"stones": "5", "legal": "88", "legalX": "88", "result": "1",
                    "nodes": "8105002", "ttHits": "4305905", "status": "clean",
                    "quads": "quads=95670", "ttOv": "ttOverwrites=3910839", "memo": "memoPower=22"},
    },
    "547566": {
        "lo": "1152921504606847488", "hi": "134250560", "legal": "103",
        "gate": {"order": "0", "stones": "5", "is_or": "0", "budget": "15000000",
                 "result": "1", "nodes": "13537472"},
        "third15": {"stones": "5", "legal": "103", "legalX": "103", "result": "0",
                    "nodes": "15000001", "ttHits": "7502508", "status": "runlimit:cap",
                    "quads": "quads=95670", "ttOv": "ttOverwrites=10805689", "memo": "memoPower=22"},
        "third30": {"stones": "5", "legal": "103", "legalX": "103", "result": "1",
                    "nodes": "16177705", "ttHits": "8115565", "status": "clean",
                    "quads": "quads=95670", "ttOv": "ttOverwrites=11983401", "memo": "memoPower=22"},
    },
    # bonus LOSS reproduction (not a WIN child; the single LOSS(2) of the
    # 16246 closure, included to second-host the full 4-key closure set)
    "546529": {
        "lo": "1153203013993627648", "hi": "0", "legal": "84",
        "gate": {"order": "0", "stones": "5", "is_or": "0", "budget": "15000000",
                 "result": "2", "nodes": "3307940"},
        "third15": {"stones": "5", "legal": "84", "legalX": "84", "result": "2",
                    "nodes": "3792705", "ttHits": "2149226", "status": "clean",
                    "quads": "quads=95670", "ttOv": "ttOverwrites=202366", "memo": "memoPower=22"},
    },
}

for kid, e in EXP.items():
    # legal probe
    lg = rows(f"{RAW}/legal-{kid}.txt")
    check(f"legal-rows {kid}", len(lg) == 1, f"n={len(lg)}")
    if lg:
        f = lg[0].split(",")
        check(f"legal-fields {kid}",
              f[0:7] == ["third", kid, "5", "-1", e["legal"], "0", "2"] and f[9:11] == [e["lo"], e["hi"]]
              and f[11:15] == ["runlimit:cap", "quads=95670", "ttOverwrites=0", "memoPower=22"],
              f[0:7] + f[9:15])
    # gate 4 passes
    g = [r for r in rows(f"{RAW}/gate-{kid}.txt") if r.split(",")[2].startswith("pp")]
    check(f"gate-4pass {kid}", len(g) == 4, f"n={len(g)}")
    nodes, results = set(), set()
    for r in g:
        f = gate_fields(r)
        tag = r.split(",")[2]
        if f[0] != "replay":
            check(f"gate-row-kind {kid} {tag}", False, f[0])
            continue
        check(f"gate-fields {kid} {tag}",
              f[1:8] == [e["gate"]["order"], e["gate"]["stones"], e["legal"], e["gate"]["is_or"],
                         e["gate"]["budget"], e["gate"]["result"], e["gate"]["nodes"]]
              and f[9:11] == [e["lo"], e["hi"]],
              "order,stones,legal,is_or,budget,result,nodes,lo,hi (wall exempt)")
        nodes.add(f[7]); results.add(f[6])
    check(f"gate-node-exact {kid}", nodes == {e["gate"]["nodes"]}, f"{sorted(nodes)}")
    check(f"gate-uniform {kid}", results == {e["gate"]["result"]}, f"{sorted(results)}")
    # third A/B @15M
    t15 = [r for r in rows(f"{RAW}/third-{kid}.txt") if r.split(",")[2] in ("A", "B")]
    check(f"third-AB {kid}", len(t15) == 2, f"n={len(t15)}")
    if len(t15) == 2:
        fA = third_fields(t15[0]); fB = third_fields(t15[1])
        check(f"third-AB-pair-identical {kid}",
              fA[0:8] == fB[0:8] and fA[9:15] == fB[9:15], "")
        for r in t15:
            f = third_fields(r)
            tag = r.split(",")[2]
            x = e["third15"]
            check(f"third-fields {kid} {tag}",
                  f[1:6] == [kid, x["stones"], x["legal"], x["legalX"], x["result"]]
                  and f[6:7] == [x["nodes"]] and f[7] == x["ttHits"]
                  and f[9:15] == [e["lo"], e["hi"], x["status"], x["quads"], x["ttOv"], x["memo"]],
                  "row,stones,legal,legalX,result,nodes,ttHits,lo,hi,status,quads,ttOv,memo (wall exempt)")
    # 547566 escalation @30M
    if "third30" in e:
        t30 = [r for r in rows(f"{RAW}/third-{kid}.txt") if r.split(",")[2] in ("A30", "B30")]
        check(f"A30B30-escalation {kid}", len(t30) == 2, f"n={len(t30)}")
        if len(t30) == 2:
            fA = third_fields(t30[0]); fB = third_fields(t30[1])
            check(f"A30B30-pair-identical {kid}", fA[0:8] == fB[0:8] and fA[9:15] == fB[9:15], "")
            for r in t30:
                f = third_fields(r)
                tag = r.split(",")[2]
                x = e["third30"]
                check(f"A30B30-fields {kid} {tag}",
                      f[1:6] == [kid, x["stones"], x["legal"], x["legalX"], x["result"]]
                      and f[6] == x["nodes"] and f[7] == x["ttHits"]
                      and f[9:15] == [e["lo"], e["hi"], x["status"], x["quads"], x["ttOv"], x["memo"]],
                      "row,stones,legal,legalX,result,nodes,ttHits,lo,hi,status,quads,ttOv,memo (wall exempt)")

print(f"COMPARE_XCHECK_1620Z checks={CHECKS} PASS={CHECKS - FAILS} FAIL={FAILS}")
sys.exit(1 if FAILS else 0)
