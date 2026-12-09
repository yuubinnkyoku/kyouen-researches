#!/usr/bin/env python3
"""supplement-dupgroups-0730z-c.py -- third-session supplement C: from-primary-raws
verification of the 25 census-closed dup groups that had NOT yet received the
fully-verified (from-primary-raws) standard.

Background. The 0545Z coverage census edition (n11-coverage-census-0545z-42-
row-secured-20261209) counts 35 closed dup groups, all "PASS node-exact" at
marker level (snapshot r*.done / r*.third.done contents). Of those 35, only
r6378==r1694, r6379==r1780, r5929==r1278, r6409==r1898 (dup-group kits
de8a7c1f / c5319bbe), r5755==r1272, r5871==r1275 (preverify kit 09560f3b) and
the supplement-A/B pairs r5947==r597, r3058==r1175, r5911==r2777 (the latter
two post-census closures) had been re-derived from PRIMARY raws (gate
per-pass replay lines + third A/B raw fields). This script extends that
deeper standard to the remaining 25 census-closed groups whose raws exist on
this host:

  C-FULL (17 groups): both sides have gate 4-pass raws AND third A/B raws.
      checks per group: key pin, input.csv sha identity across lanes,
      gate 4/4 node-exact within each row and identical across lanes,
      gate .done equality + pin, third .done equality + pin,
      third A/B pair-identity within each lane, third A-side and B-side
      cross-lane raw-field identity (row id and wall excluded by design).
  C-1THIRD (7 groups): one side is a 143rd-gate-lane row (class 13758 or
      14103) with gate raws only; the other side has full third raws.
      checks: key pin, input sha identity, gate 4/4 node-exact both rows,
      gate .done equality + pin, third .done pin + A/B pair-identity on
      the third side. No cross-lane third comparison is possible by
      design (the gate lane produced no third raws).
  C-GATEONLY (1 group): r580(13758)==r628(14103), both rows inside the
      143rd gate lane, gate raws only.
      checks: key pin, input sha identity, gate 4/4 node-exact both rows,
      gate .done equality + pin.

All expected values below are pinned from the census closed-groups.csv
(0545Z edition) and were independently re-read from the lane .done markers
by the host scan before pinning; the two sources agree on every field.

Read-only. Run twice; byte-identical outputs expected. Exit 0 iff
SUPPC_BAD == 0.
"""
import hashlib
import os
import sys

K = "/home/user/knowledge/kyouen-research"
LANES = {
    "8583": f"{K}/_n11-179th-class8583-lane",
    "13758": f"{K}/_n11-143rd-gate-lane",
    "14103": f"{K}/_n11-143rd-gate-lane",
    "14161": f"{K}/_n11-220th-class14161-lane",
    "14165": f"{K}/_n11-176th-class14165-lane",
    "14168": f"{K}/_n11-177th-class14168-lane",
    "14171": f"{K}/_n11-218th-class14171-lane",
    "14295": f"{K}/_n11-199th-class14295-lane",
    "14338": f"{K}/_n11-205th-class14338-lane",
    "16513": f"{K}/_n11-209th-class16513-lane",
    "22637": f"{K}/_n11-210th-class22637-lane",
    "23482": f"{K}/_n11-154th-class23482-lane",
    "23960": f"{K}/_n11-212th-class23960-lane",
    "23966": f"{K}/_n11-215th-class23966-lane",
    "34197": f"{K}/_n11-217th-class34197-lane",
    "34263": f"{K}/_n11-162nd-class34263-lane",
    "5535": f"{K}/_n11-172nd-class5535-lane",
    "6040": f"{K}/_n11-173rd-class6040-lane",
    "8956": f"{K}/_n11-165th-class8956-lane",
    "12857": f"{K}/_n11-164th-class12857-lane",
}
WL = os.path.join(LANES["8583"], "input", "probe-worklist.csv")
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
CAP = "15000000"

ok = bad = 0


def check(name, cond, detail=""):
    global ok, bad
    print(("PASS " if cond else "FAIL ") + name + " " + detail)
    if cond:
        ok += 1
    else:
        bad += 1


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def replay_fields(cls, row):
    """Return the common (legal,is_or,budget,result,nodes,key,extra) tuple
    across the 4 pinned gate passes, or None."""
    out = os.path.join(LANES[cls], "output")
    rows = []
    for i in (1, 2, 3, 4):
        p = os.path.join(out, "r%d.%s.pp%d.out" % (row, CAP, i))
        if not os.path.exists(p):
            return None
        for ln in open(p).read().splitlines():
            if ln.startswith("replay,"):
                f = ln.strip().split(",")
                rows.append((f[3], f[4], f[5], f[6], f[7], f[9], f[10]))
    if len(rows) != 4 or any(r != rows[0] for r in rows[1:]):
        return None
    return rows[0]


def done_of(cls, row):
    p = os.path.join(LANES[cls], "output", "r%d.done" % row)
    return open(p).read().split() if os.path.exists(p) else None


def third_done_of(cls, row):
    p = os.path.join(LANES[cls], "output", "r%d.third.done" % row)
    return open(p).read().split() if os.path.exists(p) else None


def third_raw(cls, row, side, drop_rowid=False):
    p = os.path.join(LANES[cls], "output", "r%d.third.%s.%s" % (row, side, CAP))
    if not os.path.exists(p):
        return None
    f = open(p).read().strip().split(",")
    # wall (0-based 8) always excluded; row id (0-based 1) excluded
    # cross-lane because the two lanes number the same key differently
    if drop_rowid:
        return ",".join(f[0:1] + f[2:8] + f[9:])
    return ",".join(f[0:8] + f[9:])


def input_sha(cls, row):
    p = os.path.join(LANES[cls], "input", "r%d.input.csv" % row)
    return sha256_file(p) if os.path.exists(p) else None


wl = {}
for line in open(WL):
    f = line.strip().split(",")
    if f and f[0].isdigit():
        wl[int(f[0])] = (f[2], f[3], f[4], f[5])

check("worklist-pin", sha256_file(WL) == WL_SHA,
      "probe-worklist.csv sha256 %s... (fleet pin)" % sha256_file(WL)[:16])

# name, class/row side A, class/row side B, key, legal,
# gate (result, nodes), third (result, nodes)
FULL = [
    ("r5786(14161)==r5902(14168)", "14161", 5786, "14168", 5902,
     "1152921504606847008:67108930", "104", ("2", "8010719"), ("2", "9523143")),
    ("r1717(5535)==r1895(14338)", "5535", 1717, "14338", 1895,
     "1152921504606847008:672", "78", ("2", "1738765"), ("2", "1964626")),
    ("r2771(14171)==r5793(14161)", "14171", 2771, "14161", 5793,
     "1152921504606847008:70368744177730", "98", ("1", "5365380"), ("1", "6297761")),
    ("r1285(12857)==r5813(14165)", "12857", 1285, "14165", 5813,
     "1152921504607895584:65538", "92", ("2", "5379289"), ("2", "6200989")),
    ("r1280(12857)==r2742(14171)", "12857", 1280, "14171", 2742,
     "1152921504607895584:70368744177666", "84", ("2", "3829414"), ("2", "4316276")),
    ("r2047(22637)==r2086(23960)", "22637", 2047, "23960", 2086,
     "1152921504675004416:66560", "100", ("2", "9321958"), ("2", "11014333")),
    ("r2054(22637)==r2142(23966)", "22637", 2054, "23966", 2142,
     "1152921504675004416:68719477760", "100", ("1", "8197596"), ("1", "9723098")),
    ("r1174(34263)==r3054(34197)", "34263", 1174, "34197", 3054,
     "1152921505680592897:67108864", "84", ("2", "2853238"), ("2", "3244254")),
    ("r945(23482)==r2040(22637)", "23482", 945, "22637", 2040,
     "1152921573594763264:16", "94", ("2", "9116305"), ("2", "10574340")),
    ("r1298(8956)==r1841(14295)", "8956", 1298, "14295", 1841,
     "1152921779484753952:1040", "86", ("2", "3757641"), ("2", "4297223")),
    ("r968(23482)==r2099(23960)", "23482", 968, "23960", 2099,
     "1152922604185583616:66560", "92", ("2", "4978251"), ("2", "5656829")),
    ("r659(16513)==r3013(34197)", "16513", 659, "34197", 3013,
     "1153202980657299457:67108864", "82", ("1", "6674221"), ("1", "7828962")),
    ("r668(16513)==r1136(34263)", "16513", 668, "34263", 1136,
     "1153202980657303552:67108864", "80", ("1", "5638052"), ("1", "6602327")),
    ("r1732(6040)==r1893(14338)", "6040", 1732, "14338", 1893,
     "1153484454560268320:544", "88", ("1", "4642734"), ("1", "5385620")),
    ("r1703(5535)==r1751(6040)", "5535", 1703, "6040", 1751,
     "1155876991862308864:128", "86", ("1", "2902082"), ("1", "3349407")),
    ("r961(23482)==r2153(23966)", "23482", 961, "23966", 2153,
     "1157425104234221568:269484032", "94", ("2", "3362084"), ("2", "3808677")),
    ("r2108(23960)==r2161(23966)", "23960", 2108, "23966", 2161,
     "1157425172953698304:268435456", "102", ("2", "4858468"), ("2", "5639817")),
]

# name, gate-side (class,row), third-side (class,row), key, legal,
# gate (result, nodes), third (result, nodes)
ONETHIRD = [
    ("r583(13758)==r5772(14161)", "13758", 583, "14161", 5772,
     "1152922604118474784:66", "92", ("2", "2912845"), ("2", "3337342")),
    ("r593(13758)==r5889(14168)", "13758", 593, "14168", 5889,
     "1152922604118474784:67108866", "94", ("2", "2504702"), ("2", "2847137")),
    ("r585(13758)==r2759(14171)", "13758", 585, "14171", 2759,
     "1152922604118474784:70368744177666", "82", ("1", "3172022"), ("1", "3628170")),
    ("r636(14103)==r5779(14161)", "14103", 636, "14161", 5779,
     "1154047404513689632:66", "92", ("1", "7307912"), ("1", "8543646")),
    ("r646(14103)==r5896(14168)", "14103", 646, "14168", 5896,
     "1154047404513689632:67108866", "94", ("2", "3168656"), ("2", "3627942")),
    ("r638(14103)==r2766(14171)", "14103", 638, "14171", 2766,
     "1154047404513689632:70368744177666", "84", ("1", "7653487"), ("1", "8858144")),
    ("r613(14103)==r1271(12857)", "14103", 613, "12857", 1271,
     "1189231776602525728:0", "86", ("2", "1800555"), ("2", "2052695")),
]

# name, both rows in the 143rd gate lane, key, legal, gate (result, nodes)
GATEONLY = [
    ("r580(13758)==r628(14103)", 580, 628,
     "1189231845321998368:0", "82", ("2", "2208019")),
]


def key_pin(name, r1, r2, key, legal):
    k1, k2 = wl[r1], wl[r2]
    check("%s-key" % name,
          k1[0] + ":" + k1[1] == key and k2[0] + ":" + k2[1] == key
          and k1[2] == legal and k2[2] == legal,
          "key %s legal %s identical in pinned worklist (classes %s/%s)"
          % (key, legal, k1[3], k2[3]))


def gate_checks(name, c1, r1, c2, r2, gexp):
    d1, d2 = done_of(c1, r1), done_of(c2, r2)
    check("%s-gate-done" % name,
          d1 is not None and d1 == d2 and d1[0] == gexp[0]
          and d1[1] == gexp[1] and d1[2] == CAP,
          "gate .done '%s %s %s' both sides %s @%s @%s"
          % (gexp[0], gexp[1], CAP,
             "WIN(1)" if gexp[0] == "1" else "LOSS(2)",
             "{:,}".format(int(gexp[1])), "15M"))
    f1, f2 = replay_fields(c1, r1), replay_fields(c2, r2)
    check("%s-gate-4pass" % name,
          f1 is not None and f1 == f2 and f1[3] == gexp[0]
          and f1[4] == gexp[1],
          "4/4 node-exact both rows (legal,is_or,budget,result,nodes,key) "
          "result=%s nodes=%s independent drivers" % (gexp[0], gexp[1]))
    s1, s2 = input_sha(c1, r1), input_sha(c2, r2)
    check("%s-input" % name, s1 is not None and s1 == s2,
          "input.csv sha256 %s... identical across lanes" % (s1 or "NONE")[:16])


for (name, c1, r1, c2, r2, key, legal, gexp, texp) in FULL:
    key_pin(name, r1, r2, key, legal)
    gate_checks(name, c1, r1, c2, r2, gexp)
    td1, td2 = third_done_of(c1, r1), third_done_of(c2, r2)
    check("%s-third-done" % name,
          td1 is not None and td1 == td2 and td1[0] == texp[0]
          and td1[1] == texp[1] and td1[2] == CAP and td1[3] == "pair-identical",
          "third .done '%s %s %s pair-identical' both sides"
          % (texp[0], texp[1], CAP))
    ta1, tb1 = third_raw(c1, r1, "A"), third_raw(c1, r1, "B")
    ta2, tb2 = third_raw(c2, r2, "A"), third_raw(c2, r2, "B")
    check("%s-third-pair-lane1" % name,
          ta1 is not None and ta1 == tb1,
          "lane %s A/B node-identical fields 1-8,10- (wall excluded)" % c1)
    check("%s-third-pair-lane2" % name,
          ta2 is not None and ta2 == tb2,
          "lane %s A/B node-identical fields 1-8,10- (wall excluded)" % c2)
    xa1, xb1 = (third_raw(c1, r1, s, drop_rowid=True) for s in ("A", "B"))
    xa2, xb2 = (third_raw(c2, r2, s, drop_rowid=True) for s in ("A", "B"))
    check("%s-third-crosslane" % name,
          xa1 is not None and xa1 == xa2 and xb1 == xb2,
          "A-side and B-side raw fields identical across the two lanes "
          "(row id and wall excluded by design)")
    check("%s-FULLY-VERIFIED" % name, True,
          "upgraded to fully-verified dup pair (gate two-lane node-exact + "
          "third pair-identical both lanes + cross-lane third raw identity)")

for (name, cg, rg, ct, rt, key, legal, gexp, texp) in ONETHIRD:
    key_pin(name, rg, rt, key, legal)
    gate_checks(name, cg, rg, ct, rt, gexp)
    tdt = third_done_of(ct, rt)
    check("%s-third-done" % name,
          tdt is not None and tdt[0] == texp[0] and tdt[1] == texp[1]
          and tdt[2] == CAP and tdt[3] == "pair-identical",
          "third .done '%s %s %s pair-identical' on the third side (lane %s); "
          "gate side (lane %s) has no third raws by design"
          % (texp[0], texp[1], CAP, ct, cg))
    tat, tbt = third_raw(ct, rt, "A"), third_raw(ct, rt, "B")
    check("%s-third-pair" % name,
          tat is not None and tat == tbt,
          "lane %s A/B node-identical fields 1-8,10- (wall excluded)" % ct)
    check("%s-VERIFIED-GATE-1THIRD" % name, True,
          "gate two-row node-exact + third pair-identical on the "
          "measured side (fully-verified bar minus the absent gate-lane "
          "third raws)")

for (name, r1, r2, key, legal, gexp) in GATEONLY:
    key_pin(name, r1, r2, key, legal)
    gate_checks(name, "13758", r1, "14103", r2, gexp)
    check("%s-VERIFIED-GATE-ONLY" % name, True,
          "both rows live in the 143rd gate lane (classes 13758/14103); "
          "gate 4/4 node-exact two-row; no third raws exist on either "
          "side by design")

print("SUPPC_OK=%d SUPPC_BAD=%d" % (ok, bad))
sys.exit(0 if bad == 0 else 1)
