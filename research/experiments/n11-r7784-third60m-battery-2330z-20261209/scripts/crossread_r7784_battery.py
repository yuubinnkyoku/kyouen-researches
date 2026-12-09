#!/usr/bin/env python3
"""Cross-read checker for the r7784 third-60M battery kit (2330z, 2026-12-09).

Fresh checker written by the 2330z repo-side session. Shares no code with
the battery script (third60m.sh), the mount session, or the 2205z
third-party verifier (verify_third60m_r7784.py). Pure stdlib, deterministic
by construction (no clocks, no randomness, no absolute paths in output).

What it binds, entirely from kit-staged bytes plus the repo checkout:
  S0  this kit's MANIFEST-sha256 pins (verify/* excluded: post-run pins)
  S1  the pre-registration blob (git blob SHA-1 dd9668f2...) and its
      parsed baseline pins / expected forms
  S2  the staged lane baseline records vs the pre-registered pins
  S3  the staged battery raw records vs the pre-registered decisive form
  S4  the engine pin (fleet pin 08ea958f...)
  S5  node monotonicity and quads constancy across all four runs
  S6  the published 2205z third-party verify kit (repo checkout):
      its manifest, its byte-identical runs, and value-level agreement
      with the raw records staged here
  S7  the knowledge-mount claim file
  S8  the battery script's pinned invocation shape

Usage:
  python3 scripts/crossread_r7784_battery.py [--repo-root DIR]
    --repo-root defaults to <kit>/../../.. (a normal repo checkout).
"""
import argparse
import hashlib
import os
import re
import sys

PREREG_BLOB_SHA1 = "dd9668f21eadd2c0eac3c703ca55f2a508b4169e"
PREREG_SHA256 = "7707c5920ef505a0bdc3f10097b8461dea78caad28fa90259585839357dfdcbe"
FLEET_ENGINE_PIN = "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998"
THIRDPARTY_KIT = "n11-r7784-third60m-battery-thirdparty-verify-2205z-20261209"
THIRDPARTY_RUN_SHA256 = "23de5d1d9ade1280a93dd366b045cd4c3c3697905c0b2610aefd30806c183ddc"
GATE_VERDICT = "1"
GATE_NODES = "26104448"
GATE_CAP = "30000000"
KEY = "1731774794212376576"
LEGAL = "97"
BATTERY_CAP = "60000000"
DECISIVE_NODES = "31079135"
WALL_A = "88.08"
WALL_B = "86.86"
QUADS = "95670"

OK = 0
BAD = 0


def ok(msg):
    global OK
    OK += 1
    print("OK " + msg)


def bad(msg):
    global BAD
    BAD += 1
    print("BAD " + msg)


def check(cond, msg):
    if cond:
        ok(msg)
    else:
        bad(msg)


def sha256_file(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def git_blob_sha1(path):
    with open(path, "rb") as f:
        data = f.read()
    return hashlib.sha1(b"blob %d\x00" % len(data) + data).hexdigest()


def read_text(path):
    with open(path, "rb") as f:
        return f.read().decode("utf-8")


def parse_third_line(line):
    return line.strip().split(",")


def fields_pair_identical(fa, fb):
    """fields 1-8,10- (1-indexed): everything except field 9 (wall)."""
    for i in range(len(fa)):
        if i == 8:  # 0-indexed field 9
            continue
        if fa[i] != fb[i]:
            return False
    return len(fa) == len(fb)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo-root", default=None)
    ap.add_argument("--kit", default=None)
    args = ap.parse_args()
    kit = os.path.abspath(args.kit or os.path.join(os.path.dirname(__file__), ".."))
    repo_root = os.path.abspath(args.repo_root or os.path.join(kit, "..", "..", ".."))

    # ---------- S0: this kit's MANIFEST ----------
    man_path = os.path.join(kit, "MANIFEST-sha256")
    if os.path.isfile(man_path):
        entries = []
        for ln in read_text(man_path).splitlines():
            ln = ln.strip()
            if not ln or ln.startswith("#"):
                continue
            m = re.match(r"^([0-9a-f]{64})\s\s(.+)$", ln)
            if m:
                entries.append((m.group(1), m.group(2)))
        pinned = [e for e in entries if not e[1].startswith("verify/")]
        mism = [p for h, p in pinned if not os.path.isfile(os.path.join(kit, p)) or sha256_file(os.path.join(kit, p)) != h]
        check(entries and not mism,
              "S0.1 manifest pins re-hashed: %d/%d non-verify entries MATCH (verify/* post-run pins excluded: %d)"
              % (len(pinned) - len(mism), len(pinned), len(entries) - len(pinned)))
    else:
        bad("S0.1 MANIFEST-sha256 absent")

    # ---------- S1: prereg staging ----------
    prereg = os.path.join(kit, "input", "prereg-71cf1999.md")
    check(os.path.isfile(prereg), "S1.0 prereg staging present")
    blob = git_blob_sha1(prereg)
    check(blob == PREREG_BLOB_SHA1, "S1.1 prereg git-blob sha1 %s == pin %s" % (blob[:16], PREREG_BLOB_SHA1[:16]))
    ptext = read_text(prereg)
    pins = re.findall(r"- ([A-Za-z0-9_.\-]+) ([0-9a-f]{64})", ptext)
    check(len(pins) == 6, "S1.2 prereg baseline pins parsed: %d (expect 6)" % len(pins))
    pinmap = dict(pins)
    m = re.search(r"r7784\.done `([0-9] [0-9]+ [0-9]+)`", ptext)
    check(bool(m) and m.group(1) == "%s %s %s" % (GATE_VERDICT, GATE_NODES, GATE_CAP),
          "S1.3 prereg gate form parsed: verdict=%s nodes=%s cap=%s" % (GATE_VERDICT, GATE_NODES, GATE_CAP))
    m = re.search(r"r7784\.third\.done\s*\n\s*records `([0-9] [0-9]+ [0-9]+ indef)`", ptext) or \
        re.search(r"`(0 30000001 30000000 indef)`", ptext)
    check(bool(m), "S1.4 prereg third-indef form parsed: 0 30000001 30000000 indef")
    m = re.search(r"key ([0-9]+):0, legal ([0-9]+)", ptext)
    check(bool(m) and m.group(1) == KEY and m.group(2) == LEGAL,
          "S1.5 prereg key/legal parsed: %s:%s" % (KEY, LEGAL))
    check("cap=60000000" in ptext, "S1.6 prereg battery cap parsed: %s" % BATTERY_CAP)
    check(FLEET_ENGINE_PIN in ptext, "S1.7 prereg fleet engine pin parsed: %s" % FLEET_ENGINE_PIN[:16])
    check("BEFORE the battery launch" in ptext or "pushed BEFORE launch" in ptext,
          "S1.8 prereg is a before-launch pre-registration")

    # ---------- S2: staged lane baselines ----------
    lb = os.path.join(kit, "input", "lane-baseline")
    for idx, fname in enumerate(["r7784.done", "r7784.third.done",
                                  "r7784.third.A.15000000", "r7784.third.A.30000000"], start=1):
        p = os.path.join(lb, fname)
        h = sha256_file(p) if os.path.isfile(p) else None
        check(h is not None and h == pinmap.get(fname),
              "S2.%d lane-baseline %s sha256 == prereg pin" % (idx, fname))
    gate = read_text(os.path.join(lb, "r7784.done")).strip()
    check(gate == "%s %s %s" % (GATE_VERDICT, GATE_NODES, GATE_CAP),
          "S2.5 staged r7784.done '%s' == prereg gate form" % gate)
    td = read_text(os.path.join(lb, "r7784.third.done")).strip()
    check(td == "0 30000001 30000000 indef",
          "S2.6 staged r7784.third.done '%s' == prereg third-indef form" % td)
    a15 = parse_third_line(read_text(os.path.join(lb, "r7784.third.A.15000000")))
    check(a15[5] == "0" and a15[6] == "15000001" and a15[11] == "runlimit:cap",
          "S2.7 staged third A 15M runlimit form: f6=0 f7=15000001 f12=runlimit:cap")
    a30 = parse_third_line(read_text(os.path.join(lb, "r7784.third.A.30000000")))
    check(a30[5] == "0" and a30[6] == "30000001" and a30[11] == "runlimit:cap",
          "S2.8 staged third A 30M runlimit form: f6=0 f7=30000001 f12=runlimit:cap")
    check(not os.path.exists(os.path.join(lb, "r7784.third.B.15000000")) and
          not os.path.exists(os.path.join(lb, "r7784.third.B.30000000")),
          "S2.9 no lane-side B staged (B skipped per protocol on deterministic runlimit)")

    # ---------- S3: battery raws ----------
    outd = os.path.join(kit, "output")
    a_raw = read_text(os.path.join(outd, "r7784.third.A.60000000"))
    b_raw = read_text(os.path.join(outd, "r7784.third.B.60000000"))
    check(a_raw.count("\n") == 1 and b_raw.count("\n") == 1,
          "S3.1 battery A/B 60M outputs present, single verdict line each")
    fa = parse_third_line(a_raw)
    fb = parse_third_line(b_raw)
    check(",".join(fa[:5]) == "third,7784,5,97,97", "S3.2 A header fields third,7784,5,%s,%s" % (LEGAL, LEGAL))
    check(fa[9] == KEY and fa[10] == "0", "S3.3 A key/hi %s:0" % KEY)
    check(",".join(fb[:5]) == "third,7784,5,97,97", "S3.4 B header fields third,7784,5,%s,%s" % (LEGAL, LEGAL))
    check(fb[9] == KEY and fb[10] == "0", "S3.5 B key/hi %s:0" % KEY)
    check(fa[5] == GATE_VERDICT, "S3.6 A field6 %s == gate verdict %s" % (fa[5], GATE_VERDICT))
    check(fa[6] == DECISIVE_NODES and int(fa[6]) <= int(BATTERY_CAP),
          "S3.7 A nodes %s <= cap %s" % (fa[6], BATTERY_CAP))
    check(fa[11] == "clean", "S3.8 A field12 clean")
    check(fb[5] == GATE_VERDICT, "S3.9 B field6 %s == gate verdict %s" % (fb[5], GATE_VERDICT))
    check(fb[6] == DECISIVE_NODES and int(fb[6]) <= int(BATTERY_CAP),
          "S3.10 B nodes %s <= cap %s" % (fb[6], BATTERY_CAP))
    check(fb[11] == "clean", "S3.11 B field12 clean")
    check(not (fa[5] == "0" and fa[6] == "60000001"),
          "S3.12 decisive form, not the indef form")
    check(fields_pair_identical(fa, fb), "S3.13 A/B pair-identical on fields 1-8,10- (wall excluded)")
    check(fa[8] != fb[8] and fa[8] == WALL_A and fb[8] == WALL_B,
          "S3.14 A/B wall differs (%s vs %s) as independent runs" % (fa[8], fb[8]))
    for side in ["A", "B"]:
        err = read_text(os.path.join(outd, "r7784.third.%s.60000000.err" % side))
        lines = [l for l in err.splitlines() if l.strip()]
        check(all(("UNDICI" in l or "trace-warnings" in l) for l in lines),
              "S3.1%d %s.err benign (UNDICI experimental-warning only)" % (5 if side == "A" else 6, side))
    blog = read_text(os.path.join(outd, "third60m.log"))
    check("THIRD60M_START" in blog and FLEET_ENGINE_PIN[:16] in blog,
          "S3.17 log THIRD60M_START engine pin %s" % FLEET_ENGINE_PIN[:16])
    check(a_raw.strip() in blog, "S3.18 log A done line == raw A fields 1-12")
    check(b_raw.strip() in blog, "S3.19 log B done line == raw B fields 1-12")
    check("PAIR_VERDICT identical" in blog, "S3.20 log PAIR_VERDICT identical")
    check("THIRD60M_ALL_COMPLETE" in blog, "S3.21 log THIRD60M_ALL_COMPLETE")

    # ---------- S4: engine pin ----------
    eng = os.path.join(kit, "third", "third_impl.js")
    h = sha256_file(eng)
    check(h == FLEET_ENGINE_PIN and FLEET_ENGINE_PIN == pinmap.get("third_impl.js", FLEET_ENGINE_PIN),
          "S4.1 kit engine sha256 == prereg fleet pin %s" % FLEET_ENGINE_PIN[:16])

    # ---------- S5: monotonicity + quads ----------
    n15, n30, n60 = int(a15[6]), int(a30[6]), int(fa[6])
    check(n15 < n30 < n60,
          "S5.1 node monotonicity %d < %d < %d (> 30M cap, explains the runlimit)" % (n15, n30, n60))
    quads = set()
    for fields in [a15, a30, fa, fb]:
        q = [f for f in fields if f.startswith("quads=")]
        quads.add(q[0] if q else "quads=?")
    check(quads == {"quads=%s" % QUADS},
          "S5.2 quads constant across all four runs (quads=%s)" % QUADS)

    # ---------- S6: third-party verify kit cross-read ----------
    tp = os.path.join(repo_root, "research", "experiments", THIRDPARTY_KIT)
    if not os.path.isdir(tp):
        bad("S6.1 third-party kit dir present at repo root")
        for i in range(2, 13):
            bad("S6.%d skipped (kit absent)" % i)
    else:
        ok("S6.1 third-party kit dir present at repo root")
        tpman = os.path.join(tp, "MANIFEST-sha256")
        tp_entries = []
        for ln in read_text(tpman).splitlines():
            m = re.match(r"^([0-9a-f]{64})\s\s(.+)$", ln.strip())
            if m:
                tp_entries.append((m.group(1), m.group(2)))
        tp_mism = [p for h, p in tp_entries
                   if not os.path.isfile(os.path.join(tp, p)) or sha256_file(os.path.join(tp, p)) != h]
        check(len(tp_entries) == 6 and not tp_mism,
              "S6.2 third-party MANIFEST re-hashed: %d/%d MATCH" % (len(tp_entries) - len(tp_mism), len(tp_entries)))
        r1 = os.path.join(tp, "output", "run1.txt")
        r2 = os.path.join(tp, "output", "run2.txt")
        h1, h2 = sha256_file(r1), sha256_file(r2)
        check(h1 == h2 == THIRDPARTY_RUN_SHA256,
              "S6.3 third-party run1 == run2 byte-identical (sha256 %s...)" % THIRDPARTY_RUN_SHA256[:16])
        tp_pre = os.path.join(tp, "input", "prereg-71cf1999.md")
        check(sha256_file(tp_pre) == sha256_file(prereg) == PREREG_SHA256,
              "S6.4 third-party prereg staging == this kit's prereg staging (byte-exact)")
        t1 = read_text(r1)
        check("SUMMARY THIRD60M_R7784_VERIFY_OK=56 BAD=0" in t1,
              "S6.5 transcript SUMMARY THIRD60M_R7784_VERIFY_OK=56 BAD=0")
        check("prereg git-blob sha1 %s == pin %s" % (PREREG_BLOB_SHA1[:16], PREREG_BLOB_SHA1[:16]) in t1,
              "S6.6 transcript prereg blob pin == this kit's prereg blob sha1")
        check(("A field6 %s == gate verdict %s" % (GATE_VERDICT, GATE_VERDICT)) in t1 and
              ("B field6 %s == gate verdict %s" % (GATE_VERDICT, GATE_VERDICT)) in t1,
              "S6.7 transcript field6 citations == staged raws field6")
        check(("A nodes %s <= cap" % DECISIVE_NODES) in t1 and DECISIVE_NODES in t1,
              "S6.8 transcript nodes citations == staged raws nodes (%s)" % DECISIVE_NODES)
        check(("A %s vs B %s" % (WALL_A, WALL_B)) in t1,
              "S6.9 transcript wall citations == staged raws walls (%s / %s)" % (WALL_A, WALL_B))
        check(("quads=%s" % QUADS) in t1, "S6.10 transcript quads citation == staged raws quads")
        check(("'%s %s %s'" % (GATE_VERDICT, GATE_NODES, GATE_CAP)) in t1,
              "S6.11 transcript gate form citation == staged r7784.done")
        check("'0 30000001 30000000 indef'" in t1,
              "S6.12 transcript third-done citation == staged r7784.third.done")

    # ---------- S7: claim file ----------
    claim = read_text(os.path.join(kit, "claim", "_claim-r7784-third60m-20261209.md"))
    check("research/log/2026-12-09-n11-r7784-third60m-prereg-2140z.md" in claim,
          "S7.1 claim names the pre-registration log path")
    check("_n11-r7784-third60m-battery-20261209/" in claim,
          "S7.2 claim names the battery dir on the knowledge mount")
    check("Verdicts NOT consumed" in claim and "adoption-pending" in claim,
          "S7.3 claim states verdicts not consumed / adoption-pending")

    # ---------- S8: battery script shape ----------
    sh = read_text(os.path.join(kit, "scripts", "third60m.sh"))
    check("CAP=60000000" in sh and "run_row 7784 1731774794212376576 0 97" in sh,
          "S8.1 third60m.sh pins CAP=60000000 and run_row 7784 %s 0 97" % KEY)
    check("nice -n 19" in sh, "S8.2 third60m.sh nice -n 19 present")
    check('grep -aq "^third," "$out"' in sh and "SKIP (done)" in sh,
          "S8.3 third60m.sh resume-safe per-side skip logic present")
    check("for side in A B" in sh, "S8.4 third60m.sh sequential A then B")

    print("SUMMARY CROSSREAD_R7784_OK=%d BAD=%d" % (OK, BAD))
    sys.exit(0 if BAD == 0 else 1)


if __name__ == "__main__":
    main()
