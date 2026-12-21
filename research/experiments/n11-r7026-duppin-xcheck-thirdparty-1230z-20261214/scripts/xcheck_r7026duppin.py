#!/usr/bin/env python3
"""xcheck_r7026duppin.py <kit-dir> <reference-dir> -- independent
third-party re-verification of the r7026 dup-pin side kit
(n11-r7026-duppin-side-1230z-20261214, r2328==r7026 forward pin
discharge).

Written from scratch for the 1230z cross-lane xcheck session; does NOT
reuse verify_r7026_duppin.py code. Extra coverage beyond the published
verifier: cross-check of the r2328 facts line and the ARMED pin values
against the independently published 1105z lane-completion kit
(rows2276-2331-facts.txt + results-gate-4137.csv), per-pass stones/
is_or/wall_s/replay_done/empty-stderr checks, cross-row third ledger
agreement field-by-field, and driver hardening disclosure checks.

Reference dir expects:
  rows2276-2331-facts.txt   (1105z kit input)
  results-gate-4137.csv     (1105z kit output)

Exit 0 iff BAD == 0. Deterministic.
"""
import hashlib
import sys

OK = 0
BAD = 0


def chk(cond, label):
    global OK, BAD
    if cond:
        OK += 1
        print("PASS " + label)
    else:
        BAD += 1
        print("BAD  " + label)


def sha256f(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def rt(p):
    with open(p) as f:
        return f.read()


def replay(p):
    for ln in rt(p).splitlines():
        if ln.startswith("replay,"):
            return ln.split(",")
    return None


def third(p):
    for ln in rt(p).splitlines():
        if ln.startswith("third,"):
            return ln.split(",")
    return None


def main():
    kit = sys.argv[1].rstrip("/")
    ref = sys.argv[2].rstrip("/")

    LO, HI, LEGAL = "3459327463775010816", "68719476736", "90"
    GATE = ("1", "3771369")
    THIRD = ("1", "4391254")

    print("== U0 transport: every MANIFEST file sha256 ==")
    n = 0
    for ln in rt(kit + "/MANIFEST-sha256").splitlines():
        ln = ln.strip()
        if not ln:
            continue
        h, p = ln.split(None, 1)
        n += 1
        chk(sha256f(kit + "/" + p) == h, "transport sha256 " + p)
    chk(n == 31, "MANIFEST lists 31 files (got %d)" % n)

    print("== U1 dup-key identity from the pinned worklist lines ==")
    wl = {}
    for ln in rt(kit + "/input/worklist-lines-r2328-r7026.txt").splitlines():
        f = ln.split(",")
        if f[0].isdigit():
            wl[int(f[0])] = f
    chk(2328 in wl and 7026 in wl, "worklist lines present for r2328 and r7026")
    for r in (2328, 7026):
        f = wl[r]
        chk(f[1] == "153612" and f[2] == LO and f[3] == HI and f[4] == LEGAL,
            "r%d s5_index/lo/hi/legal == 153612/%s:%s/%s" % (r, LO, HI, LEGAL))
    chk(wl[2328][5] == "4137" and wl[7026][5] == "5842",
        "serving classes 4137 / 5842")
    chk(wl[2328][9] == "2" and wl[7026][9] == "2",
        "membership_class_count == 2 on both lines (dup pair)")

    print("== U2 facts + input CSV (cross-checked vs the 1105z kit) ==")
    facts1105 = {}
    for ln in rt(ref + "/rows2276-2331-facts.txt").splitlines():
        f = ln.split(",")
        facts1105[int(f[0])] = (f[1], f[2])
    chk(facts1105[2328] == (LO + ":" + HI, LEGAL),
        "1105z facts r2328 == %s:%s,%s (independent source)" % (LO, HI, LEGAL))
    fl = rt(kit + "/input/r2328-facts-line.txt").strip()
    chk(fl == "2328,%s:%s,%s" % (LO, HI, LEGAL),
        "kit r2328 facts line == 1105z facts line")
    c1 = rt(kit + "/input/r7026.input.csv")
    c2 = rt(kit + "/input/r2328-reference/r2328.input.csv")
    chk(c1 == c2, "r7026 input CSV byte-identical to r2328 lane input (dup-key witness)")
    t = c1.strip().split(",")
    chk(t[0] == "target" and t[2] == "5" and t[3] == LO and t[4] == HI
        and t[5] == LEGAL, "input CSV target/stones/lo/hi/legal")

    print("== U3 gate batteries: r7026 fresh + r2328 reference, 4/4 each ==")
    for row, d in ((7026, "output"), (2328, "input/r2328-reference")):
        sigs = []
        for i in (1, 2, 3, 4):
            p = "%s/%s/r%d.15000000.pp%d.out" % (kit, d, row, i)
            f = replay(p)
            chk(f is not None, "r%d pp%d replay line" % (row, i))
            if f is None:
                continue
            sigs.append(f)
            chk(f[2] == "5" and f[3] == LEGAL and f[4] == "0"
                and f[5] == "15000000",
                "r%d pp%d stones/legal/is_or/budget" % (row, i))
            chk(f[9] == LO and f[10] == HI, "r%d pp%d keys == dup key" % (row, i))
            chk("# replay_done" in rt(p), "r%d pp%d replay_done" % (row, i))
            try:
                chk(float(f[8]) > 0, "r%d pp%d wall_s>0" % (row, i))
            except ValueError:
                chk(False, "r%d pp%d wall_s numeric" % (row, i))
            if d == "output":
                chk(rt("%s/%s/r%d.15000000.pp%d.err" % (kit, d, row, i)).strip() == "",
                    "r%d pp%d stderr empty" % (row, i))
        core = [tuple(s[3:8]) for s in sigs]
        chk(len(set(core)) == 1 and len(core) == 4,
            "r%d gate 4/4 node-exact %s" % (row, ",".join(core[0])))
        chk(core[0][3] == GATE[0] and core[0][4] == GATE[1],
            "r%d gate result=%s nodes=%s" % (row, GATE[0], GATE[1]))
    g = rt(kit + "/output/r7026.gate.fields4-8").strip()
    chk(g == "%s,0,15000000,%s,%s" % (LEGAL, GATE[0], GATE[1]),
        "r7026.gate.fields4-8 marker")

    print("== U4 third pairs (A/B) and cross-row agreement ==")
    ta7 = third(kit + "/output/r7026.third.A.15000000")
    tb7 = third(kit + "/output/r7026.third.B.15000000")
    ta2 = third(kit + "/input/r2328-reference/r2328.third.A.15000000")
    tb2 = third(kit + "/input/r2328-reference/r2328.third.B.15000000")
    for nm, ta, tb in (("r7026", ta7, tb7), ("r2328", ta2, tb2)):
        chk(ta is not None and tb is not None, "%s third A/B lines" % nm)
        if ta is None or tb is None:
            continue
        chk(ta[0:8] == tb[0:8] and ta[9:] == tb[9:],
            "%s third pair identical (wallS excluded)" % nm)
        chk(ta[5] == THIRD[0] and ta[6] == THIRD[1] and ta[11] == "clean",
            "%s third result=%s nodes=%s clean" % (nm, THIRD[0], THIRD[1]))
        chk(ta[2] == "5" and ta[3] == LEGAL and ta[4] == LEGAL
            and ta[9] == LO and ta[10] == HI, "%s third stones/legal/key" % nm)
    chk(ta7[1] == "7026" and ta2[1] == "2328", "third row ids 7026 / 2328")
    chk(ta7[0] == ta2[0] and ta7[2:8] == ta2[2:8] and ta7[9:] == ta2[9:],
        "cross-row third ledger identical on every field except row id/wallS "
        "(nodes %s, secondary %s, %s)" % (ta7[6], ta7[7], ",".join(ta7[12:])))

    print("== U5 markers ==")
    chk(rt(kit + "/output/r7026.done").split() == ["1", "3771369", "15000000"],
        "r7026.done marker")
    chk(rt(kit + "/output/r7026.third.done").split() == ["1", "4391254", "15000000", "pair-identical"],
        "r7026.third.done marker")
    chk(rt(kit + "/input/r2328-reference/r2328.done").split() == ["1", "3771369", "15000000"],
        "r2328.done marker (reference)")
    chk(rt(kit + "/input/r2328-reference/r2328.third.done").split() == ["1", "4391254", "15000000", "pair-identical"],
        "r2328.third.done marker (reference)")

    print("== U6 measure.log hygiene ==")
    log = rt(kit + "/output/measure.log")
    chk("R7026_START" in log and "bin=36542394eb3f7ab0" in log
        and "third=08ea958ff59c3234" in log, "START line with asset pin prefixes")
    chk("r7026 15M 4/4 node-exact result=1 nodes=3771369" in log,
        "gate 4/4 line")
    chk("r7026 third pair node-identical cap=15000000 result=1 nodes=4391254" in log,
        "third pair line")
    chk("R7026_DONE" in log, "DONE line")
    for tok in ("HARD_ERROR", "FINDING", "NOT_NODE_EXACT", "PAIR_MISMATCH", "empty"):
        chk(tok not in log, "log free of %s" % tok)

    print("== U7 ARMED pin values vs the independently published 1105z report ==")
    row1105 = None
    for ln in rt(ref + "/results-gate-4137.csv").splitlines():
        f = ln.split(",")
        if f[0] == "2328":
            row1105 = f
            break
    chk(row1105 is not None, "1105z results CSV has r2328")
    chk(row1105[1] == LO + ":" + HI and row1105[2] == LEGAL,
        "1105z r2328 key/legal")
    chk(row1105[3] == "15000000" and row1105[4] == "1" and row1105[5] == "3771369",
        "1105z r2328 gate cap/verdict/nodes == ARMED pin values")
    chk(row1105[6] == "1" and row1105[7] == "4391254" and row1105[8] == "15000000"
        and row1105[9] == "identical",
        "1105z r2328 third verdict/nodes/cap/pair == ARMED pin values")
    chk(row1105[4] == GATE[0] and row1105[5] == GATE[1]
        and row1105[6] == THIRD[0] and row1105[7] == THIRD[1],
        "r7026 side measurement reproduces the 1105z r2328 ledger exactly")

    print("== U8 driver hardening disclosure ==")
    drv = rt(kit + "/scripts/measure_r7026.sh")
    chk("HARD ERROR" in drv and "exit 1" in drv,
        "driver treats empty/short/corrupt output as hard error (1215z lesson)")
    chk("--n=11 --memo=22 --only=5 --exact-order=count" in drv
        and "--exact-replay-budget=15000000" in drv,
        "driver gate command line == lane protocol @15M")
    chk("--lo=3459327463775010816 --hi=68719476736 --stones=5 --legal=90 "
        "--row=7026 --cap=15000000" in drv,
        "driver third command line == lane protocol @15M")
    chk("36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" in drv
        and "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" in drv,
        "driver pins host_bin / third_impl.js full sha256")

    print("XCHECKR7026_OK=%d BAD=%d" % (OK, BAD))
    sys.exit(0 if BAD == 0 else 1)


if __name__ == "__main__":
    main()
