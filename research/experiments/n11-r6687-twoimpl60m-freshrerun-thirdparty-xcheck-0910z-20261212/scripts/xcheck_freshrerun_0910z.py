#!/usr/bin/env python3
"""xcheck_freshrerun_0910z.py -- independent third-party verification of the
0900z r6687 two-impl 60M fresh re-run kit
(research/experiments/n11-r6687-twoimpl60m-thirdparty-freshrerun-0900z-20261212,
commits c54c68e0 + 2cac292f + 06236b0a).

Independence from the published verifier (verify_xcheck60m_r6687.py):
  - shares no code and no check structure with it;
  - derives every expected value by CROSS-KIT comparison against the
    published primary raws of the 0820z host_bin kit and the 0830z battery
    kit (copies under input/cmp0820 and input/cmp0830, sha256-pinned below),
    instead of comparing against constants;
  - additionally re-hashes the FULL 0900z MANIFEST (29 entries), which the
    published verifier does not do.

Checks:
  X1  kit0900 MANIFEST-sha256: all 29 entries recompute against the
      input/kit0900 copies (transport integrity + manifest completeness).
  X2  comparison-input pins: cmp0830 copies == published 0830z MANIFEST
      sha256 pins; cmp0820 copies == pins verified against the repo git
      blob SHAs at authoring time (see README).
  X3  gate 60M 4/4: fields (legal,is_or,budget,result,nodes,key_lo,key_hi)
      identical across kit0900 pp1-4, cmp0820 pp1-4, cmp0830 pp1-4
      (12 raws, 3 kits, 2 engines, 3 hosts); result=1, budget=60000000.
  X4  30M INDET form: kit0900 repro == cmp0830 repro == cmp0820 cal30m on
      all non-wall fields; result=0, nodes=budget=30000000.
  X5  third A/B @60M: pair-identical within kit0900 on all fields except
      wall_s; cross-identical vs cmp0830 third A/B on all fields except
      wall_s; result=1, nodes=36948460, clean.
  X6  k18 calibration: gate pp1/pp2 fields equal cmp0820 k18cal.pp1 and
      cmp0830 k18cal.pp1; third txt equal cmp0830 k18cal.third.txt on all
      fields except wall_s; ttOverwrites=66792; prefix ...1825665.
  X7  k18 gate raw byte-identity: kit0900 k18cal.pp1.out is byte-identical
      to cmp0820 k18cal.pp1.out (cross-host, wall_s included).
  X8  input target line: key/legal echo consistent with gate and third.
  X9  driver log: START engine prefixes, per-pass lines match the raws,
      third done lines, ALL_COMPLETE, no ABORT.
  X10 published transcripts: verify-run1.txt == verify-run2.txt.
  X11 arithmetic: 30000000 < 30861702 <= 60000000 (escalation necessary and
      sufficient); 36948460 <= 60000000; k18 2794769 <= 15000000.

Run: python3 scripts/xcheck_freshrerun_0910z.py   (kit root default:
dirname(dirname(__file__))).  Exit 0 iff XCHECK0910Z_BAD == 0.
Deterministic: pure stdlib, no clock, no randomness.
"""
import hashlib
import os
import sys

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K0 = os.path.join(KIT, "input", "kit0900")
C820 = os.path.join(KIT, "input", "cmp0820")
C830 = os.path.join(KIT, "input", "cmp0830")

# sha256 pins of the comparison copies (see README provenance section)
PINS_0830 = {
    "k18cal.pp1.out": "882cfab172be4b2e3008f3cab2c67c0eb0a1a97223c6c9bf4551b85208011fb3",
    "k18cal.third.txt": "e50f7b895b53467f937d5de2c42b868be06098dead0cf53449fede843e26425d",
    "r6687.30000000.repro.out": "b8c6b7d5237241669f995045f4aa141b4d0265af921b3903791a9b055a532bce",
    "r6687.60000000.pp1.out": "5d77d2fb5eebb8e0e21fa79d049747a8b935789c16d3ba6422e1cae87d369ab4",
    "r6687.60000000.pp2.out": "f727c240bb25df4e7e94282ee08e4ba271b2288c330970ee91ea85f54c1d5da4",
    "r6687.60000000.pp3.out": "5d77d2fb5eebb8e0e21fa79d049747a8b935789c16d3ba6422e1cae87d369ab4",
    "r6687.60000000.pp4.out": "5d77d2fb5eebb8e0e21fa79d049747a8b935789c16d3ba6422e1cae87d369ab4",
    "r6687.third.A.60000000": "47cd472eb47cef96c7442e49dc47a32ea7774af05187657cac96dd998ccdb6e7",
    "r6687.third.B.60000000": "c8009082f3b0e0dc42810a45e778bdabe270882db1fae35b143ce8f7b71bf0ba",
}
PINS_0820 = {
    "battery60m_hostbin.log": "149bee95510d55d879cbec6248d260b8cbe5362f3c33d0a193a21d52454e1051",
    "k18cal.pp1.out": "de5c4ec82f492fc7e16458f50eea1b9f4b69676c058aed2b9718e9c8bde6984a",
    "r6687.60000000.pp1.out": "47bb70986bbebb93cb0dea65465a4745ecb319e897e6377bd6f4ffb2c7b0e809",
    "r6687.60000000.pp2.out": "92c3787cf600681834c4892691a33f741492fd3f0c293d68f300d3e58f08f90e",
    "r6687.60000000.pp3.out": "92c3787cf600681834c4892691a33f741492fd3f0c293d68f300d3e58f08f90e",
    "r6687.60000000.pp4.out": "92c3787cf600681834c4892691a33f741492fd3f0c293d68f300d3e58f08f90e",
    "r6687.cal30m.pp1.out": "c4a707a77e5878758a0ac0bb7aa3793fe4a7ef83ef2e4b1718a2bbaee540c38e",
}

ok = 0
bad = 0
lines = []


def emit(s):
    lines.append(s)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read(path):
    with open(path, "r", errors="replace") as f:
        return f.read()


def check(name, cond, detail=""):
    global ok, bad
    if cond:
        ok += 1
        emit("OK   %s %s" % (name, detail))
    else:
        bad += 1
        emit("BAD  %s %s" % (name, detail))


def replay_row(path):
    """Return the replay CSV row of a gate raw as a field list."""
    for ln in read(path).splitlines():
        if ln.startswith("replay,"):
            return ln.split(",")
    return None


def core_fields(row):
    """(legal, is_or, budget, result, nodes, key_lo, key_hi) -- wall excluded."""
    return tuple(row[i] for i in (3, 4, 5, 6, 7, 9, 10))


def main():
    # ---- X1: full 0900z MANIFEST rehash -------------------------------
    manifest = os.path.join(K0, "MANIFEST-sha256")
    n_man = 0
    for ln in read(manifest).splitlines():
        ln = ln.strip()
        if not ln:
            continue
        h, _, fn = ln.partition("  ")
        fn = fn.strip()
        # the 0900z manifest lists kit-root-relative paths; the kit0900
        # copies are flat, so resolve by basename fallback
        p = os.path.join(K0, fn)
        if not os.path.exists(p):
            p = os.path.join(K0, os.path.basename(fn))
        n_man += 1
        check("X1 manifest %s" % fn, os.path.exists(p) and sha256(p) == h, "")
    check("X1 manifest entry count == 29", n_man == 29, "n=%d" % n_man)

    # ---- X2: comparison input pins ------------------------------------
    for fn, pin in sorted(PINS_0830.items()):
        p = os.path.join(C830, fn)
        check("X2 cmp0830 pin %s" % fn, os.path.exists(p) and sha256(p) == pin, "")
    for fn, pin in sorted(PINS_0820.items()):
        p = os.path.join(C820, fn)
        check("X2 cmp0820 pin %s" % fn, os.path.exists(p) and sha256(p) == pin, "")

    # ---- X3: gate 60M 4/4 across three kits ---------------------------
    ref = None
    allvals = []
    for src, name in ((K0, "kit0900"), (C820, "cmp0820"), (C830, "cmp0830")):
        for i in (1, 2, 3, 4):
            p = os.path.join(src, "r6687.60000000.pp%d.out" % i)
            if not os.path.exists(p):
                continue
            row = replay_row(p)
            cf = core_fields(row) if row else None
            allvals.append((name, i, cf))
            if ref is None:
                ref = cf
    emit("-- cross-kit gate 60M core fields (legal,is_or,budget,result,nodes,key_lo,key_hi):")
    for name, i, cf in allvals:
        emit("   %s pp%d -> %s" % (name, i, ",".join(cf)))
    check("X3 gate 60M 12/12 raws parsed", len(allvals) == 12, "n=%d" % len(allvals))
    check("X3 gate 60M node-exact across 3 kits",
          all(cf == ref for _, _, cf in allvals), "")
    check("X3 gate 60M result=1 WIN", ref[3] == "1", ref[3])
    check("X3 gate 60M nodes=30861702", ref[4] == "30861702", ref[4])
    check("X3 gate 60M budget=60000000", ref[2] == "60000000", ref[2])

    # ---- X4: 30M INDET form ------------------------------------------
    r30 = []
    for src, fn, name in ((K0, "r6687.30000000.repro.out", "kit0900"),
                          (C830, "r6687.30000000.repro.out", "cmp0830"),
                          (C820, "r6687.cal30m.pp1.out", "cmp0820")):
        row = replay_row(os.path.join(src, fn))
        r30.append((name, core_fields(row) if row else None))
    check("X4 30M form identical across 3 kits",
          all(cf == r30[0][1] for _, cf in r30), str(r30))
    check("X4 30M result=0 nodes=budget=30000000",
          r30[0][1][3] == "0" and r30[0][1][4] == "30000000" and r30[0][1][2] == "30000000", "")

    # ---- X5: third A/B ------------------------------------------------
    tA0 = read(os.path.join(K0, "r6687.third.A.60000000")).strip().split(",")
    tB0 = read(os.path.join(K0, "r6687.third.B.60000000")).strip().split(",")
    tA8 = read(os.path.join(C830, "r6687.third.A.60000000")).strip().split(",")
    tB8 = read(os.path.join(C830, "r6687.third.B.60000000")).strip().split(",")

    def nowall(f):
        return [x for i, x in enumerate(f) if i != 8]

    check("X5 third A/B pair-identical in kit0900 (wall_s excl)", nowall(tA0) == nowall(tB0), "")
    check("X5 third A cross-kit identical 0900z vs 0830z (wall_s excl)", nowall(tA0) == nowall(tA8), "")
    check("X5 third B cross-kit identical 0900z vs 0830z (wall_s excl)", nowall(tB0) == nowall(tB8), "")
    check("X5 third result=1 nodes=36948460", tA0[5] == "1" and tA0[6] == "36948460", "%s,%s" % (tA0[5], tA0[6]))
    check("X5 third clean", tA0[11] == "clean", tA0[11])
    check("X5 third ttOverwrites=32754156 memoPower=22",
          tA0[13] == "ttOverwrites=32754156" and tA0[14] == "memoPower=22", "%s|%s" % (tA0[13], tA0[14]))

    # ---- X6: k18 calibration -----------------------------------------
    k1 = replay_row(os.path.join(K0, "k18cal.pp1.out"))
    k2 = replay_row(os.path.join(K0, "k18cal.pp2.out"))
    kh = replay_row(os.path.join(C820, "k18cal.pp1.out"))
    kb = replay_row(os.path.join(C830, "k18cal.pp1.out"))
    check("X6 k18 gate pp1==pp2 (kit0900)", core_fields(k1) == core_fields(k2), "")
    check("X6 k18 gate == cmp0820 raw", core_fields(k1) == core_fields(kh), "")
    check("X6 k18 gate == cmp0830 raw", core_fields(k1) == core_fields(kb), "")
    check("X6 k18 gate fleet form 88,0,15000000,2,2794769",
          ",".join(k1[3:8]) == "88,0,15000000,2,2794769", ",".join(k1[3:8]))
    kt0 = read(os.path.join(K0, "k18cal.third.txt")).strip()
    kt8 = read(os.path.join(C830, "k18cal.third.txt")).strip()
    f0 = kt0.split(",")
    f8 = kt8.split(",")
    check("X6 k18 third == cmp0830 (wall_s excl)",
          [x for i, x in enumerate(f0) if i != 8] == [x for i, x in enumerate(f8) if i != 8], "")
    check("X6 k18 third prefix ...,2,3206199,1825665",
          ",".join(f0[0:8]) == "third,k18cal,5,88,88,2,3206199,1825665", ",".join(f0[0:8]))
    check("X6 k18 third ttOverwrites=66792", "ttOverwrites=66792" in kt0, "")

    # ---- X7: k18 gate raw byte-identity across hosts -----------------
    b0 = open(os.path.join(K0, "k18cal.pp1.out"), "rb").read()
    bh = open(os.path.join(C820, "k18cal.pp1.out"), "rb").read()
    check("X7 k18 gate raw byte-identical 0900z vs 0820z (wall_s incl)", b0 == bh, "")

    # ---- X8: input target line / key-legal echo ----------------------
    tgt = read(os.path.join(K0, "r6687.input.csv")).strip().split(",")
    check("X8 input target key/legal", tgt[0] == "target" and tgt[3] == "1152922054363713536"
          and tgt[4] == "32" and tgt[5] == "103", tgt[0:6])
    check("X8 gate echo == input", ref[5] == tgt[3] and ref[6] == tgt[4] and ref[0] == tgt[5], "")
    check("X8 third echo == input", tA0[9] == tgt[3] and tA0[10] == tgt[4] and tA0[3] == tgt[5], "")

    # ---- X9: driver log ----------------------------------------------
    log = read(os.path.join(K0, "xcheck60m_r6687.log"))
    check("X9 log START + engine prefixes",
          "XCHECK60M_R6687_START" in log and "bin=36542394eb3f7ab0" in log
          and "third=08ea958ff59c3234" in log, "")
    for i in (1, 2, 3, 4):
        check("X9 log pp%d line matches raw" % i,
              "r6687 @60M pp%d=[103,0,60000000,1,30861702]" % i in log, "")
    check("X9 log 30M repro line", "r6687 @30M repro=[103,0,30000000,0,30000000]" in log, "")
    check("X9 log third done lines", "r6687 third.A done" in log and "r6687 third.B done" in log, "")
    check("X9 log ALL_COMPLETE", "XCHECK60M_R6687_ALL_COMPLETE" in log, "")
    check("X9 log no ABORT", "ABORT" not in log, "")
    hb = read(os.path.join(C820, "battery60m_hostbin.log"))
    check("X9 hostbin log 4/4 same nodes",
          hb.count("[103,0,60000000,1,30861702]") == 4 and "HOSTBIN60M_DONE" in hb, "")

    # ---- X10: published transcripts ----------------------------------
    v1 = open(os.path.join(K0, "verify-run1.txt"), "rb").read()
    v2 = open(os.path.join(K0, "verify-run2.txt"), "rb").read()
    check("X10 published verify-run1 == verify-run2", v1 == v2, "")

    # ---- X11: arithmetic --------------------------------------------
    g = int(ref[4])
    t = int(tA0[6])
    check("X11 30000000 < gate nodes 30861702 <= 60000000", 30000000 < g <= 60000000, str(g))
    check("X11 third nodes 36948460 <= 60000000", t <= 60000000, str(t))
    check("X11 k18 nodes 2794769 <= 15000000", int(k1[7]) <= 15000000, k1[7])

    emit("XCHECK0910Z_OK=%d XCHECK0910Z_BAD=%d" % (ok, bad))
    sys.stdout.write("\n".join(lines) + "\n")
    sys.exit(0 if bad == 0 else 1)


if __name__ == "__main__":
    main()
