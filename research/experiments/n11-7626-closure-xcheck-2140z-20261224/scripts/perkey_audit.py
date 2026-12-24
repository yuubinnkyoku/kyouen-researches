#!/usr/bin/env python3
"""Per-key raw audit (2030z cross-battery template invariants) for the two
closure-terminal keys of the 7626 battery (56097 WIN witness, 274524 the
first third-escalation record), plus a merged-raws partition spot-check for
those keys. Runs against the published per-key raws fetched byte-exact from
main (git blob sha1 verified at staging time). 2140z xcheck session.
11x11 empty board: UNKNOWN; verdicts not consumed.
"""
import sys

FAIL = 0


def check(name, ok, detail=""):
    global FAIL
    print(("PASS" if ok else "FAIL"), name, detail)
    if not ok:
        FAIL += 1


def gate_rows(path):
    rows = {}
    for line in open(path):
        if ",replay," in line:
            f = line.rstrip("\n").split(",")
            rows[f[2]] = f  # kid,cap,tag,replay,id,stones,legal,is_or,budget,result,nodes,wall,lo,hi
    return rows


def third_rows(path):
    rows = {}
    for line in open(path):
        f = line.rstrip("\n").split(",")
        if len(f) > 12 and f[3] == "third":
            rows[(f[1], f[2])] = f
    return rows


def strip_wall(f):
    # compare the third-row payload (fields 3..) excluding the A/B tag prefix
    # and the wall field (index 11 overall = index 8 within the payload)
    return f[3:11] + f[12:]


def main():
    keys = {}
    for line in open("input/keys-7626.txt"):
        p = line.split()
        if len(p) == 3:
            keys[p[0]] = (p[1], p[2])

    # ---------------- 56097 (WIN witness) ----------------
    kid = "56097"
    key, legal = keys[kid]
    lo, hi = key.split(":")
    g = gate_rows("pubraw/gate-56097.txt")
    check("56097 gate pp1-pp4 all present", sorted(g) == ["pp1", "pp2", "pp3", "pp4"])
    check("56097 gate 4/4 node-exact WIN 5007531 result=1 @15M budget==cap",
          all(v[10] == "5007531" and v[9] == "1" and v[8] == "15000000"
              and v[1] == "15000000" for v in g.values()))
    check("56097 gate stones=5 is_or=0 legal=78 key match",
          all(v[5] == "5" and v[7] == "0" and v[6] == legal
              and v[12] == lo and v[13] == hi for v in g.values()))
    t = third_rows("pubraw/third-56097.txt")
    tA, tB = t[("15000000", "A")], t[("15000000", "B")]
    check("56097 third A/B pair-identical (wall-excluded)", strip_wall(tA) == strip_wall(tB))
    check("56097 third WIN 5814136 ttHits 3247607 ttOv 1646861 clean legal 78",
          tA[8] == "1" and tA[9] == "5814136" and tA[10] == "3247607"
          and tA[16] == "ttOverwrites=1646861" and tA[14] == "clean"
          and tA[6] == legal and tA[7] == legal and tA[12] == lo and tA[13] == hi)
    lg = open("pubraw/legal-56097.txt").read().rstrip("\n").split(",")
    check("56097 legal probe derived=78 status=2 (7th field is probe status, not a result)",
          lg[4] == "78" and lg[6] == "2" and lg[9] == lo)
    dm = open("pubraw/done-56097.txt").read()
    check("56097 done marker capres=15000000 res15=1",
          dm == "KEY_DONE 56097 capres=15000000 res15=1 21:12:47Z\n")
    sl = open("pubraw/slice-56097.log").read()
    check("56097 slice KEY_DONE line == done marker line",
          "KEY_DONE 56097 capres=15000000 res15=1 21:12:47Z\n" in sl)
    check("56097 slice has single STOP_FIRST_WIN line",
          sl.count("STOP_FIRST_WIN") == 1 and "STOP_FIRST_WIN 56097 21:12:47Z\n" in sl)
    sw = open("pubraw/stop-first-win.txt").read()
    check("stop-first-win.txt exactly one line naming 56097",
          sw == "STOP_FIRST_WIN 56097 21:12:47Z\n")
    check("56097 cross-file verdict consistency (gate==third==done res15==WIN(1))",
          all(v[9] == "1" for v in g.values()) and tA[8] == "1" and "res15=1" in dm)

    # ---------------- 274524 (first third-escalation record) ----------------
    kid = "274524"
    key, legal = keys[kid]
    lo, hi = key.split(":")
    g = gate_rows("pubraw/gate-274524.txt")
    check("274524 gate pp1-pp4 all present", sorted(g) == ["pp1", "pp2", "pp3", "pp4"])
    check("274524 gate 4/4 node-exact LOSS 12911805 result=2 @15M budget==cap",
          all(v[10] == "12911805" and v[9] == "2" and v[8] == "15000000"
              and v[1] == "15000000" for v in g.values()))
    check("274524 gate stones=5 is_or=0 legal=99 key match",
          all(v[5] == "5" and v[7] == "0" and v[6] == legal
              and v[12] == lo and v[13] == hi for v in g.values()))
    t = third_rows("pubraw/third-274524.txt")
    tA, tB = t[("15000000", "A")], t[("15000000", "B")]
    tA30, tB30 = t[("30000000", "A30")], t[("30000000", "B30")]
    check("274524 third A/B @15M pair-identical INDET runlimit:cap 15000001",
          strip_wall(tA) == strip_wall(tB) and tA[8] == "0" and tA[9] == "15000001"
          and tA[14] == "runlimit:cap")
    check("274524 third A30/B30 @30M pair-identical LOSS 15209022 clean",
          strip_wall(tA30) == strip_wall(tB30) and tA30[8] == "2"
          and tA30[9] == "15209022" and tA30[14] == "clean")
    check("274524 third legal 99 both caps key match",
          all(x[6] == legal and x[7] == legal and x[12] == lo and x[13] == hi
              for x in (tA, tB, tA30, tB30)))
    lg = open("pubraw/legal-274524.txt").read().rstrip("\n").split(",")
    check("274524 legal probe derived=99 status=2",
          lg[4] == "99" and lg[6] == "2" and lg[9] == lo)
    dm = open("pubraw/done-274524.txt").read()
    check("274524 done marker capres=15000000 res15=2",
          dm == "KEY_DONE 274524 capres=15000000 res15=2 21:14:47Z\n")
    sl = open("pubraw/slice-274524.log").read()
    check("274524 slice KEY_DONE line == done marker line",
          "KEY_DONE 274524 capres=15000000 res15=2 21:14:47Z\n" in sl)
    check("274524 slice THIRD_INDET_AT_CAP escalation line present",
          "THIRD_INDET_AT_CAP 274524 escalating A30/B30 @30M 21:13:13Z\n" in sl)
    check("274524 cross-file verdict consistency (gate==A30==done res15==LOSS(2))",
          all(v[9] == "2" for v in g.values()) and tA30[8] == "2" and "res15=2" in dm)

    # ---------------- merged-raws partition spot-check ----------------
    merged_gate = open("pubraw/raw-gate-passes.txt").read()
    merged_third = open("pubraw/raw-third.txt").read()
    for kid in ("56097", "274524"):
        pk_gate = open(f"pubraw/gate-{kid}.txt").read()
        pk_third = open(f"pubraw/third-{kid}.txt").read()
        check(f"merged gate contains per-key gate-{kid}.txt byte-exact as a block",
              pk_gate in merged_gate)
        check(f"merged third contains per-key third-{kid}.txt byte-exact as a block",
              pk_third in merged_third)
    # priority-order spot check: 274524 (priority 18) block precedes 56097 (priority 62)
    order = [k for k in keys if f"\n{k},15000000,pp1,#" in merged_gate or merged_gate.startswith(f"{k},15000000,pp1,#")]
    check("merged gate key blocks follow keys-7626.txt priority order (47 blocks)",
          len(order) == 47 and order == [k for k in keys if k in set(order)],
          f"n={len(order)}")

    print(f"\nTOTAL: {'ALL PASS' if FAIL == 0 else str(FAIL) + ' FAILURES'}")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
