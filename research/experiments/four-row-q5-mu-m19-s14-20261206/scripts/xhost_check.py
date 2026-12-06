#!/usr/bin/env python3
# xhost_check.py — cross-host consistency report for the Sigma=14 m=19 sweep.
# The sweep was executed by two independent sessions of the same hourly task:
#   "prev"  = 2026-12-05 session (chunk records s14_p*_*.jsonl; some v1 runs
#             lost their JSONL records and survive only as .log tallies), and
#   "this"  = 2026-12-06 session (chunk records p*_*.jsonl).
# Checks:
#  (a) perms fully swept by BOTH hosts (0,1,2,3): per-host union pairs /
#      eliminated / nodes-sum must agree exactly.  nodes-sum is an
#      order-independent invariant of the search (independent of chunking).
#  (b) byte-identical record comparison for same-range chunks re-run by this
#      session against prev records (perms 6, 8: [0,300000)).
#  (c) log-tally cross-check for perms where prev v1 runs lost records
#      (4, 5, 7, 9): the prev .log summary lines (pairs/unknown/witnesses)
#      must be consistent with this session's full-perm records.
import json, glob, sys, hashlib, re
chunks = sys.argv[1] if len(sys.argv) > 1 else "output/chunks"
xhost = sys.argv[2] if len(sys.argv) > 2 else "output/xhost"
recs = {}
for f in sorted(glob.glob(chunks + "/*.jsonl")):
    for line in open(f):
        line = line.strip()
        if not line: continue
        r = json.loads(line)
        host = "prev" if f.split("/")[-1].startswith("s14_") else "this"
        recs.setdefault(r["perm"], {}).setdefault(host, []).append(r)
report = {"full_perm_double_coverage": [], "byte_identical_reruns": [], "log_tally_cross_checks": []}
ok = True
def union(rs):
    ivs = sorted((r["pairFrom"], r["pairTo"]) for r in rs)
    u = 0; lo, hi = ivs[0]
    for l2, h2 in ivs[1:]:
        if l2 > hi: u += hi - lo; lo, hi = l2, h2
        else: hi = max(hi, h2)
    return u + hi - lo
# (a)
for perm in (0, 1, 2, 3):
    a, b = recs[perm]["this"], recs[perm]["prev"]
    entry = {"perm": perm, "this_pairs": union(a), "prev_pairs": union(b),
             "this_nodes_sum": sum(r["nodes_stats"]["sum"] for r in a),
             "prev_nodes_sum": sum(r["nodes_stats"]["sum"] for r in b),
             "this_eliminated": sum(r["eliminated"] for r in a),
             "prev_eliminated": sum(r["eliminated"] for r in b)}
    entry["match"] = (entry["this_pairs"] == entry["prev_pairs"]
                      and entry["this_nodes_sum"] == entry["prev_nodes_sum"]
                      and entry["this_eliminated"] == entry["prev_eliminated"])
    ok = ok and entry["match"]
    report["full_perm_double_coverage"].append(entry)
# (b)
for tag, mine_f, prev_f in [
    ("perm6_[0,300000)", xhost + "/xp6_0_300000.jsonl", chunks + "/s14_p6_0_300000.jsonl"),
    ("perm8_[0,300000)", xhost + "/xp8_0_300000.jsonl", chunks + "/s14_p8_0_300000.jsonl"),
]:
    a = open(mine_f).read().strip(); b = open(prev_f).read().strip()
    e = {"tag": tag, "byte_identical": a == b,
         "md5_this": hashlib.md5(a.encode()).hexdigest(),
         "md5_prev": hashlib.md5(b.encode()).hexdigest()}
    ok = ok and a == b
    report["byte_identical_reruns"].append(e)
# (c)  parse prev v1 .log summary lines: {"perm":P,...,"pairs":N,...,"unknown":U,"witnesses":W,...}
#  (c1) perms 4, 7, 9: this-session FULL sweep vs prev (records + lost-record
#       log tallies) total — both must equal permPairs.
#  (c2) perm 5: split coverage.  this-session record p5_0.jsonl = [0,330000)
#       must match the prev v1 log tally for the SAME range; the rest of the
#       perm is covered by prev records (combined tiling: verify_tiling.py).
for perm in (4, 7, 9, 5):
    logs = sorted(glob.glob(f"{xhost}/prev_logs/s14_p{perm}_*.log"))
    prev_pairs = prev_unk = prev_wit = 0
    if "prev" in recs.get(perm, {}):
        # prev records also cover part of the perm (e.g. perm 4: [0,180000))
        prs = recs[perm]["prev"]
        prev_pairs += union(prs)
        prev_unk += sum(r["unknown"] for r in prs)
        prev_wit += sum(r["witnesses"] for r in prs)
    for lf in logs:
        for line in open(lf):
            m = re.search(r'\{"perm":\s*\d+.*\}', line)
            if not m: continue
            j = json.loads(m.group(0))
            if "summary" in j: continue
            prev_pairs += j["pairs"]; prev_unk += j["unknown"]; prev_wit += j["witnesses"]
    mine = recs[perm]["this"]
    if perm == 5:
        # this-session coverage is the re-run chunk [0,330000) only
        logs = [f"{xhost}/prev_logs/s14_p5_0_330000.log"]
        prev_pairs = prev_unk = prev_wit = 0
        for lf in logs:
            for line in open(lf):
                m = re.search(r'\{"perm":\s*\d+.*\}', line)
                if not m: continue
                j = json.loads(m.group(0))
                if "summary" in j: continue
                prev_pairs += j["pairs"]; prev_unk += j["unknown"]; prev_wit += j["witnesses"]
        mine_pairs = union(mine)
        mine_unk = sum(r["unknown"] for r in mine)
        mine_wit = sum(r["witnesses"] for r in mine)
        e = {"perm": perm, "range": "[0,330000)", "prev_log_pairs": prev_pairs,
             "prev_log_unknown": prev_unk, "prev_log_witnesses": prev_wit,
             "this_pairs": mine_pairs, "this_unknown": mine_unk, "this_witnesses": mine_wit,
             "note": "split coverage: this session re-ran the range whose prev v1 record was lost; prev records cover [330000,938961)"}
        e["match"] = (prev_pairs == mine_pairs and prev_unk == 0 and mine_unk == 0
                      and prev_wit == 0 and mine_wit == 0)
        ok = ok and e["match"]
        report["log_tally_cross_checks"].append(e)
        continue
    mine_pairs = union(mine)
    mine_unk = sum(r["unknown"] for r in mine)
    mine_wit = sum(r["witnesses"] for r in mine)
    e = {"perm": perm, "prev_log_pairs": prev_pairs, "prev_log_unknown": prev_unk,
         "prev_log_witnesses": prev_wit, "this_pairs": mine_pairs,
         "this_unknown": mine_unk, "this_witnesses": mine_wit,
         "note": "prev v1 runs lost JSONL records; .log tallies compared with this-session full sweep"
         if perm in (4, 7, 9) else
         "prev v1 run of [0,330000) lost its record; this session re-ran the same range (record p5_0.jsonl)"}
    e["match"] = (prev_pairs == mine_pairs and prev_unk == 0 and mine_unk == 0
                  and prev_wit == 0 and mine_wit == 0)
    ok = ok and e["match"]
    report["log_tally_cross_checks"].append(e)
report["verdict"] = "PASS" if ok else "FAIL"
print(json.dumps(report, indent=1))
sys.exit(0 if ok else 1)
