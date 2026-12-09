#!/usr/bin/env python3
"""Stall-evidence + reclaim-readiness checker for the class-11426 lane
(2335z, 2026-12-09).

Fresh checker written by the 2330z repo-side session. Pure stdlib,
deterministic by construction (no clocks, no randomness, no absolute
paths in output). Shares no code with the 2150z census
(midflight_census_11426.py) or any published kit script.

Sections:
  S0  this kit's MANIFEST-sha256 pins (verify/* excluded: post-run pins)
  S1  the staged stall inventory: last artifact = r7805 pp1 (21:31:10Z),
      no r7805 pp2-pp4, no r7806+ artifacts, no DONE marker
  S2  the staged mid-flight lane log: START r7805 is the last line,
      25 row-START lines (r7781..r7805), no LANE11426_DONE
  S3  the staged r7805 pp1 output: replay verdict line (result=2,
      nodes=3360587, wall_s=6), replay_done marker (resume-safe skip)
  S4  the staged queue: 59 rows r7781..r7839
  S5  the staged 2150z freeze manifest: 312 entries, frozen rows
      r7781..r7804
  S6  live re-hash of the frozen scope against the knowledge root
      (--knowledge-root; SKIP without it): all frozen files unchanged
      during the stall, frozen-row log lines hash reproduced
  S7  resume point: 24 rows done+third.done, r7805 has pp1 only
  S8  the staged lane script's resume-safety (SKIP done rows,
      replay_done pass skip, DONE marker emission)

Usage:
  python3 scripts/stall_evidence_11426.py [--knowledge-root DIR]
    --knowledge-root defaults to $KYOUEN_KR or
    /home/user/knowledge/kyouen-research (the synced knowledge root).
"""
import argparse
import hashlib
import os
import re
import sys

FREEZE_MANIFEST_BLOB_SHA1 = "8611b6b236fe300b71ae5cba4cf51478d662d789"
R7805_KEY = "1155314110628429824"
LAST_ARTIFACT = "r7805.15000000.pp1.out"
LAST_MTIME = "2026-12-09T21:31:10Z"
PP1_NODES = "3360587"
PP1_RESULT = "2"
FROZEN_ROWS = list(range(7781, 7805))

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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--kit", default=None)
    ap.add_argument("--knowledge-root", default=os.environ.get("KYOUEN_KR", "/home/user/knowledge/kyouen-research"))
    args = ap.parse_args()
    kit = os.path.abspath(args.kit or os.path.join(os.path.dirname(__file__), ".."))
    kr = args.knowledge_root

    # ---------- S0: this kit's MANIFEST ----------
    man_path = os.path.join(kit, "MANIFEST-sha256")
    if os.path.isfile(man_path):
        entries = []
        for ln in read_text(man_path).splitlines():
            m = re.match(r"^([0-9a-f]{64})\s\s(.+)$", ln.strip())
            if m:
                entries.append((m.group(1), m.group(2)))
        pinned = [e for e in entries if not e[1].startswith("verify/")]
        mism = [p for h, p in pinned if not os.path.isfile(os.path.join(kit, p)) or sha256_file(os.path.join(kit, p)) != h]
        check(entries and not mism,
              "S0.1 manifest pins re-hashed: %d/%d non-verify entries MATCH (verify/* post-run pins excluded: %d)"
              % (len(pinned) - len(mism), len(pinned), len(entries) - len(pinned)))
    else:
        bad("S0.1 MANIFEST-sha256 absent")

    # ---------- S1: stall inventory ----------
    inv_path = os.path.join(kit, "input", "stall-inventory-2335z.csv")
    inv = {}
    for ln in read_text(inv_path).splitlines():
        if ln.startswith("#") or not ln.strip():
            continue
        parts = ln.split(",")
        inv[parts[0]] = (int(parts[1]), parts[2], parts[3])
    check(len(inv) == 315, "S1.0 inventory parsed: %d files (expect 315)" % len(inv))
    latest = max(inv.items(), key=lambda kv: kv[1][1])
    check(latest[0] == LAST_ARTIFACT and latest[1][1] == LAST_MTIME,
          "S1.1 latest artifact: %s @ %s" % (latest[0], latest[1][1]))
    check(not any(re.match(r"^r7805\.15000000\.pp[234]\.(out|err)$", f) for f in inv),
          "S1.2 no r7805 pp2/pp3/pp4 artifacts (driver never started pp2)")
    check(not any(re.match(r"^r78(0[6-9]|[1-3][0-9])\.", f) for f in inv),
          "S1.3 no r7806..r7839 artifacts (rows 7806+ never started)")
    check(not any("DONE" in f for f in inv), "S1.4 no DONE marker file in the output dir")
    check(not any(f.startswith("r7805.done") or f.startswith("r7805.third") for f in inv),
          "S1.5 no r7805 .done / .third.* records (gate incomplete)")

    # ---------- S2: staged lane log ----------
    log = read_text(os.path.join(kit, "input", "lane11426.log"))
    lines = log.splitlines()
    check(lines[0].startswith("2026-12-09 20:33:58 LANE11426_START pid=470"),
          "S2.1 log line 1: LANE11426_START pid=470 (the stalled driver)")
    check(lines[-1] == "21:31:03 START r7805 key=%s:0 legal=98" % R7805_KEY,
          "S2.2 log last line: START r7805 (no further driver activity logged)")
    starts = [l for l in lines if re.search(r"\bSTART r\d+", l)]
    check(len(starts) == 25, "S2.3 row START lines: %d (r7781..r7805, expect 25)" % len(starts))
    check("LANE11426_DONE" not in log, "S2.4 no LANE11426_DONE line (lane incomplete)")
    check("k18cal OK gate[" in log, "S2.5 k18cal calibration OK line present")
    check("DEADLINE_STOP" not in log and "FACTS_READ_FAIL" not in log and "MISMATCH" not in log,
          "S2.6 no DEADLINE_STOP / FACTS_READ_FAIL / MISMATCH lines (clean stall, not an error abort)")

    # ---------- S3: staged r7805 pp1 ----------
    pp1 = read_text(os.path.join(kit, "input", "r7805.15000000.pp1.out"))
    replay_lines = [l for l in pp1.splitlines() if l.startswith("replay,")]
    fields = replay_lines[0].split(",") if replay_lines else []
    # fields: replay,order,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi
    check(len(fields) == 11 and fields[6] == PP1_RESULT and fields[7] == PP1_NODES and fields[9] == R7805_KEY,
          "S3.1 r7805 pp1 replay line: result=%s nodes=%s key=%s" % (PP1_RESULT, PP1_NODES, R7805_KEY))
    check("# replay_done rows=1 wall_s=6" in pp1,
          "S3.2 r7805 pp1 has # replay_done marker (resume-safe skip on reclaim)")

    # ---------- S4: queue ----------
    q = [l.strip() for l in read_text(os.path.join(kit, "input", "queue.txt")).splitlines() if l.strip()]
    check(q == [str(r) for r in range(7781, 7840)],
          "S4.1 queue: 59 rows r7781..r7839 (expect 59)")

    # ---------- S5: freeze manifest ----------
    fm_path = os.path.join(kit, "input", "freeze-manifest-11426.csv")
    check(git_blob_sha1(fm_path) == FREEZE_MANIFEST_BLOB_SHA1,
          "S5.1 freeze manifest staged byte-exact (git blob sha1 8611b6b2...)")
    fm_entries = {}
    frozen_header = []
    for ln in read_text(fm_path).splitlines():
        if ln.startswith("# frozen rows"):
            frozen_header = [int(x[1:]) for x in ln.split(":")[1].split()]
        elif ln.startswith("#") or not ln.strip():
            continue
        else:
            parts = ln.split(",")
            fm_entries[parts[0]] = (int(parts[1]), parts[2])
    check(frozen_header == FROZEN_ROWS, "S5.2 frozen rows header: r7781..r7804 (24 rows)")
    check(len(fm_entries) == 312, "S5.3 freeze manifest entries: %d (expect 312)" % len(fm_entries))
    real = {k: v for k, v in fm_entries.items() if k != "lane11426.log.frozenrows"}
    check(len(real) == 311, "S5.4 real file entries: %d (+1 virtual frozenrows, expect 311)" % len(real))

    # ---------- S6: live re-hash of the frozen scope ----------
    lane_out = os.path.join(kr, "_n11-187th-class11426-lane", "output")
    if not os.path.isdir(lane_out):
        print("SKIP S6 live re-hash (knowledge root not found: %s)" % kr)
    else:
        mism = []
        for rel, (size, pin) in sorted(real.items()):
            p = os.path.join(lane_out, rel)
            if not os.path.isfile(p) or os.path.getsize(p) != size or sha256_file(p) != pin:
                mism.append(rel)
        check(not mism,
              "S6.1 frozen files re-hashed against the live lane dir: %d/%d unchanged during the stall"
              % (len(real) - len(mism), len(real)))
        # virtual frozenrows entry
        pat = re.compile(r"r(\d+)\b")
        flines = []
        for line in open(os.path.join(lane_out, "lane11426.log"), encoding="utf-8", errors="replace"):
            mm = pat.search(line)
            if mm and int(mm.group(1)) in FROZEN_ROWS:
                flines.append(line)
        blob = "".join(flines).encode("utf-8")
        check(hashlib.sha256(blob).hexdigest() == fm_entries["lane11426.log.frozenrows"][1],
              "S6.2 frozen-row log lines hash reproduced from the live lane log (%d bytes)" % len(blob))

    # ---------- S7: resume point ----------
    done_rows = sorted(int(m.group(1)) for f in inv for m in [re.match(r"^r(\d+)\.done$", f)] if m)
    third_rows = sorted(int(m.group(1)) for f in inv for m in [re.match(r"^r(\d+)\.third\.done$", f)] if m)
    check(done_rows == FROZEN_ROWS and third_rows == FROZEN_ROWS,
          "S7.1 24 rows have gate .done AND third .done (r7781..r7804)")
    check(sum(1 for f in inv if f.startswith("r7805.")) == 2,
          "S7.2 r7805 artifacts: pp1.out + pp1.err only (resume point = r7805 gate pp2)")

    # ---------- S8: lane script resume-safety ----------
    sh = read_text(os.path.join(kit, "input", "lane11426.sh"))
    check('r${row}.done' in sh and 'r${row}.third.done' in sh and 'SKIP (done)' in sh,
          "S8.1 lane script skips rows with gate .done + third .done")
    check('# replay_done' in sh, "S8.2 lane script skips passes whose .out has # replay_done")
    check('LANE11426_DONE (queue complete)' in sh, "S8.3 lane script emits LANE11426_DONE at queue end")
    check("LANE=/home/user/knowledge/kyouen-research/_n11-187th-class11426-lane" in sh,
          "S8.4 lane script pinned to the 187th lane dir (reclaim = re-run lane11426.sh)")

    print("SUMMARY STALL11426_OK=%d BAD=%d" % (OK, BAD))
    sys.exit(0 if BAD == 0 else 1)


if __name__ == "__main__":
    main()
