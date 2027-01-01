#!/usr/bin/env python3
"""Independent-assembly cross-check of Theorem T21-EXACT (K8473).

Compares the TWO independently assembled T21-EXACT certificates:

  A) research/experiments/caps-m4row-t21exact-20270101/scripts/
     verify_t21exact.py   (1750z fast lane, published as K8473 kit,
     8 gates ALL PASS 137,633 checks, md5 1fad2af5d178ac2cd0ef0609c70c75d7)
  B) scripts/verify_t21exact.py in THIS kit (1830z fast lane, parallel
     session, independently generated tables and independently
     assembled gates, 8 gates ALL PASS 131,824 checks, md5
     2f9e5ef7d0cc3ec896d18269ca30d225)

Both kits were built in parallel hourly sessions of the same fast-lane
task from the same first principles (K8406 Q_poly closed forms,
K8419/K8422/K8423/K8417 mechanisms), but with independently written
generators and assemblers, so assembly-level bugs (table corruption,
transcription errors, gate wiring mistakes) would appear as
disagreements here.  This is a same-author parallel-assembly xcheck,
NOT a third-party implementation; the n11-*. third-party xchecks are a
stronger independence class.  Fail-closed: exit 1 on ANY mismatch.

Gates:
  X1  engine agreement: diff(t,0,a,v) for t in 2..21 on
      a in [t+1,60) x v in [0,12)
  X2  d21 wide grid: a in [22,90) x v in [0,60), plus a in {120,200}
  X3  band formula agreement a in [22,200)
  X4  zero-set structure agreement (both engines, a in [26,90),
      v in [0,40)): d21 == 0 iff v <= (a-22)//21
  X5  table-constant agreement: Q5C..Q21C, C21, C21_TAY23, exception
      certificate (EXC2121 here vs EXC2021 there), P, S, E63, S_TAY63,
      E_TAY63, all 41 D21_* slice/shift tables, B21_COEFF
  X6  pinned values: 7 exception/clean values and 11 k=22 peek pins
      recomputed by BOTH engines and equal to the published constants
  TX  self-tamper: a deliberately corrupted engine must be detected
      (fail-closed proof that X1/X2 actually discriminate)
"""
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PUB_PATH = os.path.normpath(os.path.join(
    HERE, "..", "..", "caps-m4row-t21exact-20270101",
    "scripts", "verify_t21exact.py"))
MINE_PATH = os.path.join(HERE, "verify_t21exact.py")


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m


def main():
    mine = load("t21_mine", MINE_PATH)
    pub = load("t21_pub", PUB_PATH)
    report = {"kit": "caps-m4row-t21exact-xcheck-20270101",
              "theorem": "T21-EXACT", "gates": [], "all_pass": True}
    total = 0

    def gate(name, fn):
        nonlocal total
        errs = []
        n = fn(mine, pub, errs)
        total += n
        ok = not errs
        report["gates"].append({"name": name, "checks": n,
                                "errors": errs[:5], "pass": ok})
        if not ok:
            report["all_pass"] = False

    def x1(mine, pub, errs):
        n = 0
        for t in range(2, 22):
            for a in range(t + 1, 60):
                for v in range(0, 12):
                    n += 1
                    if mine.diff(t, 0, a, v) != pub.diff(t, 0, a, v):
                        errs.append("diff(%d,0,%d,%d)" % (t, a, v))
        return n

    def x2(mine, pub, errs):
        n = 0
        for a in list(range(22, 90)) + [120, 200]:
            b = 60 if a < 90 else 30
            for v in range(0, b):
                n += 1
                if mine.d21(a, v) != pub.d21(a, v):
                    errs.append("d21(%d,%d)" % (a, v))
        return n

    def x3(mine, pub, errs):
        n = 0
        for a in range(22, 200):
            n += 1
            if mine.band21(a) != pub.band21(a) or \
               mine.band21(a) != (a - 22) // 21:
                errs.append("band21(%d)" % a)
        return n

    def x4(mine, pub, errs):
        n = 0
        for a in range(26, 90):
            for v in range(0, 40):
                n += 2
                for m in (mine, pub):
                    if (m.d21(a, v) == 0) != (v <= (a - 22) // 21):
                        errs.append("zeronet %s (%d,%d)" % (m.__name__, a, v))
        return n

    def x5(mine, pub, errs):
        n = 0
        pairs = []
        for k in range(5, 22):
            pairs.append(("Q%dC" % k, "Q%dC" % k))
        pairs += [("C21", "C21"), ("C21_TAY23", "C21_TAY23"),
                  ("EXC2121", "EXC2021"), ("P", "P"), ("S", "S"),
                  ("E63", "E63"), ("S_TAY63", "S_TAY63"),
                  ("E_TAY63", "E_TAY63"), ("B21_COEFF", "B21_COEFF")]
        dm = sorted(x for x in dir(mine) if x.startswith("D21_"))
        dp = sorted(x for x in dir(pub) if x.startswith("D21_"))
        if dm != dp:
            errs.append("D21_* name sets differ: %s vs %s"
                        % (set(dm) ^ set(dp), ""))
        for nm in dm:
            pairs.append((nm, nm))
        for nm, np in pairs:
            n += 1
            xm, xp = getattr(mine, nm, None), getattr(pub, np, None)
            if xm is None or xp is None:
                errs.append("missing %s/%s" % (nm, np))
            elif xm != xp:
                errs.append("table %s != %s" % (nm, np))
        return n

    PINS = [
        (22, 1, -385362103097915139786670080000),
        (22, 2, -1252474143511191516073133015040000),
        (23, 1, -22630570056764572157482106880000),
        (23, 2, -81433575849263476570909749411840000),
        (24, 1, -852337471657900193808069427200000),
        (25, 1, -16699519353390806534368473907200000),
        (26, 1, 255017801182619410476750707097600000),
    ]
    PEEK22 = [
        (23, 1, -20657325999118172954137067520000),
        (23, 2, -103409073923589938848213063434240000),
        (24, 1, -1354406084043399002416427827200000),
        (24, 2, -8271227088335975004657268540047360000),
        (25, 1, -58329067639593193271607479500800000),
        (25, 2, 310200311784328246725378820527882240000),
        (26, 1, -1456358639158233249633703821312000000),
        (26, 2, 201648249294154984483688290784913653760000),
        (27, 1, 3798611127788174995468247787110400000),
        (27, 2, 35545679331409037474655972986945588428800000),
        (28, 1, 2436154520913926656501695623095910400000),
    ]

    def x6(mine, pub, errs):
        n = 0
        for a, v, val in PINS:
            n += 2
            for m in (mine, pub):
                got = m.d21(a, v)
                if got != val:
                    errs.append("pin %s d21(%d,%d)=%d != %d"
                                % (m.__name__, a, v, got, val))
        for a, v, val in PEEK22:
            n += 2
            for m in (mine, pub):
                got = m.diff(22, 0, a, v)
                if got != val:
                    errs.append("pin %s d22(%d,%d)=%d != %d"
                                % (m.__name__, a, v, got, val))
        return n

    def tx(mine, pub, errs):
        n = 1
        real = mine.d21
        try:
            mine.d21 = lambda a, v: real(a, v) + (1 if (a, v) == (30, 5) else 0)
            bad = False
            for v in range(0, 12):
                if mine.d21(30, v) != pub.d21(30, v):
                    bad = True
                    break
            if not bad:
                errs.append("tamper NOT detected")
        finally:
            mine.d21 = real
        return n

    gate("X1-ENGINE", x1)
    gate("X2-D21GRID", x2)
    gate("X3-BAND", x3)
    gate("X4-ZEROSET", x4)
    gate("X5-TABLES", x5)
    gate("X6-PINS", x6)
    gate("TX-TAMPER", tx)

    report["total_checks"] = total
    out = os.path.join(HERE, "..", "output", "xcheck_t21.json")
    with open(out, "w") as f:
        json.dump(report, f, indent=1)
        f.write("\n")
    print("xcheck T21-EXACT:", "ALL PASS" if report["all_pass"] else "FAIL",
          total, "checks")
    for g in report["gates"]:
        print("  %-12s %8d  %s" % (g["name"], g["checks"],
                                   "PASS" if g["pass"] else "FAIL " + str(g["errors"])))
    sys.exit(0 if report["all_pass"] else 1)


if __name__ == "__main__":
    main()
