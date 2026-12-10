#!/usr/bin/env python3
"""Cross-read pre-registration ADDENDUM for the class-11426 lane closeout
(0255z edition), extending the 0200z protocol (kit
n11-11426-closeout-crossread-prereg-0200z-20261210, commit 498c0513) to the
upcoming SANDBOX-RECLAIM completion kit.

Situation at authoring time (2026-12-10 ~02:50Z, repo-side scheduled
long-lane session, fifth independent observation host):

  - The mount driver (pid 470) stalled at 21:31:10Z after r7805 gate pp1.
  - The b3532c44 session claimed (00:27:19Z) a sandbox-side resume of
    r7805 pp2..r7839 with completion ~01:50Z and a completion kit expected
    ~02:00-02:30Z. That kit NEVER LANDED: as of this session's fetch
    (~02:50Z) main HEAD is b735ab3f (02:42:49Z), whose commit message
    itself records "b3532c44 completion kit 15min past its claimed window
    with no kit on main". The b3532c44 session is presumed dead mid-run
    (second sandbox-session mortality event on this lane after the mount
    driver stall).
  - b735ab3f (02:42:49Z, BEFORE launch) is a DIFFERENT parallel session
    reclaiming the lane in its own sandbox copy (synced root untouched,
    verdicts not consumed). Its completion kit is expected roughly
    04:10-04:30Z (35 rows x ~2.4 min + assembly).

The 0200z protocol was written for "the b3532c44 completion kit". This
addendum fixes, BEFORE the reclaim kit exists, that the SAME cross-read
standard applies to the reclaim-origin kit, plus reclaim-specific pins:

  R1  frozen-scope byte-identity: the kit's r7781-r7804 raws byte-identical
      to the 311 pins of the 2150z freeze manifest (0d38eafc / ca0ee60a...);
  R2  RESUME-POINT byte-identity (new in this addendum): the kit's
      pre-resume artifacts must be byte-identical to the 0255Z resume-point
      inventory pinned here (315 files; in particular the 4 non-frozen
      files: r7805.15000000.pp1.out, r7805.15000000.pp1.err,
      lane11426.log, dup-partner-predictions-11426.txt), because the
      reclaim session's lane copy is one more hop from the mount original;
  R3  the pinned closeout verifier verify_closeout_ranks35.sh 11426
      (c083eeb6...) run twice against the completed lane: 59 rows
      accounted (CLOSED rows gate==third node-exact pair-identical;
      r7784 TWO-IMPL-OPEN), backward-dup obligations r7783/r7785/r7786/
      r7819 node-exact vs the pinned predictions (49ea3c1f...), pair B
      r7788==r7721 node-exact, S5 r7783 30M escalation reproduced
      (15M rung 4/4 INDET), LANE11426_DONE found, run1==run2
      byte-identical, BAD=0;
  R4  r7819 == r1901 node-exact: gate "1 4103300 15000000" and third
      "1 4729846 15000000 pair-identical" (the last backward-dup
      obligation of this lane, row 39 of 59, pinned in 49ea3c1f...);
  R5  r7784 keeps exactly the two-impl-open form (gate
      "1 26104448 30000000" / third "0 30000001 30000000 indef"); the
      external third-60M battery resolution (WIN(1) @31,079,135; kits
      71cf1999 + 98d0e19b + 57e940a9 + 5b7bab06) stays adoption-pending,
      chain-owner only;
  R6  engine pins, if the kit ships its lane copy's binaries: host_bin
      36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb,
      third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998;
  R7  verdicts NOT consumed; all rows stay adoption-pending scratch;
  R8  if the b3532c44 kit ever lands too, the two kits are
      duplicate-of-same-primary-data: cross-reference both, merge
      nothing, chain owner adjudicates;
  R9  after LANE11426_DONE + cross-read, the 11779 lane may launch
      (queue order 9001 -> 11426 -> 11779 strictly respected).

What this script checks on the CURRENT (still-stalled) synced-root lane
state, so that the reclaim kit is held to criteria fixed in advance:

  S0  staged input pins re-verified (freeze manifest, dup-partner
      predictions, resume-point inventory, pinned closeout verifier,
      this host's two verifier runs)
  S1  lane discovery (synced knowledge root, --lane alt-path control)
  S2  frozen-scope immutability: all 311 pinned files re-hashed
      byte-exact (fifth observation point)
  S3  virtual frozen-rows log reconstruction (4648 B, 5a4f6365...)
  S4  stall markers: latest artifact r7805 pp1, no pp2+, no r7806+,
      no DONE marker, log last line == START r7805
  S5  resume-point inventory: all 315 files re-hashed and equal to the
      0255Z inventory pin; the 4 non-frozen files pinned individually;
      the lane's own staged copy of the predictions file equals the
      published pin 49ea3c1f...
  S6  obligation state on the stalled lane: the five frozen obligation
      rows re-verified node-exact vs the pinned predictions; r7819
      pending (row 39 of 59, .done absent)
  S7  reclaim-provenance constants (b3532c44 non-delivery, b735ab3f
      claim, main HEAD at fetch) restated for the record; these are
      repo-side observations fetched via list_commits and cannot be
      re-verified from the lane directory (disclosed)
  S8  protocol addendum R1-R9 restated verbatim (machine-checkable
      presence in this script's own docstring)

Pure stdlib. Deterministic on a fixed lane state (same host, same state
-> byte-identical output). No verdicts are consumed anywhere; all rows
remain adoption-pending scratch and WIN/LOSS adjudication is
chain-owner only. 11x11 empty board: UNKNOWN.
"""
import argparse
import hashlib
import os
import re
import sys

OK = 0
BAD = 0

PIN_FREEZE_MANIFEST = "ca0ee60afba9ec373d15e285db7356bf66556f567212b7ec4e395a977837bdb3"
PIN_PREDICTIONS = "49ea3c1f030621ac479daaf917cea894761d75e2066f4cb709eb238517fb4585"
PIN_VERIFIER = "c083eeb69f49633b28dc017ea03edc98ae521fc0d4130920c9e0179bbfd24cff"
PIN_VERIFIER_RUN = "8ac79588764ce7d78bbefc414adfbcbf66bba91123a5c6669d57bebf4cbee9f0"
PIN_INVENTORY = "45ff7048d616816487b00f82c89e507b4969526eca130ed5ce75a8eaae305cbf"
PIN_FROZENROWS_SHA = "5a4f63657b64aaf1d29907c66c52f493452baa0a254596b6f8469ec8fad2e8e4"
PIN_FROZENROWS_SIZE = "4648"
PIN_R7805_PP1_OUT = "4d60a752973ef3db25a5076c1f7c1b51ee66c4cc9c37144336b416e88a4a5e03"
PIN_R7805_PP1_ERR = "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
PIN_LIVE_LOG = "feb360bf3cf829cc6b57136f4b820a5f0b64170e0d011551d4a1ad71a6717581"
PIN_LOG_LAST = "21:31:03 START r7805 key=1155314110628429824:0 legal=98"
PIN_LOG_SIZE = "4882"

# reclaim-provenance constants (repo-side observations, see S7)
C_B3532C44 = "b3532c44c69035e8bd4a246bec48c892376b88a3"
C_B3532C44_TS = "2026-12-10T00:27:19Z"
C_B735AB3F = "b735ab3f00c740bdc44cd9e76dc1d014dc999609"
C_B735AB3F_TS = "2026-12-10T02:42:49Z"
C_FETCH_TS = "2026-12-10T02:50Z (main HEAD b735ab3f; no completion kit on main)"
C_KIT_0200Z = "498c051374d908965951b0d9e392930db5b982ea"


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


def parse_manifest(path):
    entries = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line or line.startswith("#"):
                continue
            rel, size, pin = line.split(",")
            entries.append((rel, int(size), pin))
    return entries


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
        "freeze-manifest-11426.csv": PIN_FREEZE_MANIFEST,
        "dup-partner-predictions-11426.txt": PIN_PREDICTIONS,
        "resume-point-inventory-11426-0255z.csv": PIN_INVENTORY,
    }
    for name, pin in sorted(pins.items()):
        p = os.path.join(ind, name)
        if os.path.isfile(p):
            chk("S0.pin.%s" % name, pin, sha256_file(p))
        else:
            fail("S0.pin.%s" % name, "absent")
    vp = os.path.join(here, "verify_closeout_ranks35.sh")
    if os.path.isfile(vp):
        chk("S0.pin.verify_closeout_ranks35.sh", PIN_VERIFIER, sha256_file(vp))
    else:
        fail("S0.pin.verify_closeout_ranks35.sh", "verifier script absent")
    for i in (1, 2):
        rp = os.path.join(vd, "verifier-midlane-run%d.txt" % i)
        if os.path.isfile(rp):
            chk("S0.verifier-midlane-run%d" % i, PIN_VERIFIER_RUN, sha256_file(rp))
        else:
            fail("S0.verifier-midlane-run%d" % i, "absent")

    print("== S1 lane discovery")
    lane = os.path.abspath(args.lane)
    out = os.path.join(lane, "output")
    log = os.path.join(out, "lane11426.log")
    if os.path.isdir(out):
        pass_("S1.lane-output-dir %s" % lane)
    else:
        fail("S1.lane-output-dir", "no output dir under %s" % lane)

    print("== S2 frozen-scope immutability (2150z freeze manifest, 311 files, 5th observation)")
    manifest = os.path.join(ind, "freeze-manifest-11426.csv")
    entries = parse_manifest(manifest)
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
        if sha256_file(p) == pin and os.path.getsize(p) == size:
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
        chk("S3.frozenrows-pin-constant", PIN_FROZENROWS_SHA, virt[0][2])
        chk("S3.frozenrows-size-constant", PIN_FROZENROWS_SIZE, str(virt[0][1]))
    else:
        fail("S3.frozenrows", "manifest has no frozenrows entry")

    print("== S4 stall markers (fifth observation point, this session)")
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
    chk("S4.log-last-line", PIN_LOG_LAST, allLines[-1] if allLines else "")
    chk("S4.log-lane11426-done-line-absent", "0",
        str(sum(1 for l in allLines if "LANE11426_DONE" in l)))
    chk("S4.log-size", PIN_LOG_SIZE, str(os.path.getsize(log)))

    print("== S5 resume-point inventory (315 files, new pin)")
    inv_path = os.path.join(ind, "resume-point-inventory-11426-0255z.csv")
    inv = parse_manifest(inv_path)
    chk("S5.inventory-entry-count", "315", str(len(inv)))
    live = sorted(os.listdir(out))
    chk("S5.inventory-covers-dir", "315", str(len(live)))
    inv_names = [e[0] for e in inv]
    chk("S5.inventory-names-match-dir", "True",
        str(sorted(inv_names) == live))
    s5ok = 0
    s5bad = 0
    for rel, size, pin in inv:
        p = os.path.join(out, rel)
        if not os.path.isfile(p):
            s5bad += 1
            print("FAIL S5.resume-point.%s :: absent" % rel)
            BAD += 1
            continue
        if sha256_file(p) == pin and os.path.getsize(p) == size:
            s5ok += 1
        else:
            s5bad += 1
            print("FAIL S5.resume-point.%s :: size/sha mismatch" % rel)
            BAD += 1
    chk("S5.resume-point-files-rehashed", "315", str(s5ok))
    chk("S5.resume-point-files-bad", "0", str(s5bad))
    frozen_names = set(e[0] for e in files)
    nonfrozen = [e for e in inv if e[0] not in frozen_names]
    chk("S5.non-frozen-count", "4", str(len(nonfrozen)))
    nf_pins = {
        "r7805.15000000.pp1.out": (270, PIN_R7805_PP1_OUT),
        "r7805.15000000.pp1.err": (0, PIN_R7805_PP1_ERR),
        "lane11426.log": (4882, PIN_LIVE_LOG),
        "dup-partner-predictions-11426.txt": (2179, PIN_PREDICTIONS),
    }
    for rel, size, pin in nonfrozen:
        want = nf_pins.get(rel)
        if want is None:
            fail("S5.non-frozen.%s" % rel, "unexpected non-frozen file")
            continue
        chk("S5.non-frozen.%s.size" % rel, str(want[0]), str(size))
        chk("S5.non-frozen.%s.sha256" % rel, want[1], pin)
    lane_pred = os.path.join(out, "dup-partner-predictions-11426.txt")
    if os.path.isfile(lane_pred):
        chk("S5.lane-predictions-copy-equals-published-pin", PIN_PREDICTIONS, sha256_file(lane_pred))
    else:
        fail("S5.lane-predictions-copy-equals-published-pin", "absent")

    print("== S6 obligation state on the stalled lane (vs pinned predictions)")
    expect = {
        "r7783": ("2 15410484 30000000", "2 17725822 30000000 pair-identical"),
        "r7785": ("2 5507293 15000000", "2 6252973 15000000 pair-identical"),
        "r7786": ("2 4003276 15000000", "2 4657487 15000000 pair-identical"),
        "r7788": ("2 4990242 15000000", "2 5835523 15000000 pair-identical"),
        "r7784": ("1 26104448 30000000", "0 30000001 30000000 indef"),
    }
    for row in sorted(expect):
        gd, td = expect[row]
        gp = os.path.join(out, row + ".done")
        tp = os.path.join(out, row + ".third.done")
        if os.path.isfile(gp) and os.path.isfile(tp):
            with open(gp, "r", encoding="utf-8") as f:
                got_g = f.read().strip()
            with open(tp, "r", encoding="utf-8") as f:
                got_t = f.read().strip()
            chk("S6.%s.gate-done" % row, gd, got_g)
            chk("S6.%s.third-done" % row, td, got_t)
        else:
            fail("S6.%s" % row, "done files absent")
    # r7819 expectation parsed from the pinned predictions file
    with open(os.path.join(ind, "dup-partner-predictions-11426.txt"), "r", encoding="utf-8") as f:
        pred_text = f.read()
    m = re.search(r"^r7819: gate (\S+ \S+ \S+) \+ third (\S+ \S+ \S+) pair-identical \(partner (\S+) class (\d+)", pred_text, re.M)
    if m:
        chk("S6.r7819-pinned-gate", "1 4103300 15000000", m.group(1))
        chk("S6.r7819-pinned-third", "1 4729846 15000000", m.group(2))
        chk("S6.r7819-pinned-partner", "r1901", m.group(3))
        chk("S6.r7819-pinned-partner-class", "14338", m.group(4))
    else:
        fail("S6.r7819-pinned", "predictions file has no r7819 line")
    if os.path.exists(os.path.join(out, "r7819.done")):
        fail("S6.r7819-pending", "r7819.done already present (unexpected at this observation)")
    else:
        pass_("S6.r7819-pending (row 39 of 59, not yet reached)")

    print("== S7 reclaim-provenance constants (repo-side observations, disclosed)")
    print("NOTE S7.b3532c44-claim %s @ %s (sandbox-side completion claim; kit never landed)" % (C_B3532C44, C_B3532C44_TS))
    print("NOTE S7.b735ab3f-reclaim %s @ %s (BEFORE launch; own sandbox copy; synced root untouched)" % (C_B735AB3F, C_B735AB3F_TS))
    print("NOTE S7.fetch %s" % C_FETCH_TS)
    print("NOTE S7.protocol-base 0200z kit %s" % C_KIT_0200Z)
    chk("S7.b3532c44-constant-form", "b3532c44", C_B3532C44[:8])
    chk("S7.b735ab3f-constant-form", "b735ab3f", C_B735AB3F[:8])

    print("== S8 protocol addendum presence (R1-R9)")
    doc = open(os.path.abspath(__file__), "r", encoding="utf-8").read()
    for tag in ("R1", "R2", "R3", "R4", "R5", "R6", "R7", "R8", "R9"):
        chk("S8.addendum-%s-present" % tag, "True", str(("  %s  " % tag) in doc))

    print("SUMMARY RECLAIM_PREREG11426_OK=%d BAD=%d" % (OK, BAD))
    return 0 if BAD == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
