#!/usr/bin/env python3
"""negtest_20116.py -- negative tests for xcheck_20116_wincand.py.
Each case copies the verified input tree, applies one mutation, and
asserts the xcheck script FAILS (exit 1, issues >= 1). Fail-closed:
a mutation that the xcheck does NOT catch is itself a failure.
"""
import os
import shutil
import subprocess
import sys

SRC = "/home/user/work-20116x"
WORK = "/home/user/work-20116x-negtest"

def mutate(rel, fn):
    p = os.path.join(WORK, "input", rel)
    with open(p, newline="") as f:
        t = f.read()
    with open(p, "w", newline="") as f:
        f.write(fn(t))

CASES = [
    ("win-inject-655221-A30",
     lambda: mutate("perkey/third-655221.txt",
        lambda t: t.replace(
            "655221,30000000,A30,third,655221,5,96,96,2,15698928",
            "655221,30000000,A30,third,655221,5,96,96,1,15698928"))),
    ("node-mutate-gate-556613-pp2",
     lambda: mutate("perkey/gate-556613.txt",
        lambda t: t.replace(
            "556613,15000000,pp2,replay,0,5,96,0,15000000,1,3437913,",
            "556613,15000000,pp2,replay,0,5,96,0,15000000,1,3437914,"))),
    ("drop-pp4-replay-634916",
     lambda: mutate("perkey/gate-634916.txt",
        lambda t: t.replace(
            "634916,15000000,pp4,replay,0,5,96,0,15000000,1,6373924,78,1152921504607895552,67239968\n",
            ""))),
    ("midline-truncate-gate-556613",
     lambda: mutate("perkey/gate-556613.txt",
        lambda t: t[: int(len(t) * 0.6)])),
    ("pair-identity-break-634916-B-ttHits",
     lambda: mutate("perkey/third-634916.txt",
        lambda t: t.replace(
            "634916,15000000,B,third,634916,5,96,96,1,7474851,3894186,",
            "634916,15000000,B,third,634916,5,96,96,1,7474851,3894187,"))),
    ("stop-marker-timestamp-mutate",
     lambda: mutate("perkey/stop-first-win.txt",
        lambda t: t.replace("17:01:50Z", "17:01:51Z"))),
    ("done-marker-capres-swap-655221",
     lambda: mutate("perkey/done-655221.txt",
        lambda t: t.replace("capres=15000000", "capres=30000000"))),
    ("k18cal-node-drift",
     lambda: mutate("k18cal/raw-k18cal-gate.txt",
        lambda t: t.replace(
            "k18cal,15000000,pp2,replay,0,5,88,0,15000000,2,2794769,",
            "k18cal,15000000,pp2,replay,0,5,88,0,15000000,2,2794768,"))),
    ("audit-tripwire-removal-634916",
     lambda: mutate("perkey/audit-ck2-1713z.log",
        lambda t: t.replace("FAIL 634916: WIN-gate-row; WIN-third-row\n", ""))),
    ("runner-race-window-break",
     lambda: mutate("perkey/runner-r1-1700z.log",
        lambda t: t.replace("P20116_LAUNCH 634916 17:01:50Z",
                            "P20116_LAUNCH 634916 17:02:50Z"))),
    ("gate-result-flip-556613",
     lambda: mutate("perkey/gate-556613.txt",
        lambda t: t.replace(",0,15000000,1,3437913,", ",0,15000000,2,3437913,"))),
    ("keys-row-legal-mutate",
     lambda: mutate("keys-20116.txt",
        lambda t: t.replace("556613 1152921504607895552:131168 96",
                            "556613 1152921504607895552:131168 97"))),
]

def main():
    if os.path.exists(WORK):
        shutil.rmtree(WORK)
    shutil.copytree(SRC, WORK)
    os.remove(os.path.join(WORK, "negtest_20116.py"))
    results = []
    for name, apply in CASES:
        # restore pristine tree
        shutil.rmtree(os.path.join(WORK, "input"))
        shutil.copytree(os.path.join(SRC, "input"), os.path.join(WORK, "input"))
        apply()
        r = subprocess.run(
            [sys.executable, os.path.join(WORK, "xcheck_20116_wincand.py")],
            capture_output=True, text=True)
        caught = (r.returncode == 1 and "ISSUE" in r.stdout)
        results.append((name, caught, r.returncode))
        print("%-40s %s (rc=%d)" % (name, "CAUGHT" if caught else "MISSED", r.returncode))
    n_ok = sum(1 for _, c, _ in results if c)
    print("NEGTEST %d/%d caught" % (n_ok, len(results)))
    sys.exit(0 if n_ok == len(results) else 1)

if __name__ == "__main__":
    main()
