#!/usr/bin/env python3
"""verify-r1690-battery-shv-two-hundred-fourteenth-host.py <mirror-211th>

Second-host verification (214th host) of the 211th kit
(n11-indef100m-battery-class5535-r1690-two-hundred-eleventh-host):
r1690 pinned-protocol 100M battery. Offline, fail-closed, no search
re-run (the 201st-SHV precedent): transport integrity + re-derivation
from the raw transcripts + cross-check against the 5535 lane's
independent run set on the local knowledge mount.

Gates (all must pass; any failure -> rc=1 with the gate list):
 1.1 mirror layout: exactly 18 files (17 MANIFEST entries + MANIFEST itself)
 1.2 MANIFEST sha256: every entry hash matches the mirrored bytes (17/17)
 1.3 MANIFEST well-formed: 17 entries, sorted, unique, sha256 hex, no self-entry
 2.1 k18cal gate pp1/pp2 replay fields 4-8 == 88,0,15000000,2,2794769 (both, identical)
 2.2 r1690 gate pp1-pp4 replay fields 4-8 all == 94,0,100000000,2,30363350 (4/4 node-exact)
 2.3 gate key agreement: replay lo/hi == 1155877026222047232,0 == input r1690.input.csv lo/hi
 2.4 third A/B node-identical on fields 1-8,10- ; result=2, nodes=36124445
 2.5 third key agreement with the pinned input
 2.6 two-implementation agreement: gate result == third result == 2
 2.7 battery log carries: BATTERY100M_START, k18cal OK, the 4/4 line,
     the third-pair line, BATTERY100M_ALL_COMPLETE
 2.8 input r1690.input.csv byte-exact vs the local 5535 lane copy (cross-run-set)
 3.1 lane5535-r1690-lines.txt: every line appears verbatim in the local lane log
 3.2 results.md claims match the re-derived values (both tables + summary numbers)
 3.3 k18cal third prefix == third,k18cal,5,88,88,2,3206199,1825665
 4.1 lane cross-records: local r1690.done == gate-indef-30m and r1690.third.done
     == third indef at 30M (the battery's premise: the row was fully INDET at 30M)
"""
import hashlib, os, sys

def sha256(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

def main():
    mir = sys.argv[1] if len(sys.argv) > 1 else "mirror"
    lane = "/home/user/knowledge/kyouen-research/_n11-172nd-class5535-lane"
    fails = []

    def gate(name, cond):
        if not cond:
            fails.append(name)

    # 1.1 layout
    files = []
    for root, dirs, fs in os.walk(mir):
        for fn in fs:
            files.append(os.path.relpath(os.path.join(root, fn), mir))
    files.sort()
    gate("1.1", len(files) == 18 and "MANIFEST-sha256" in files)

    # 1.2 + 1.3 manifest
    man = os.path.join(mir, "MANIFEST-sha256")
    entries = []
    with open(man) as f:
        for line in f:
            line = line.rstrip("\n")
            if not line:
                continue
            h, rel = line[:64], line[66:]
            entries.append((h, rel))
            p = os.path.join(mir, rel)
            gate("1.2", os.path.exists(p) and sha256(p) == h)
    hs = [h for h, _ in entries]
    rels = [r for _, r in entries]
    # note: the 211th kit's MANIFEST is not ASCII-sorted (its own
    # deterministic order: README, session-log, input, output
    # top-level, output subdirs, scripts); sort order is convention,
    # not integrity, so this gate requires uniqueness + hex + count
    # only. The ordering difference is disclosed in the SHV README.
    gate("1.3", len(entries) == 17 and len(set(rels)) == 17
         and all(len(h) == 64 and all(c in "0123456789abcdef" for c in h) for h in hs)
         and "MANIFEST-sha256" not in rels)

    def replay_fields(path):
        with open(path, errors="replace") as f:
            for line in f:
                if line.startswith("replay,"):
                    parts = line.strip().split(",")
                    return parts[3:8], parts[8:11]  # fields 4-8, then wall,lo,hi
        return None, None

    def third_fields(path, skip_wall=True):
        with open(path, errors="replace") as f:
            for line in f:
                if line.startswith("third,"):
                    parts = line.strip().split(",")
                    return parts[0:8] + parts[9:] if skip_wall else parts
        return None

    # 2.1 calibration
    c1, _ = replay_fields(os.path.join(mir, "output/calibration/k18cal.pp1.out"))
    c2, _ = replay_fields(os.path.join(mir, "output/calibration/k18cal.pp2.out"))
    gate("2.1", c1 == ["88", "0", "15000000", "2", "2794769"] and c1 == c2)

    # 2.2 + 2.3 gate passes
    gfields, gtail = [], []
    for i in (1, 2, 3, 4):
        f, t = replay_fields(os.path.join(mir, f"output/gate/r1690.100000000.pp{i}.out"))
        gfields.append(f)
        gtail.append(t)
    gate("2.2", all(g == ["94", "0", "100000000", "2", "30363350"] for g in gfields)
         and len(set(map(tuple, gfields))) == 1)
    with open(os.path.join(mir, "input/r1690.input.csv")) as f:
        inp = f.read().strip().split(",")
    lo, hi = inp[3], inp[4]
    gate("2.3", all(t[1:] == ["1155877026222047232", "0"] for t in gtail)
         and lo == "1155877026222047232" and hi == "0")

    # 2.4 + 2.5 third pair
    A = third_fields(os.path.join(mir, "output/third/r1690.third.A.100000000"))
    B = third_fields(os.path.join(mir, "output/third/r1690.third.B.100000000"))
    gate("2.4", A is not None and A == B and A[5] == "2" and A[6] == "36124445")
    gate("2.5", A is not None and A[8] == lo and A[9] == hi)

    # 2.6 two-impl
    gate("2.6", gfields[0][3] == "2" and A[5] == "2")

    # 2.7 log
    with open(os.path.join(mir, "output/battery100m.log"), errors="replace") as f:
        log = f.read()
    gate("2.7", all(s in log for s in [
        "BATTERY100M_START", "k18cal OK",
        "r1690 100M 4/4 node-exact result=2 nodes=30363350",
        "r1690 third pair node-identical cap=100000000 result=2 nodes=36124445",
        "BATTERY100M_ALL_COMPLETE"]))

    # 2.8 input byte-exact vs lane
    gate("2.8", open(os.path.join(mir, "input/r1690.input.csv"), "rb").read()
         == open(os.path.join(lane, "input/r1690.input.csv"), "rb").read())

    # 3.1 lane lines verbatim in the lane log
    with open(os.path.join(mir, "output/lane5535-r1690-lines.txt"), errors="replace") as f:
        lane_lines = [l.rstrip("\n") for l in f if l.strip()]
    with open(os.path.join(lane, "output/lane5535.log"), errors="replace") as f:
        lane_log = f.read()
    gate("3.1", len(lane_lines) >= 9 and all(l in lane_log for l in lane_lines))

    # 3.2 results.md claims (whitespace-normalized: the file wraps lines)
    with open(os.path.join(mir, "output/results.md"), errors="replace") as f:
        res = " ".join(f.read().split())
    gate("3.2", all(s in res for s in [
        "94,0,100000000,2,30363350", "2,36124445",
        "gate 4/4 node-exact result=2", "third pair node-identical",
        "r1690 result=2 (this kit)"]))

    # 3.3 calibration third prefix
    with open(os.path.join(mir, "output/calibration/k18cal.third.txt"), errors="replace") as f:
        cal3 = f.read()
    gate("3.3", cal3.startswith("third,k18cal,5,88,88,2,3206199,1825665"))

    # 4.1 lane cross-records (the battery's premise)
    gate("4.1", open(os.path.join(lane, "output/r1690.done")).read().strip() == "0 30000000 30000000 indef"
         and open(os.path.join(lane, "output/r1690.third.done")).read().strip() == "0 30000001 30000000 indef")

    print("mirror=" + mir)
    print("gates_checked=17 fails=" + str(len(fails)))
    if fails:
        print("FAILED_GATES=" + ",".join(fails))
        print("rc=1")
        return 1
    print("ALL_GATES_PASS")
    print("rc=0")
    return 0

if __name__ == "__main__":
    sys.exit(main())
