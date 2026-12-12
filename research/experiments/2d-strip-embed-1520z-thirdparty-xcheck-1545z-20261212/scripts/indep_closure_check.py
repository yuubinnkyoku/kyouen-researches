#!/usr/bin/env python3
# indep_closure_check.py — 1520z kit の改善面閉包（83面）を独立再計算する。
# ロジックは README の記述から独立に実装（embed_gen.py とは別実装）:
#   baseline(w,b): 出版証人のソース盤面埋め込みのみ（a1×a2 盤は
#     min(w,b)≥a1 かつ max(w,b)≥a2 の面に T を伝播）。
#   new(w,b): タイト dihedral box (ew,eh) が ew<=w かつ eh<=b の面に
#     T を伝播（box 集合は転置対を含むので正準面 w<=b には
#     ew<=w, eh<=b の判定で十分）。
#   改善面: new > baseline を満たす 7<=w<=17, w<=b<=24 の面。
import json, os
from datetime import datetime, timezone

def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

WDIR = "/home/user/kit1520z-xcheck/witnesses"
KIT = "/home/user/kit1520z"

# 36 diagonal witnesses: (label, a, T, boxes)
wit = []
def add(label, a, T, boxes):
    wit.append({"label": label, "a": a, "T": T, "boxes": [tuple(b) for b in boxes]})

bx = json.load(open(KIT + "/output/boxes.json"))["witnesses"]
for w in bx:
    if w["source"].startswith("pub"):
        continue  # baseline-only entries handled separately
    add(w["source"], w["a"], w["T"], w["tightBoxes"])

# baseline-only published witnesses (source boards, from README baseline list):
# (7,7)@14, (7,9)@16, (7,12)@18, (8,8)@15, (8,9)@17, (9,9)@16
BASE_PUB = [(7, 7, 14), (7, 9, 16), (7, 12, 18), (8, 8, 15), (8, 9, 17), (9, 9, 16)]

MAXW, MAXB = 41, 41
baseline = {}
new = {}

def canon(w, b):
    return (min(w, b), max(w, b))

def prop(table, key, T, src):
    if key not in table or T > table[key][0]:
        table[key] = (T, src)

# baseline: source-board embedding for diagonal witnesses AND base pub witnesses
for r in wit:
    for w in range(r["a"], MAXW):
        for b in range(r["a"], MAXB):
            prop(baseline, canon(w, b), r["T"], r["label"] + " src")
for (a1, a2, T) in BASE_PUB:
    for w in range(a1, MAXW):
        for b in range(a2, MAXB):
            prop(baseline, canon(w, b), T, "pub %dx%d src" % (a1, a2))
    for w in range(a2, MAXW):
        for b in range(a1, MAXB):
            prop(baseline, canon(w, b), T, "pub %dx%d srcT" % (a1, a2))

# new: tight-box embedding (diagonal witnesses + (7,7)@14 which has boxes [(7,7)])
# box (ew,eh) fits any face (w,b) with ew<=w and eh<=b (translations free;
# box sets contain transpose pairs so the canonical-face test suffices).
for r in wit:
    for (ew, eh) in r["boxes"]:
        for w in range(max(ew, 7), 18):
            for b in range(max(eh, w), 25):
                prop(new, (w, b), r["T"], r["label"])
# (7,7)@14 tight box is the source board itself — identical to baseline, skip
# (it can never strictly improve over baseline since box == source board).

improved = []
for (w, b) in sorted(new):
    if not (7 <= w <= 17 and w <= b <= 24):
        continue
    nT = new[(w, b)][0]
    bT = baseline.get((w, b), (0, None))[0]
    if nT > bT:
        improved.append({"face": [w, b], "newLower": nT, "baseline": bT, "source": new[(w, b)][1]})

pub = json.load(open(KIT + "/output/improved_faces.json"))
pub_faces = {(f["face"][0], f["face"][1]): (f["newLower"], f["baseline"]) for f in pub["faces"]}
my_faces = {(f["face"][0], f["face"][1]): (f["newLower"], f["baseline"]) for f in improved}

match = pub_faces == my_faces
report = {
    "check": "X1520z_indep_closure",
    "ts": now(),
    "published_count": pub["count"],
    "independent_count": len(improved),
    "set_match": match,
    "pub_only": sorted(set(pub_faces) - set(my_faces)),
    "indep_only": sorted(set(my_faces) - set(pub_faces)),
    "value_mismatches": {str(k): {"pub": pub_faces[k], "indep": my_faces[k]}
                          for k in set(pub_faces) & set(my_faces) if pub_faces[k] != my_faces[k]},
    "result": "PASS" if match else "FAIL",
}
json.dump(report, open("/home/user/kit1520z-xcheck/output/x1520z_indep_closure.json", "w"), indent=1)
print("published:", pub["count"], "independent:", len(improved), "match:", match)
if not match:
    print("pub_only:", report["pub_only"])
    print("indep_only:", report["indep_only"])
    print("value_mismatches:", report["value_mismatches"])
