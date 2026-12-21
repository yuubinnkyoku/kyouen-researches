#!/usr/bin/env python3
"""Cross-read pre-registration for the class-11426 lane closeout (0200z edition).

Authored and published BEFORE the expected b3532c44 sandbox-side completion
kit arrives (~02:00-02:30Z), so that the cross-read criteria of that kit are
fixed in advance (script-first preregistration, the repo's standing convention).

What this script checks on the CURRENT (stalled) synced-root lane state:

  S0  staged input pins re-verified (freeze manifest, dup-partner
      predictions, 9001 lane raws, pinned closeout verifier)
  S1  lane discovery (synced knowledge root, alt-path control via --lane)
  S2  frozen-scope immutability: all 311 pinned files of the 2150z freeze
      manifest (commit 0d38eafc) re-hashed byte-exact
  S3  virtual frozen-rows log reconstruction (4648 B, sha256 5a4f6365...)
  S4  stall markers: latest artifact r7805 pp1 @21:31:10Z, no pp2+, no
      r7806+, no DONE marker, log last line == START r7805
  S5  obligation spot checks on the frozen rows (r7783/r7785/r7786/r7788
      node-exact vs the pinned predictions; r7784 two-impl-open form;
      r7819 pending)
  S6  cross-consistency: the pair-B expectation equals r7721's published
      9001 raws (gate and third)
  S7  this host's reproduction of the pinned closeout verifier mid-lane
      baseline (verify_closeout_ranks35.sh 11426, sha256 c083eeb6...,
      output 8ac79588...) if the run files are staged next to this script

Pure stdlib. Deterministic on a fixed lane state (same host, same state ->
byte-identical output). No verdicts are consumed anywhere; all rows remain
adoption-pending scratch and WIN/LOSS adjudication is chain-owner only.
"""
import argparse
import hashlib
import os
import re
import sys

OK = 0
BAD = 0


def pass_(name):
    global OK
    OK += 1
    print("PASS %s" % name)


def fail(name, detail):
    global BAD
    BAD += 1
    print("FAIL %s :: %s" % (name, detail))


def chk(name, expect, got):
    if expect == got:
        pass_(name)
    else:
        fail(name, "expected [%s] got [%s]" % (expect, got))


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    global OK, BAD
    ap = argparse.ArgumentParser()
    ap.add_argument("--lane", default="/home/user/knowledge/kyouen-research/_n11-187th-class11426-lane")
    ap.add_argument("--input", default=None, help="dir with the staged pin inputs (default: <script dir>/../input)")
    ap.add_argument("--verifier-runs", default=None, help="dir with verifier-midlane-run{1,2}.txt (default: <script dir>/../output)")
    args = ap.parse_args()
    here = os.path.dirname(os.path.abspath(__file__))
    ind = args.input or os.path.join(here, "..", "input")
    vd = args.verifier_runs or os.path.join(here, "..", "output")

    print("== S0 staged input pins")
    pins = {
        "freeze-manifest-11426.csv": "ca0ee60afba9ec373d15e285db7356bf66556f567212b7ec4e395a977837bdb3",
        "dup-partner-predictions-11426.txt": "49ea3c1f030621ac479daaf917cea894761d75e2066f4cb709eb238517fb4585",
        "results-gate-9001.csv": "4fc97acb0a730eb87ba73fc3433df4f87fdd745921f7f0aaac684b2a1d397614",
        "raw-done-9001.txt": "021edbebf32e80ec4060727037e3a62326139de97b1feedf84916e548681069d",
    }
    for name, pin in sorted(pins.items()):
        p = os.path.join(ind, name)
        if os.path.isfile(p):
            chk("S0.pin.%s" % name, pin, sha256_file(p))
        else:
            fail("S0.pin.%s" % name, "file absent")
    vpath = os.path.join(here, "verify_closeout_ranks35.sh")
    if not os.path.isfile(vpath):
        vpath = os.path.join(here, "..", "scripts", "verify_closeout_ranks35.sh")
    if os.path.isfile(vpath):
        chk("S0.pin.verify_closeout_ranks35.sh",
            "c083eeb69f49633b28dc017ea03edc98ae521fc0d4130920c9e0179bbfd24cff",
            sha256_file(vpath))
    else:
        fail("S0.pin.verify_closeout_ranks35.sh", "verifier script absent")

    print("== S1 lane discovery")
    lane = os.path.abspath(args.lane)
    out = os.path.join(lane, "output")
    log = os.path.join(out, "lane11426.log")
    if os.path.isdir(out):
        pass_("S1.lane-output-dir %s" % lane)
    else:
        fail("S1.lane-output-dir", "no output dir under %s" % lane)

    print("== S2 frozen-scope immutability (2150z freeze manifest, 311 files)")
    manifest = os.path.join(ind, "freeze-manifest-11426.csv")
    entries = []
    with open(manifest, "r", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line or line.startswith("#"):
                continue
            rel, size, pin = line.split(",")
            entries.append((rel, int(size), pin))
    files = [e for e in entries if e[0] != "lane11426.log.frozenrows"]
    virt = [e for e in entries if e[0] == "lane11426.log.frozenrows"]
    chk("S2.manifest-entry-count", "312", str(len(entries)))
    chk("S2.manifest-file-count", "311", str(len(files)))
    s2ok = 0
    s2bad = 0
    for rel, size, pin in files:
        p = os.path.join(out, rel)
        if not os.path.isfile(p):
            s2bad += 1
            print("FAIL S2.frozen-file.%s :: absent" % rel)
            BAD += 1
            continue
        h = sha256_file(p)
        sz = os.path.getsize(p)
        if h == pin and sz == size:
            s2ok += 1
        else:
            s2bad += 1
            print("FAIL S2.frozen-file.%s :: size/sha mismatch" % rel)
            BAD += 1
    chk("S2.frozen-files-rehashed", "311", str(s2ok))
    chk("S2.frozen-files-bad", "0", str(s2bad))

    print("== S3 virtual frozen-rows log reconstruction")
    frozen_rows = set(range(7781, 7805))
    lines = []
    with open(log, "r", encoding="utf-8", errors="replace") as f:
        for line in f:
            m = re.search(r"r(\d+)\b", line)
            if m and int(m.group(1)) in frozen_rows:
                lines.append(line)
    blob = "".join(lines).encode("utf-8")
    if virt:
        chk("S3.frozenrows-size", str(virt[0][1]), str(len(blob)))
        chk("S3.frozenrows-sha256", virt[0][2], hashlib.sha256(blob).hexdigest())
    else:
        fail("S3.frozenrows", "manifest has no frozenrows entry")

    print("== S4 stall markers (third observation point, this session)")
    pp1 = os.path.join(out, "r7805.15000000.pp1.out")
    if os.path.isfile(pp1):
        pass_("S4.r7805-pp1-present")
    else:
        fail("S4.r7805-pp1-present", "absent")
    late = [n for n in os.listdir(out) if re.match(r"^r7805\.(15000000\.pp[2-4]|30000000)", n)]
    chk("S4.r7805-pp2plus-absent", "0", str(len(late)))
    r7806plus = [n for n in os.listdir(out) if re.match(r"^r(\d{4,})\.", n) and int(re.match(r"^r(\d+)", n).group(1)) >= 7806]
    chk("S4.r7806plus-absent", "0", str(len(r7806plus)))
    doneMarkers = [n for n in os.listdir(out) if n.upper() in ("DONE", "LANE11426_DONE")]
    chk("S4.done-marker-file-absent", "0", str(len(doneMarkers)))
    with open(log, "r", encoding="utf-8", errors="replace") as f:
        allLines = f.read().splitlines()
    chk("S4.log-last-line",
        "21:31:03 START r7805 key=1155314110628429824:0 legal=98",
        allLines[-1] if allLines else "")
    chk("S4.log-lane11426-done-line-absent", "0",
        str(sum(1 for l in allLines if "LANE11426_DONE" in l)))

    print("== S5 obligation spot checks (frozen rows vs pinned predictions)")
    expect = {
        "r7783": ("2 15410484 30000000", "2 17725822 30000000 pair-identical"),
        "r7785": ("2 5507293 15000000", "2 6252973 15000000 pair-identical"),
        "r7786": ("2 4003276 15000000", "2 4657487 15000000 pair-identical"),
        "r7788": ("2 4990242 15000000", "2 5835523 15000000 pair-identical"),
        "r7784": ("1 26104448 30000000", "0 30000001 30000000 indef"),
    }
    for row in sorted(expect):
        gd, td = expect[row]
        with open(os.path.join(out, row + ".done"), "r", encoding="utf-8") as f:
            got_g = f.read().strip()
        with open(os.path.join(out, row + ".third.done"), "r", encoding="utf-8") as f:
            got_t = f.read().strip()
        chk("S5.%s.gate-done" % row, gd, got_g)
        chk("S5.%s.third-done" % row, td, got_t)
    if os.path.exists(os.path.join(out, "r7819.done")):
        fail("S5.r7819-pending", "r7819.done already present (unexpected at this observation)")
    else:
        pass_("S5.r7819-pending (row 39 of 59, not yet reached)")

    print("== S6 pair-B expectation vs published 9001 raws (r7721)")
    with open(os.path.join(ind, "results-gate-9001.csv"), "r", encoding="utf-8") as f:
        hdr = f.readline().strip().split(",")
        row7721 = None
        for line in f:
            if line.startswith("7721,"):
                row7721 = line.strip().split(",")
                break
    if row7721 is None:
        fail("S6.r7721-csv-row", "not found in results-gate-9001.csv")
    else:
        d = dict(zip(hdr, row7721))
        chk("S6.r7721.gate", "2 4990242 15000000",
            "%s %s %s" % (d["verdict"], d["nodes"], d["cap"]))
        chk("S6.r7721.third", "2 5835523 15000000",
            "%s %s %s" % (d["third_verdict"], d["third_nodes"], d["third_cap"]))
    with open(os.path.join(ind, "raw-done-9001.txt"), "r", encoding="utf-8") as f:
        raw = f.read()
    m = re.search(r"==> r7721\.done <==\n(\S+ \S+ \S+)\n", raw)
    if m:
        chk("S6.r7721.raw-done", "2 4990242 15000000", m.group(1))
    else:
        fail("S6.r7721.raw-done", "block not found")
    m = re.search(r"==> r7721\.third\.done <==\n(\S+ \S+ \S+ \S+)\n", raw)
    if m:
        chk("S6.r7721.raw-third", "2 5835523 15000000 pair-identical", m.group(1))
    else:
        fail("S6.r7721.raw-third", "block not found")

    print("== S7 this host's pinned-verifier mid-lane baseline (if staged)")
    base = "8ac79588764ce7d78bbefc414adfbcbf66bba91123a5c6669d57bebf4cbee9f0"
    r1 = os.path.join(vd, "verifier-midlane-run1.txt")
    r2 = os.path.join(vd, "verifier-midlane-run2.txt")
    if os.path.isfile(r1) and os.path.isfile(r2):
        h1, h2 = sha256_file(r1), sha256_file(r2)
        chk("S7.verifier-midlane-run1", base, h1)
        chk("S7.verifier-midlane-run2", base, h2)
    else:
        print("STATE S7.verifier-midlane-runs absent (verifier baseline runs not staged)")

    print("SUMMARY CROSSREAD_PREREG11426_OK=%d BAD=%d" % (OK, BAD))
    sys.exit(0 if BAD == 0 else 1)


if __name__ == "__main__":
    main()
