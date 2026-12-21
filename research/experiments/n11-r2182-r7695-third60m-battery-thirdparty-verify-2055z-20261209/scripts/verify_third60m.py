import hashlib, re, sys
R = "/home/user/knowledge/kyouen-research"
B = R + "/_n11-r2182-r7695-third60m-battery-20261209"
L1016 = R + "/_n11-172nd-class1016-lane"
L9001 = R + "/_n11-186th-class9001-lane"
ok = 0; bad = 0
def chk(name, cond, detail=""):
    global ok, bad
    if cond: ok += 1; print("PASS " + name)
    else: bad += 1; print("FAIL " + name + " :: " + detail)

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def fields(p):
    line = open(p).read().strip().split("\n")[0]
    return line.split(",")

# --- C-block: prereg baseline pins (10) ---
pins = [
 (L1016 + "/third/third_impl.js", "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998", "C1.third_impl.1016"),
 (L9001 + "/third/third_impl.js", "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998", "C2.third_impl.9001"),
 (L1016 + "/output/r2182.done", "090f9de26730586a5b11afd7d0358637df10d1c64305de0cb9d0edf2946a03a1", "C3.r2182.done"),
 (L1016 + "/output/r2182.third.done", "e77bc591f4353cabf5625c485f9aa68615a6fd6ae6e1c9dd9ad6b84263c74104", "C4.r2182.third.done"),
 (L1016 + "/output/r2182.third.A.15000000", "370737e426014df694f0ceb4e39b8c00039ddae572620ce6977182118473dc89", "C5.r2182.third.A.15M"),
 (L1016 + "/output/r2182.third.A.30000000", "fb02e665cb44c0e71bc40ea126f61144b2048fbdb41645b4d28618f5c56f82f6", "C6.r2182.third.A.30M"),
 (L9001 + "/output/r7695.done", "5580aaf9682c7701ca3dc327a1366d94b9498220be7f17407c351a310423b8dd", "C7.r7695.done"),
 (L9001 + "/output/r7695.third.done", "e77bc591f4353cabf5625c485f9aa68615a6fd6ae6e1c9dd9ad6b84263c74104", "C8.r7695.third.done"),
 (L9001 + "/output/r7695.third.A.15000000", "dbf9e45930ef5503d62bc8ec325f1c030c565e74e78e76f0ee457f4433929b52", "C9.r7695.third.A.15M"),
 (L9001 + "/output/r7695.third.A.30000000", "46acbf03016b3dd6994880f68e42edd4684f920b18991ea3d1beb87968d1ee0a", "C10.r7695.third.A.30M"),
]
for p, exp, name in pins:
    chk(name, sha(p) == exp, "got " + sha(p))

# --- worklist identity + dupkey uniqueness ---
w1 = sha(L1016 + "/input/probe-worklist.csv"); w2 = sha(L9001 + "/input/probe-worklist.csv")
chk("C11.worklist-identical-lanes", w1 == w2 and w1 == "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa", w1)
wl = open(L9001 + "/input/probe-worklist.csv").read()
chk("C12.r2182-key-unique", wl.count("1315086275564273664,8,") == 1, str(wl.count("1315086275564273664,8,")))
chk("C13.r7695-key-unique", wl.count("1153203254461464576,544,") == 1, str(wl.count("1153203254461464576,544,")))

# --- D-block: done/third.done content vs prereg quotes ---
chk("C14.r2182.done-content", open(L1016 + "/output/r2182.done").read().strip() == "2 26230967 30000000")
chk("C15.r2182.third.done-content", open(L1016 + "/output/r2182.third.done").read().strip() == "0 30000001 30000000 indef")
chk("C16.r7695.done-content", open(L9001 + "/output/r7695.done").read().strip() == "1 25869677 30000000")
chk("C17.r7695.third.done-content", open(L9001 + "/output/r7695.third.done").read().strip() == "0 30000001 30000000 indef")

# --- battery outputs vs pre-registered expected forms ---
rows = {
  "2182": dict(lo="1315086275564273664", hi="8", legal="95", gate_v="2", lane=L1016),
  "7695": dict(lo="1153203254461464576", hi="544", legal="108", gate_v="1", lane=L9001),
}
for row, spec in rows.items():
    for side in ("A", "B"):
        p = B + "/output/r%s.third.%s.60000000" % (row, side)
        f = fields(p)
        n = "D.%s.%s" % (row, side)
        chk(n + ".row-field", f[1] == row, f[1])
        chk(n + ".key-lo", f[9] == spec["lo"], f[9])
        chk(n + ".key-hi", f[10] == spec["hi"], f[10])
        # expected form: decisive
        chk(n + ".verdict-matches-gate", f[5] == spec["gate_v"], "field6=" + f[5] + " gate=" + spec["gate_v"])
        chk(n + ".nodes-le-cap", f[6].isdigit() and int(f[6]) <= 60000000, f[6])
        chk(n + ".clean", f[11] == "clean", f[11])
        err = open(p + ".err").read()
        chk(n + ".err-benign", "UNDICI" in err and "Error" not in err, err[:80])
    fa = fields(B + "/output/r%s.third.A.60000000" % row)
    fb = fields(B + "/output/r%s.third.B.60000000" % row)
    chk("D.%s.pair-identical-fields-1-8-10minus" % row, fa[0:8] == fb[0:8] and fa[9:] == fb[9:],
        "A=" + ",".join(fa[:8]) + " B=" + ",".join(fb[:8]))

# --- log cross-check ---
log = open(B + "/output/third60m.log").read()
chk("E1.log-start-pin", "THIRD60M_START pid=" in log and "third=08ea958ff59c3234" in log, log[:100])
chk("E2.log-r2182-A", "r2182 A done: third,2182,5,95,95,2,30710098,16222582," in log)
chk("E3.log-r2182-B", "r2182 B done: third,2182,5,95,95,2,30710098,16222582," in log)
chk("E4.log-r7695-A", "r7695 A done: third,7695,5,108,108,1,30847534,16182444," in log)
chk("E5.log-r7695-B", "r7695 B: third,7695,5,108,108,1,30847534,16182444," in log)
chk("E6.all-complete", "THIRD60M_ALL_COMPLETE" in log)
chk("E7.pair-verdict-lines", log.count("PAIR_VERDICT identical") == 2, str(log.count("PAIR_VERDICT identical")))

# --- engine used == pinned engine (battery third/) ---
chk("E8.battery-engine-pin", sha(B + "/third/third_impl.js") == "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998", sha(B + "/third/third_impl.js"))

print("SUMMARY THIRD60M_VERIFY_OK=%d BAD=%d" % (ok, bad))
sys.exit(0 if bad == 0 else 1)
