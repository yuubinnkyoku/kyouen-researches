#!/usr/bin/env python3
"""verify_xcheck60m_r6687.py -- verifies the 0850z third-party re-run kit of
the r6687 two-impl 60M battery against the values pinned by the PUBLISHED
kits (not by this session's claims):

  - 0820z host_bin gate kit: research/experiments/n11-r6687-gate60m-hostbin-0820z-20261212 (9f8dca29)
  - 0830z twoimpl60m battery: research/experiments/n11-r6687-twoimpl60m-battery-0830z-20261212

Checks (pure stdlib, deterministic; shares no code with the battery script):
  S1  engine/input sha256 pins (host_bin, third_impl.js, k18.input.csv, r6687.input.csv)
  S2  k18 gate 2/2 @15M == 88,0,15000000,2,2794769 (fleet expectation)
  S3  k18 third prefix == third,k18cal,5,88,88,2,3206199,1825665 and
      ttOverwrites=66792 (published primary-record value)
  S4  r6687 gate 1 pass @30M == 103,0,30000000,0,30000000 (the lane INDET form)
  S5  r6687 gate 4/4 fresh-cold @60M node-exact == 103,0,60000000,1,30861702
      (== both published kits: host_bin 0820z AND jsreplay 0830z)
  S6  r6687 third A/B @60M pair-identical on fields 1-8,10- (wallS excluded),
      result=1, nodes=36948460, clean, ttOverwrites=32754156, memoPower=22
      (== the 0830z kit third raw)
  S7  key/legal echo: 1152922054363713536:32, legal 103 on gate and third
  S8  driver log structure (START, calibration lines, 4 pp lines, third lines,
      XCHECK60M_R6687_ALL_COMPLETE, no ABORT)

Run: python3 scripts/verify_xcheck60m_r6687.py  (defaults to the kit root =
dirname(dirname(__file__))). Exit 0 iff VERIFY_BAD == 0.
"""
import hashlib
import os
import sys

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(KIT, "output")

PINS = {
    "host_bin": "36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb",
    "third_impl.js": "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998",
    "k18.input.csv": "40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629",
    "r6687.input.csv": "082b2bab126871f657188c225a5e85177a0a04b03f7d88bdac5d7c31860ddef6",
}
K18_GATE = "88,0,15000000,2,2794769"
K18_THIRD_PREFIX = "third,k18cal,5,88,88,2,3206199,1825665"
K18_TTOW = "ttOverwrites=66792"
REPRO_30M = "103,0,30000000,0,30000000"
GATE_60M = "103,0,60000000,1,30861702"
THIRD_NODES = "36948460"
THIRD_TTOW = "ttOverwrites=32754156"
THIRD_MEMO = "memoPower=22"
KEY_LO, KEY_HI, LEGAL = "1152922054363713536", "32", "103"

ok = 0
bad = 0
lines = []


def out(s):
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


def replay_fields(path):
    for ln in read(path).splitlines():
        if ln.startswith("replay,"):
            f = ln.split(",")
            if len(f) >= 11:
                return f
    return None


def check(name, cond, detail=""):
    global ok, bad
    if cond:
        ok += 1
        out("OK %s %s" % (name, detail))
    else:
        bad += 1
        out("BAD %s %s" % (name, detail))


def kit_file(fn):
    """Resolve a kit file: input/ subdir first (published kit layout),
    then the kit root (original work-dir layout)."""
    p = os.path.join(KIT, "input", fn)
    if os.path.exists(p):
        return p
    return os.path.join(KIT, fn)


def main():
    # S1 pins
    for fn, pin in PINS.items():
        if fn.endswith(".js"):
            p = os.path.join(KIT, "third", fn)
            if not os.path.exists(p):
                p = os.path.join(KIT, fn)
        else:
            p = kit_file(fn)
        if os.path.exists(p):
            check("S1 pin %s" % fn, sha256(p) == pin, sha256(p)[:16])
        elif fn == "host_bin":
            # mount-only fleet engine: 14.5MB, pinned-but-unpublished per
            # the established convention (see README Provenance); its sha256
            # pin lives in the README and the driver log START line.
            out("NOTE S1 pin host_bin absent from the kit (mount-only, not republished); pin %s" % pin)
        else:
            check("S1 pin %s" % fn, False, "file missing")
    # input target line: target,id,stones,lo,hi,legal,...
    tgt = read(kit_file("r6687.input.csv")).strip()
    f = tgt.split(",")
    check("S7 input target line",
          len(f) >= 6 and f[0] == "target" and f[3] == KEY_LO and f[4] == KEY_HI and f[5] == LEGAL, tgt)
    # S2 k18 gate 2/2
    c1 = replay_fields(os.path.join(OUT, "k18cal.pp1.out"))
    c2 = replay_fields(os.path.join(OUT, "k18cal.pp2.out"))
    v1 = ",".join(c1[3:8]) if c1 else None
    v2 = ",".join(c2[3:8]) if c2 else None
    check("S2 k18 gate pp1", v1 == K18_GATE, str(v1))
    check("S2 k18 gate pp2", v2 == K18_GATE and v2 == v1, str(v2))
    # S3 k18 third
    t = read(os.path.join(OUT, "k18cal.third.txt")).strip()
    check("S3 k18 third prefix", t.startswith(K18_THIRD_PREFIX), t[:44])
    check("S3 k18 third ttOverwrites", K18_TTOW in t, "")
    # S4 30M repro
    r30 = replay_fields(os.path.join(OUT, "r6687.30000000.repro.out"))
    v30 = ",".join(r30[3:8]) if r30 else None
    check("S4 r6687 @30M INDET-form repro", v30 == REPRO_30M, str(v30))
    # S5 gate 4/4 @60M
    vals = []
    for i in (1, 2, 3, 4):
        r = replay_fields(os.path.join(OUT, "r6687.60000000.pp%d.out" % i))
        vals.append(",".join(r[3:8]) if r else None)
        if r:
            check("S7 gate pp%d key/legal echo" % i,
                  r[9] == KEY_LO and r[10] == KEY_HI and r[3] == LEGAL, "")
    check("S5 gate 4/4 @60M node-exact", all(v == GATE_60M for v in vals), str(vals))
    # S6 third A/B @60M
    A = read(os.path.join(OUT, "r6687.third.A.60000000")).strip().split(",")
    B = read(os.path.join(OUT, "r6687.third.B.60000000")).strip().split(",")
    fa = [x for i, x in enumerate(A) if i != 8]
    fb = [x for i, x in enumerate(B) if i != 8]
    check("S6 third A/B pair-identical (fields 1-8,10-)", fa == fb, "")
    check("S6 third result/nodes", A[5] == "1" and A[6] == THIRD_NODES, "%s,%s" % (A[5], A[6]))
    check("S6 third clean", A[11] == "clean", A[11])
    check("S6 third ttOverwrites/memoPower", THIRD_TTOW in A and THIRD_MEMO in A, "")
    check("S7 third key/legal echo",
          A[9] == KEY_LO and A[10] == KEY_HI and A[3] == LEGAL and A[4] == LEGAL, "")
    # S8 log structure
    log = read(os.path.join(OUT, "xcheck60m_r6687.log"))
    check("S8 log START", "XCHECK60M_R6687_START" in log, "")
    check("S8 log START engine prefixes",
          "bin=36542394eb3f7ab0" in log and "third=08ea958ff59c3234" in log, "")
    check("S8 log k18 gate line", "k18 gate pp1=[%s] pp2=[%s]" % (K18_GATE, K18_GATE) in log, "")
    check("S8 log k18 third line", "k18 third=[%s" % K18_THIRD_PREFIX in log, "")
    check("S8 log 30M repro line", "r6687 @30M repro=[%s]" % REPRO_30M in log, "")
    for i in (1, 2, 3, 4):
        check("S8 log pp%d line" % i, "r6687 @60M pp%d=[%s]" % (i, GATE_60M) in log, "")
    check("S8 log third lines", "r6687 third.A done" in log and "r6687 third.B done" in log, "")
    check("S8 log ALL_COMPLETE", "XCHECK60M_R6687_ALL_COMPLETE" in log, "")
    check("S8 log no ABORT", "ABORT" not in log, "")
    out("VERIFY_OK=%d VERIFY_BAD=%d" % (ok, bad))
    sys.stdout.write("\n".join(lines) + "\n")
    sys.exit(0 if bad == 0 else 1)


if __name__ == "__main__":
    main()
