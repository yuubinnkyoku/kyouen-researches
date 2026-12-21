#!/usr/bin/env python3
"""Third-party (1055z session) verification of the 2d-cap2-diagonal-20261212
kit (K2168 cap2 diagonal series + K2169 two-column cap2 theorem).

Checks:
  X1  kit MANIFEST-sha256 rehash (34 entries).
  X2  every published output JSON rerun with its recorded engine
      (k2_* -> colprof4k2.js, k5_* -> colprof5k2.js), same (a,b,T):
      status/nodes/sumPruned/checks/nCol/nCirc and (for SAT) the witness
      array byte-exact; ms excluded (machine-dependent).
  X3  independent Python witness verifier, written from the README spec
      only: board a cols x b rows, index = x*b + y; |W| = T, in bounds,
      distinct, <= 2 points per column, and no 4 points cocircular or
      collinear (det[[x^2+y^2, x, y, 1]] == 0 over all 4-subsets).
  X4  git blob SHA transport provenance: every transported file's git
      blob sha1 == the pinned table (35 files).

Deterministic: two consecutive runs print byte-identical stdout
(wall-clock times go to stderr).
"""
import json
import os
import subprocess
import sys

X = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KIT = os.path.join(X, "input", "cap2kit")
OUT = os.path.join(KIT, "output")
SCR = os.path.join(KIT, "scripts")
RERUN = os.path.join(X, "output", "rerun")
os.makedirs(RERUN, exist_ok=True)

OK = BAD = 0


def rep(ok, msg):
    global OK, BAD
    if ok:
        OK += 1
    else:
        BAD += 1
    print(("OK   " if ok else "BAD  ") + msg)


def sha256f(p):
    import hashlib
    h = hashlib.sha256()
    h.update(open(p, "rb").read())
    return h.hexdigest()


def blobsha(p):
    import hashlib
    data = open(p, "rb").read()
    h = hashlib.sha1()
    h.update(b"blob %d\x00" % len(data))
    h.update(data)
    return h.hexdigest()


def det4(m):
    d = 0
    for j in range(4):
        minor = [[m[i][k] for k in range(4) if k != j] for i in range(1, 4)]
        d3 = (minor[0][0] * (minor[1][1] * minor[2][2] - minor[1][2] * minor[2][1])
              - minor[0][1] * (minor[1][0] * minor[2][2] - minor[1][2] * minor[2][0])
              + minor[0][2] * (minor[1][0] * minor[2][1] - minor[1][1] * minor[2][0]))
        d += ((-1) ** j) * m[0][j] * d3
    return d


def independent_witness_check(a, b, T, idxs):
    if len(idxs) != T or len(set(idxs)) != len(idxs):
        return False
    pts = []
    for i in idxs:
        x, y = divmod(i, b)
        if not (0 <= x < a and 0 <= y < b):
            return False
        pts.append((x, y))
    colcount = {}
    for x, y in pts:
        colcount[x] = colcount.get(x, 0) + 1
        if colcount[x] > 2:
            return False
    n = len(pts)
    for i in range(n):
        xi, yi = pts[i]
        for j in range(i + 1, n):
            xj, yj = pts[j]
            for k in range(j + 1, n):
                xk, yk = pts[k]
                for l in range(k + 1, n):
                    xl, yl = pts[l]
                    m = [[xi * xi + yi * yi, xi, yi, 1],
                         [xj * xj + yj * yj, xj, yj, 1],
                         [xk * xk + yk * yk, xk, yk, 1],
                         [xl * xl + yl * yl, xl, yl, 1]]
                    if det4(m) == 0:
                        return False
    return True


def main():
    # X1: manifest rehash
    n = okc = 0
    for line in open(os.path.join(KIT, "MANIFEST-sha256")):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        sha, path = line.split("  ", 1)
        n += 1
        if sha256f(os.path.join(KIT, path)) == sha:
            okc += 1
        else:
            print("BAD  X1 manifest mismatch " + path)
    rep(okc == n and n == 34, f"X1 kit MANIFEST rehash {okc}/{n} (expect 34)")

    # X2/X3: rerun every output
    files = sorted(os.listdir(OUT))
    assert len(files) == 29, len(files)
    import time
    for f in files:
        d = json.load(open(os.path.join(OUT, f)))
        eng = "colprof4k2.js" if f.startswith("k2_") else "colprof5k2.js"
        rep(d.get("engine", "colprof4k2") == ("colprof4k2" if f.startswith("k2_") else "colprof5k2"),
            f"X2 {f} engine tag matches filename prefix ({d.get('engine','colprof4k2')})")
        budget = min(280, max(30, int(d.get("ms", 0) / 1000 * 4) + 30))
        outf = os.path.join(RERUN, f)
        t0 = time.time()
        r = subprocess.run(["node", os.path.join(SCR, eng), str(d["a"]), str(d["b"]),
                            str(d["T"]), str(budget), outf],
                           cwd=SCR, capture_output=True, text=True)
        dt = time.time() - t0
        print(f"#     {f} rerun wall {dt:.1f}s", file=sys.stderr)
        if r.returncode != 0:
            rep(False, f"X2 {f} rerun exit {r.returncode}: {r.stderr.strip()[:200]}")
            continue
        res = json.load(open(outf))
        rep(res["status"] == d["status"], f"X2 {f} status {res['status']} == published {d['status']}")
        rep(res["nodes"] == d["nodes"], f"X2 {f} nodes {res['nodes']} == published {d['nodes']}")
        rep(res["sumPruned"] == d["sumPruned"], f"X2 {f} sumPruned == published {d['sumPruned']}")
        rep(res["checks"] == d["checks"], f"X2 {f} checks == published {d['checks']}")
        rep(res["nCol"] == d["nCol"] and res["nCirc"] == d["nCirc"], f"X2 {f} nCol/nCirc == published")
        if d["status"] == "SAT":
            rep(res["witness"] == d["witness"], f"X2 {f} witness byte-exact == published")
            rep(res["witnessVerified"] is True and d["witnessVerified"] is True,
                f"X2 {f} witnessVerified true both sides")
            rep(independent_witness_check(d["a"], d["b"], d["T"], d["witness"]),
                f"X3 {f} independent Python witness check PASS (det test, cols<=2, bounds)")
        else:
            rep(res["witness"] is None and d.get("witnessVerified") is None,
                f"X2 {f} UNSAT: witness null both sides")

    # X4: blob transport
    pins = json.load(open(os.path.join(X, "scripts", "blobsha-pins-1055z.json")))
    okc = n = 0
    for rel, sha in pins.items():
        n += 1
        p = os.path.join(KIT, rel)
        if os.path.exists(p) and blobsha(p) == sha:
            okc += 1
        else:
            print(f"BAD  X4 blob mismatch {rel}")
    rep(okc == n and n == 35, f"X4 git blob SHA transport {okc}/{n} (expect 35)")

    print(f"XCHECKCAP2_1055Z_OK={OK} BAD={BAD}")
    sys.exit(0 if BAD == 0 else 1)


if __name__ == "__main__":
    main()
