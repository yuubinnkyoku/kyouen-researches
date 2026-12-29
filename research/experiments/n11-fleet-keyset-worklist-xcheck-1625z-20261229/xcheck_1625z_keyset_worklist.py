#!/usr/bin/env python3
"""xcheck_1625z_keyset_worklist.py - fleet keyset-vs-worklist third-party xcheck
(1625z long-term lane, 2026-12-29).

Independent scratch parser: NO kit scripts imported or executed.
Verifies that the 9 active/terminal battery keysets on main are exactly
the frozen band-scan worklist key sets for their classes.

Inputs (all fetched from main via the GitHub contents API, git-blob-SHA-1
verified before this run):
  input/children-u63.csv  blob 607a2b14e5a08b2588e45bf79c5e09f9621a6fde (906,468 B)
  input/children-u62.csv  blob 121584c039ce3b9c59ef7c7f2942ebcf45587347 (663,972 B)
  input/perclass-u63.csv  blob 95707ba764fb5b74b388d9bf9e057b127ef15a3d
  input/perclass-u62.csv  blob eddbc2fd31542f52bd77429b60ab564dd57f8bad
  input/keys-<cl>.txt    (9 files, blob SHAs checked separately)
  input/rawlist-<cl>.json (output/raw listings from main, ~16:30Z)
"""
import csv, json, hashlib, sys

BASE = __import__("os").environ.get("XCHECK_BASE", ".")
PASS = 0
FAIL = 0
FAILS = []

def check(name, cond, detail=""):
    global PASS, FAIL
    if cond:
        PASS += 1
        print(f"PASS {name}")
    else:
        FAIL += 1
        FAILS.append(f"{name}: {detail}")
        print(f"FAIL {name}: {detail}")

def blob_sha(path):
    data = open(path, "rb").read()
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()

def load_children(path):
    rows = []
    with open(path, newline="") as f:
        rd = csv.DictReader(f)
        for r in rd:
            r["priority"] = int(r["priority"])
            r["s5_index"] = int(r["s5_index"])
            r["legal"] = int(r["legal"])
            r["serves_count"] = int(r["serves_count"])
            r["is_1500z_winchild_key"] = int(r["is_1500z_winchild_key"])
            r["classes"] = r["serves_classes"].split()
            r["unknowns"] = [int(x) for x in r["serves_unknown_counts"].split()]
            rows.append(r)
    return rows

def load_perclass(path):
    rows = {}
    with open(path, newline="") as f:
        rd = csv.DictReader(f)
        for r in rd:
            rows[int(r["class_index"])] = r
    return rows

def load_keys(cl):
    rows = []
    for line in open(f"{BASE}/input/keys-{cl}.txt"):
        parts = line.split()
        if len(parts) != 3:
            continue
        rows.append({"s5_index": int(parts[0]), "key": parts[1], "legal": int(parts[2])})
    return rows

def load_done(cl):
    entries = json.load(open(f"{BASE}/input/rawlist-{cl}.json"))
    return sorted(int(e["name"][5:-4]) for e in entries if e["name"].startswith("done-"))

# ---------- X1: children CSV integrity ----------
u63 = load_children(f"{BASE}/input/children-u63.csv")
u62 = load_children(f"{BASE}/input/children-u62.csv")
check("X1.1 u63 rows", len(u63) == 16029, f"got {len(u63)}")
# official u62 summary JSON (blob 03e78849): distinct_unknown_children = 12082.
# (The 8459 closure-xcheck README prose says "12,083 keys"; that is an
# off-by-one in the prose - the blob SHA it cites is the same file, which
# has 12,082 data rows. Disclosed in this kit's README.)
check("X1.2 u62 rows", len(u62) == 12082, f"got {len(u62)}")
u63_kids = [r["s5_index"] for r in u63]
u62_kids = [r["s5_index"] for r in u62]
check("X1.3 u63 unique kids", len(set(u63_kids)) == 16029, f"unique {len(set(u63_kids))}")
check("X1.4 u62 unique kids", len(set(u62_kids)) == 12082, f"unique {len(set(u62_kids))}")
check("X1.5 u63 keys unique", len(set(r['key'] for r in u63)) == 16029)
check("X1.6 u62 keys unique", len(set(r['key'] for r in u62)) == 12082)
u63_pc = load_perclass(f"{BASE}/input/perclass-u63.csv")
u62_pc = load_perclass(f"{BASE}/input/perclass-u62.csv")
check("X1.7 u63 perclass 281", len(u63_pc) == 281, f"got {len(u63_pc)}")
check("X1.8 u62 perclass 211", len(u62_pc) == 211, f"got {len(u62_pc)}")
n63 = [c for c, r in u63_pc.items() if int(r["unknown_r6"]) == 63]
check("X1.9 u63 classes at 63", len(n63) == 70, f"got {len(n63)}")
check("X1.10 u63 ranks 1..281", sorted(int(r['viable_rank']) for r in u63_pc.values()) == list(range(1, 282)))
check("X1.11 u62 ranks 1..211", sorted(int(r['viable_rank']) for r in u62_pc.values()) == list(range(1, 212)))
wc = [r for r in u63 if r["is_1500z_winchild_key"] == 1]
check("X1.12 u63 winchild rows", len(wc) == 1 and wc[0]["s5_index"] == 313364 and wc[0]["priority"] == 15561,
      f"got {[(r['s5_index'], r['priority']) for r in wc]}")
# official u62 summary JSON: winchild_key_in_bracket = 1 (key 313364 serves 8816)
wc62 = [r for r in u62 if r["is_1500z_winchild_key"] == 1]
check("X1.13 u62 winchild rows", len(wc62) == 1 and wc62[0]["s5_index"] == 313364
      and wc62[0]["classes"] == ["8816"] and wc62[0]["priority"] == 11640,
      f"got {[(r['s5_index'], r['priority'], r['classes']) for r in wc62]}")

# summary-JSON-derived aggregates computed locally
hist63 = {}
for r in u63:
    hist63[r["serves_count"]] = hist63.get(r["serves_count"], 0) + 1
check("X1.19 u63 coverage histogram 15074/955", hist63 == {1: 15074, 2: 955}, f"got {hist63}")
sum63 = sum(int(r["unknown_r6"]) for r in u63_pc.values())
check("X1.20 u63 sum_class_unknowns 16984", sum63 == 16984, f"got {sum63}")
hist62 = {}
for r in u62:
    hist62[r["serves_count"]] = hist62.get(r["serves_count"], 0) + 1
check("X1.21 u62 coverage histogram 11590/492", hist62 == {1: 11590, 2: 492}, f"got {hist62}")
sum62 = sum(int(r["unknown_r6"]) for r in u62_pc.values())
check("X1.22 u62 sum_class_unknowns 12574", sum62 == 12574, f"got {sum62}")

# per-class summary aggregation vs children CSV (u63)
agg = {}
for r in u63:
    for cl, un in zip(r["classes"], r["unknowns"]):
        agg.setdefault(int(cl), []).append((r["priority"], r["s5_index"], un))
for cl, rows in agg.items():
    pcr = u63_pc.get(cl)
    if pcr is None:
        check(f"X1.14 u63 class {cl} in perclass", False, "missing")
        continue
check("X1.14 u63 agg classes == perclass classes", set(agg.keys()) == set(u63_pc.keys()),
      f"diff {set(agg.keys()) ^ set(u63_pc.keys())}")
bad = [cl for cl in agg if len(agg[cl]) != int(u63_pc[cl]["unknown_r6"])]
check("X1.15 u63 perclass unknown == serving rows", not bad, f"bad {bad[:10]}")
badunk = [cl for cl in agg if any(un != int(u63_pc[cl]["unknown_r6"]) for _, _, un in agg[cl])]
check("X1.16 u63 row unknown == class unknown", not badunk, f"bad {badunk[:10]}")
agg62 = {}
for r in u62:
    for cl, un in zip(r["classes"], r["unknowns"]):
        agg62.setdefault(int(cl), []).append((r["priority"], r["s5_index"], un))
check("X1.17 u62 agg classes == perclass classes", set(agg62.keys()) == set(u62_pc.keys()))
bad = [cl for cl in agg62 if len(agg62[cl]) != int(u62_pc[cl]["unknown_r6"])]
check("X1.18 u62 perclass unknown == serving rows", not bad, f"bad {bad[:10]}")

# ---------- X2/X3: battery keysets vs worklist ----------
BATTERIES = [
    # class, band, expected key count, expected rank
    (6526, 63, 212), (9399, 63, 214), (10897, 63, 216), (11868, 63, 217),
    (12016, 63, 218), (12124, 63, 219),
    (34070, 62, None), (34848, 62, None), (34849, 62, None),
]
EXPECTED_DONE = {6526: 27, 9399: 14, 10897: 29, 11868: 14, 12016: 32, 12124: 13,
                 34070: 29, 34848: 47, 34849: 62}

fleet_kidmap = {}   # kid -> set of battery classes
for cl, band, rank in BATTERIES:
    children = u63 if band == 63 else u62
    perclass = u63_pc if band == 63 else u62_pc
    serving = [r for r in children if str(cl) in r["classes"]]
    serving.sort(key=lambda r: r["priority"])
    keys = load_keys(cl)
    pcr = perclass.get(cl)
    check(f"X2.1 {cl} perclass row exists", pcr is not None)
    if pcr is None:
        continue
    check(f"X2.2 {cl} unknown_r6 == {band}", int(pcr["unknown_r6"]) == band,
          f"got {pcr['unknown_r6']}")
    check(f"X2.3 {cl} status unknown", pcr["status_r6"] == "unknown", pcr["status_r6"])
    check(f"X2.4 {cl} groups_served 3", int(pcr["groups_served_count"]) == 3,
          pcr["groups_served_count"])
    if rank is not None:
        check(f"X2.5 {cl} rank {rank}", int(pcr["viable_rank"]) == rank,
              f"got {pcr['viable_rank']}")
    check(f"X2.6 {cl} serving rows == {band}", len(serving) == band, f"got {len(serving)}")
    check(f"X2.7 {cl} keys file rows == {band}", len(keys) == band, f"got {len(keys)}")
    check(f"X2.8 {cl} kid set equal", [r["s5_index"] for r in serving] == [k["s5_index"] for k in keys],
          "kid sequence differs")
    # field-level: s5_index/key/legal
    mismatch = []
    for s, k in zip(serving, keys):
        if (s["s5_index"], s["key"], s["legal"]) != (k["s5_index"], k["key"], k["legal"]):
            mismatch.append(s["s5_index"])
    check(f"X2.9 {cl} fields exact", not mismatch, f"mismatch {mismatch[:5]}")
    # priority order: keys file order == CSV priority order
    pri = [r["priority"] for r in serving]
    check(f"X2.10 {cl} keys file in CSV priority order", pri == sorted(pri),
          f"first inversions {[ (i, pri[i], pri[i+1]) for i in range(len(pri)-1) if pri[i] > pri[i+1]][:3]}")
    # winchild
    check(f"X2.11 {cl} no winchild keys", all(r["is_1500z_winchild_key"] == 0 for r in serving))
    # dual-service structure
    duals = [(r["s5_index"], r["classes"]) for r in serving if r["serves_count"] == 2]
    for kid in [k["s5_index"] for k in keys]:
        fleet_kidmap.setdefault(kid, set()).add(cl)
    if cl == 12124:
        exp_duals = {350105: ["12124", "14672"], 413496: ["12124", "13397"],
                     378058: ["10738", "12124"], 284152: ["7869", "12124"],
                     179274: ["4763", "12124"], 168503: ["6397", "12124"],
                     274255: ["9355", "12124"]}
        got = {kid: cls for kid, cls in duals}
        check("X3.1 12124 dual disclosure", got == exp_duals, f"got {got}")
        check("X3.2 12124 dual count 7", len(duals) == 7, f"got {len(duals)}")
        check("X3.3 12124 duals are first 7 keys",
              [k["s5_index"] for k in keys[:7]] == [350105, 413496, 378058, 284152, 179274, 168503, 274255])
    # done markers
    done = load_done(cl)
    keyset = set(k["s5_index"] for k in keys)
    check(f"X4.1 {cl} done subset of keyset", set(done) <= keyset,
          f"extra {sorted(set(done) - keyset)[:5]}")
    check(f"X4.2 {cl} done unique", len(done) == len(set(done)))
    check(f"X4.3 {cl} done count == {EXPECTED_DONE[cl]}", len(done) == EXPECTED_DONE[cl],
          f"got {len(done)}")

# ---------- X5: fleet disjointness ----------
shared = {kid: cls for kid, cls in fleet_kidmap.items() if len(cls) > 1}
check("X5.1 exactly 2 shared kids", set(shared.keys()) == {383887, 962312},
      f"got {sorted(shared.keys())}")
check("X5.2 383887 serves 10897+11868", shared.get(383887) == {10897, 11868}, str(shared.get(383887)))
check("X5.3 962312 serves 34848+34849", shared.get(962312) == {34848, 34849}, str(shared.get(962312)))
total_slots = sum(band for _, band, _ in BATTERIES)
check("X5.4 fleet slots 564", total_slots == 564, f"got {total_slots}")
unique_kids = len(fleet_kidmap)
check("X5.5 fleet unique kids 562", unique_kids == 562, f"got {unique_kids}")

# 8816 winchild key 313364 must not be in any battery keyset
check("X5.6 winchild 313364 not in fleet", 313364 not in fleet_kidmap)

# ---------- X6: citation-closable witnesses serve their classes ----------
CITATIONS = [(9486, [324012]), (16211, [528015, 546106]), (16865, [560171]),
             (20114, [655216]), (23768, [753379]), (33006, [943170]), (33879, [954144])]
u63_by_kid = {r["s5_index"]: r for r in u63}
for cl, witnesses in CITATIONS:
    for w in witnesses:
        r = u63_by_kid.get(w)
        ok = r is not None and str(cl) in r["classes"] and int(u63_pc[cl]["unknown_r6"]) == 63
        check(f"X6.{cl} witness {w}", ok,
              f"row={r['serves_classes'] if r else None}")
    check(f"X6.{cl} rank 212-281", 212 <= int(u63_pc[cl]["viable_rank"]) <= 281,
          u63_pc[cl]["viable_rank"])
# none of the 7 citation-closable classes is staked by a battery
staked = {c for c in fleet_kidmap for _ in [0]}
for cl, _, _ in BATTERIES:
    pass
CIT_CLASSES = {c for c, _ in CITATIONS}
check("X6.8 citation classes not staked", not (CIT_CLASSES & {6526, 9399, 10897, 11868, 12016, 12124, 34070, 34848, 34849}),
      str(CIT_CLASSES & {6526, 9399, 10897, 11868, 12016, 12124, 34070, 34848, 34849}))

# ---------- X7: keys file blob SHAs vs API listing ----------
API_SHA = {
    "6526": "c97b0673f5d3", "9399": "4fc26c444076", "10897": "ec42080de598",
    "11868": "752ad68b66e0", "12016": "8e6ca807e9b5", "12124": "a791f00fe798",
    "34070": "677f9c8f8b66", "34848": "77516e51b004", "34849": "0d9cb6ff4bdc",
}
for cl, sha12 in API_SHA.items():
    got = blob_sha(f"{BASE}/input/keys-{cl}.txt")
    check(f"X7 {cl} keys blob sha", got.startswith(sha12), f"got {got[:12]}")

print(f"\nTOTAL PASS={PASS} FAIL={FAIL}")
if FAILS:
    print("FAIL LIST:")
    for f in FAILS:
        print(" -", f)
sys.exit(1 if FAIL else 0)
