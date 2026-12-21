#!/usr/bin/env python3
"""Independent CSV reconstruction (1215z xcheck session), threaded.
Schema from the kit README (lane,row,result,gate_nodes,cap,third_nodes;
verbatim from gate .done + third.done). MANIFEST sha256 pin is the oracle.
"""
import os, sys
from concurrent.futures import ThreadPoolExecutor

MOUNT = "/home/user/knowledge/kyouen-research"
LANES = [
    "150th-class31600", "153rd-class10968", "153rd-class16901", "153rd-class19749",
    "154th-class23482", "156th-class25835", "160th-class30565", "161st-class5690",
    "162nd-class34263", "163rd-class34948", "164th-class12857", "165th-class8956",
    "166th-class34912", "167th-class5160", "168th-class11490", "169th-class14743",
    "170th-class15453", "171st-class16008", "172nd-class1016", "172nd-class5535",
    "173rd-class6040", "173rd-class6203", "174th-class11641", "176th-class14165",
    "177th-class14168", "178th-class14170", "179th-class8583", "180th-class18683",
    "181st-class19299", "186th-class9001", "187th-class11426", "188th-class11779",
    "199th-class14295", "205th-class14338", "208th-class16686", "209th-class16513",
    "210th-class22637", "212th-class23960", "215th-class23966", "216th-class5746",
    "217th-class34197", "218th-class14171", "219th-class15601", "220th-class14161",
    "182nd-class20417", "183rd-class20423",
]

def lane_rows(lane):
    out = os.path.join(MOUNT, "_n11-" + lane + "-lane", "output")
    if not os.path.isdir(out):
        return lane, []
    names = [e.name for e in os.scandir(out) if e.is_file()]
    gates = sorted(n for n in names if n.endswith(".done") and not n.endswith(".third.done"))
    res = []
    for g in gates:
        tname = g[:-5] + ".third.done"
        if tname not in names:
            continue
        try:
            gd = open(os.path.join(out, g)).read().split()
            td = open(os.path.join(out, tname)).read().split()
            if len(gd) < 3 or len(td) < 2:
                continue
            res.append((lane, g[1:-5], gd[0], int(gd[1]), int(gd[2]), int(td[1])))
        except (ValueError, OSError):
            continue
    return lane, res

rows = []
with ThreadPoolExecutor(max_workers=8) as ex:
    for lane, r in ex.map(lane_rows, LANES):
        rows.extend(r)
        print(lane, len(r), flush=True)

hdr = "lane,row,result,gate_nodes,cap,third_nodes"
with open("/tmp/csv-lex.csv", "w") as f:
    f.write("\n".join([hdr] + ["%s,%s,%s,%d,%d,%d" % r for r in rows]) + "\n")
rows_num = sorted(rows, key=lambda r: (LANES.index(r[0]), int(r[1])))
with open("/tmp/csv-num.csv", "w") as f:
    f.write("\n".join([hdr] + ["%s,%s,%s,%d,%d,%d" % r for r in rows_num]) + "\n")
print("TOTAL rows:", len(rows))
