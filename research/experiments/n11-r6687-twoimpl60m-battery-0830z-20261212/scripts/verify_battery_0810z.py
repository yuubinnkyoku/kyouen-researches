#!/usr/bin/env python3
"""verify_battery_0810z.py -- self-contained verifier for the r6687
two-impl 60M battery kit (2026-12-12, 0810z session).

Pure stdlib; deterministic by construction. Re-parses only the kit
files (no lane dirs, no knowledge mount needed beyond this directory):
engine pins, input target lines, k18 calibration, the r6687 @30M
replica-vs-fleet reproduction, the gate 4-pass 60M battery, the third
A/B pair 60M, cross-implementation agreement, and the driver log
structure. Run twice; outputs must be byte-identical.

Usage: python3 verify_battery_0810z.py [--kit DIR]
"""
import hashlib
import sys
import os

_default_kit = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KIT = os.path.abspath(sys.argv[sys.argv.index("--kit") + 1]) if "--kit" in sys.argv else _default_kit

OK = 0
BAD = 0
LINES = []


def ok(msg):
    global OK
    OK += 1
    LINES.append("OK   " + msg)


def bad(msg):
    global BAD
    BAD += 1
    LINES.append("BAD  " + msg)


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def read(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def replay_fields(path):
    """Return the replay line's fields 4-8 (legal,is_or,budget,result,nodes)."""
    for line in read(path).splitlines():
        if line.startswith("replay,"):
            parts = line.split(",")
            return ",".join(parts[3:8])
    return None


def third_fields(path):
    """Return the third line split into fields (1-indexed semantics of the kit)."""
    for line in read(path).splitlines():
        if line.startswith("third,"):
            return line.split(",")
    return None


def main():
    # ---- S1: engine pins ----
    js_path = os.path.join(KIT, "scripts", "jsreplay.js")
    ti_path = os.path.join(KIT, "third", "third_impl.js")
    expect = {
        "scripts/jsreplay.js": "845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df",
        "third/third_impl.js": "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998",
    }
    for rel, pin in expect.items():
        p = os.path.join(KIT, rel)
        if not os.path.exists(p):
            bad(rel + " missing")
            continue
        h = sha256(p)
        if h == pin:
            ok(rel + " sha256 == fleet pin (" + pin[:16] + "...)")
        else:
            bad(rel + " sha256 MISMATCH got=" + h)

    # ---- S2: input target lines ----
    expect_in = {
        "input/k18.input.csv": "target,0,5,1152921504606848033,268435456,88,0,0,0,0,0\n",
        "input/r6687.input.csv": "target,0,5,1152922054363713536,32,103,0,0,0,0,0\n",
    }
    for rel, want in expect_in.items():
        p = os.path.join(KIT, rel)
        if not os.path.exists(p):
            bad(rel + " missing")
            continue
        got = read(p)
        if got == want:
            ok(rel + " target line exact (key 1152922054363713536:32, legal 103)" if "r6687" in rel else rel + " target line exact")
        else:
            bad(rel + " content MISMATCH: " + repr(got))
    k18_sha = sha256(os.path.join(KIT, "input", "k18.input.csv"))
    if k18_sha == "40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629":
        ok("input/k18.input.csv sha256 == fleet pin 40a6aa78...")
    else:
        bad("input/k18.input.csv sha256 != fleet pin: " + k18_sha)

    # ---- S3: k18 calibration ----
    out = os.path.join(KIT, "output")
    c1 = replay_fields(os.path.join(out, "k18cal.pp1.out"))
    c2 = replay_fields(os.path.join(out, "k18cal.pp2.out"))
    if c1 == "88,0,15000000,2,2794769" and c1 == c2:
        ok("k18 gate 2/2 node-exact == fleet expectation [88,0,15000000,2,2794769]")
    else:
        bad("k18 gate calibration MISMATCH [%s][%s]" % (c1, c2))
    for i in (1, 2):
        p = os.path.join(out, "k18cal.pp%d.out" % i)
        if "# replay_done rows=1" in read(p):
            ok("k18cal.pp%d.out replay_done marker present" % i)
        else:
            bad("k18cal.pp%d.out missing replay_done marker" % i)
    t1 = third_fields(os.path.join(out, "k18cal.third.txt"))
    if t1 is None:
        bad("k18cal.third.txt missing third line")
    else:
        prefix = ",".join(t1[:8])
        if prefix == "third,k18cal,5,88,88,2,3206199,1825665":
            ok("k18 third prefix exact [third,k18cal,5,88,88,2,3206199,1825665]")
        else:
            bad("k18 third prefix MISMATCH: " + prefix)
        if len(t1) >= 13 and t1[12] == "quads=95670":
            ok("k18 third quads=95670")
        else:
            bad("k18 third quads field unexpected: " + ",".join(t1[12:14]))

    # ---- S4: r6687 gate 30M replica-vs-fleet reproduction ----
    r30 = replay_fields(os.path.join(out, "r6687.30000000.repro.out"))
    if r30 == "103,0,30000000,0,30000000":
        ok("r6687 gate 30M repro == lane-recorded INDET form [103,0,30000000,0,30000000]")
    else:
        bad("r6687 gate 30M repro MISMATCH: " + str(r30))

    # ---- S5: gate 60M battery, 4 fresh-cold passes ----
    g = []
    for i in (1, 2, 3, 4):
        p = os.path.join(out, "r6687.60000000.pp%d.out" % i)
        if not os.path.exists(p):
            bad("gate pass pp%d missing" % i)
            g.append(None)
            continue
        if "# replay_done rows=1" not in read(p):
            bad("gate pass pp%d missing replay_done marker" % i)
        g.append(replay_fields(p))
    if all(x is not None for x in g):
        if g[0] == g[1] == g[2] == g[3]:
            ok("gate 60M 4/4 node-exact on fields 4-8 [" + g[0] + "]")
        else:
            bad("gate 60M node MISMATCH across passes: " + repr(g))
        parts = g[0].split(",")
        if len(parts) == 5:
            legal, is_or, budget, result, nodes = parts
            if legal == "103" and is_or == "0" and budget == "60000000":
                ok("gate 60M form: legal=103 is_or=0 budget=60000000")
            else:
                bad("gate 60M form unexpected: " + g[0])
            if result in ("1", "2"):
                if int(nodes) <= 60000000:
                    ok("gate 60M DECISIVE result=%s nodes=%s (<= cap)" % (result, nodes))
                else:
                    bad("gate 60M decisive but nodes over cap: " + nodes)
            elif result == "0":
                if nodes == "60000000":
                    ok("gate 60M INDET at cap (indef-60m)")
                else:
                    bad("gate 60M result=0 but nodes != cap: " + nodes)
            else:
                bad("gate 60M result code unexpected: " + result)
    done = os.path.join(out, "r6687.60m.done")
    if os.path.exists(done):
        if read(done).strip() == (g[0] if g[0] else ""):
            ok("r6687.60m.done marker == gate fields")
        else:
            bad("r6687.60m.done marker MISMATCH: " + read(done).strip())

    # ---- S6: third 60M A/B pair ----
    ta = third_fields(os.path.join(out, "r6687.third.A.60000000"))
    tb = third_fields(os.path.join(out, "r6687.third.B.60000000"))
    if ta is None or tb is None:
        bad("third pair files missing a third line")
    else:
        fa = ",".join(ta[:8] + ta[9:])
        fb = ",".join(tb[:8] + tb[9:])
        if fa == fb:
            ok("third 60M A/B pair node-identical on fields 1-8,10-")
        else:
            bad("third 60M PAIR MISMATCH:\n  A=" + fa + "\n  B=" + fb)
        if ta[1] == "r6687x60m" and ta[2] == "5" and ta[3] == "103" and ta[4] == "103":
            ok("third 60M row/stones/legal echo exact (r6687x60m,5,103,103)")
        else:
            bad("third 60M echo unexpected: " + ",".join(ta[:5]))
        if ta[9] == "1152922054363713536" and ta[10] == "32":
            ok("third 60M key echo exact (1152922054363713536:32)")
        else:
            bad("third 60M key echo unexpected: " + ta[9] + ":" + ta[10])
        res, nodes, reason = ta[5], ta[6], ta[11]
        if res in ("1", "2") and reason == "clean" and int(nodes) <= 60000000:
            ok("third 60M DECISIVE result=%s nodes=%s reason=clean" % (res, nodes))
        elif res == "0" and reason.startswith("runlimit") and int(nodes) == 60000001:
            ok("third 60M INDET runlimit:cap at 60M (indef-60m)")
        else:
            bad("third 60M form unexpected: result=%s nodes=%s reason=%s" % (res, nodes, reason))
        if ta[12] == "quads=95670":
            ok("third 60M quads=95670")
        else:
            bad("third 60M quads unexpected: " + ta[12])
        tdone = os.path.join(out, "r6687.third.done")
        if os.path.exists(tdone):
            want = "%s %s 60000000 pair-identical" % (res, nodes)
            if read(tdone).strip() == want:
                ok("r6687.third.done marker == third pair summary")
            else:
                bad("r6687.third.done marker MISMATCH: " + read(tdone).strip())

        # ---- S7: cross-implementation agreement ----
        if g[0] is not None and len(g[0].split(",")) == 5:
            gres = g[0].split(",")[3]
            if gres in ("1", "2") and res in ("1", "2"):
                if gres == res:
                    ok("cross-impl agreement: gate result=%s == third result=%s" % (gres, res))
                else:
                    bad("CROSS-IMPL WIN/LOSS CONFLICT: gate=%s third=%s" % (gres, res))
            elif gres == "0" and res == "0":
                ok("cross-impl both INDET at 60M (indef-60m, two-impl-open remains)")
            else:
                ok("cross-impl mixed: gate=%s third=%s (one impl open at 60M)" % (gres, res))

    # ---- S8: driver log structure ----
    log = read(os.path.join(out, "battery60m_r6687.log"))
    need = [
        "BATTERY60M_R6687_START",
        "k18cal OK gate[88,0,15000000,2,2794769] third-pair-prefix-ok",
        "r6687 30M repro OK [103,0,30000000,0,30000000]",
        "gate 60M 4/4 node-exact",
        "third pair node-identical cap=60000000",
        "BATTERY60M_R6687_ALL_COMPLETE",
    ]
    for s in need:
        if s in log:
            ok("log contains: " + s)
        else:
            bad("log missing: " + s)
    if "k18cal MISMATCH" in log and "ABORT" in log:
        ok("log discloses the pre-erratum calibration ABORT (typo gate worked as designed)")

    print("\n".join(LINES))
    print("VERIFY_OK=%d VERIFY_BAD=%d" % (OK, BAD))
    sys.exit(0 if BAD == 0 else 1)


if __name__ == "__main__":
    main()
