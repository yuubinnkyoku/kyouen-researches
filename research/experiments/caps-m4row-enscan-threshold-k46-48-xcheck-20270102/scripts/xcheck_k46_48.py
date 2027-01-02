#!/usr/bin/env python3
"""caps-m4row-enscan-threshold-k46-48-xcheck (2027-01-02, 0845z long-term lane)

Third-party independent xcheck of the published k=46..48 threshold kit
caps-m4row-enscan-threshold-k46-48-20270102 (K8510 provisional, 0745z
fast lane, commit 891f124a): first computation of the k=46/47/48
en_scan tables and the first live test of the K8500..K8508 row
k-1/k-2/k-3/k-4 closed-form theorem predictions beyond k <= 45.

Independent engine policy (sibling xcheck convention, same as the k38
xcheck 0610z lane): the published kit script is rerun for
byte-identity (X2) and imported ONLY for direct object comparison
(X4); every recomputed mathematical object goes through structurally
different code written for this kit:

  - NumL via the from-scratch integer-range product engine (T35
    xcheck lineage), NOT the published NumL_poly;
  - Q_k(a, .) via Lagrange interpolation of NumL/W at integer
    points (W = falling factorial evaluated directly), NOT the
    published polynomial division Q_of;
  - R_k / R_{k-1}' s-coefficients via direct binomial expansion of
    the substitution v = (a-(k-1)+s)/(k-1), NOT the published
    subst_lin;
  - a0(46)/a0(47)/a0(48) via an independent THRESH-FLIP
    power-comparison scan with minimality windows.

Layers:
  X1  artifacts: MANIFEST sha256 8/8, T35 engine blob pin, published
      report literals (status PASS, checks 5896/8075/8402/8729/4491,
      a0 175/180/184, NEXP 129/133/136, canonical base 173/178/182)
  X2  rerun: all five modes (val39, k46, k47, k48, bases46) rerun
      fresh-cold, stdout byte-identical to the published outputs
  X3  independent a0 scan (minimality-window power comparison)
  X4  independent construction spot-check: R_k and R_{k-1}'
      s-coefficients rebuilt at 6 a-values per k (k=46,47,48) and
      compared entry-by-entry against the kit builders imported for
      comparison only; integrality require()-checked
  X5  tamper: T1 tampered k46 report -> X1 sha mismatch detected;
      T2 tampered T35 engine -> P0 blob pin fails; T3 tampered k39
      reference -> val39 FAIL; originals re-verified byte-identical
      after all tamper runs (fail-closed restore check)

Usage:
  python3 xcheck_k46_48.py <k46_48_kit_dir> <repo_root> <k39_ref_json>

Fail-closed; the report is written with status "ALL PASS" only when
every layer passed.
"""
import hashlib
import importlib
import json
import shutil
import subprocess
import sys
import tempfile
from fractions import Fraction
from math import comb
from pathlib import Path

KS = (46, 47, 48)
T35_KIT = "caps-m4row-t35exact-20270102"
BLOB_SHA_T35 = "3f36104fef5db16957c966242804072d8c0546fe"
MODES = ("val39", "k46", "k47", "k48", "bases46")
EXPECTED_CHECKS = {"val39": 5896, "k46": 8075, "k47": 8402,
                   "k48": 8729, "bases46": 4491}
EXPECTED_A0 = {46: 175, 47: 180, 48: 184}
EXPECTED_NEXP = {46: 129, 47: 133, 48: 136}
EXPECTED_BASE = {46: 173, 47: 178, 48: 182}
# a-values for the X4 spot check per k: family-grid endpoints plus
# a0-neighborhood points outside the grid
A_SPOT = {46: [58, 59, 103, 104, 175, 178],
          47: [59, 60, 105, 106, 180, 183],
          48: [60, 61, 107, 108, 184, 187]}

CHECKS = {"n": 0}


class XError(Exception):
    pass


def require(cond, msg):
    CHECKS["n"] += 1
    if not cond:
        raise XError(msg)


def sha256_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


# ------------------------------------------------- independent engine ----
def NumL(a, t, v):
    N = t * (v + 1)
    tv = t * v
    pN4 = 1
    for x in range(N - a + 1, N - 3):
        pN4 *= x
    pN1 = 1
    for x in range(N - a + 1, N):
        pN1 *= x
    q4 = 1
    for x in range(tv - 3, tv + 1):
        q4 *= x
    q3 = 1
    for x in range(tv - 2, tv + 1):
        q3 *= x
    qa = 1
    for x in range(tv - a + 1, tv + 1):
        qa *= x
    qm = 1
    for x in range(tv - a + 2, tv + 1):
        qm *= x
    return (4 * pN4 * q4
            + 2 * (t - 1) * t * pN4 * q3
            - 2 * tv * pN1
            - (t - a) * t * pN1
            - 2 * qa
            - (t - 1) * t * qm)


def Wval(a, t, v):
    """W_poly(a,t) evaluated at v: prod_{m=0}^{a-t-1} (t*v - m).

    The published W_poly uses the factor [ -m, t ] = t*x - m (falling
    factorial in t*v, NOT in v).  Integer roots only at v = 0, so any
    integer v >= 1 is a safe interpolation node.
    """
    tv = t * v
    r = 1
    for m in range(0, a - t):
        r *= (tv - m)
    return r


def pmul(p, q):
    out = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def lagrange_coeffs(xs, ys):
    """Coefficients in v of the interpolating polynomial (Fractions)."""
    n = len(xs)
    poly = [Fraction(0)] * n
    for i in range(n):
        num = [Fraction(1)]
        denom = Fraction(1)
        for j in range(n):
            if j == i:
                continue
            num = pmul(num, [Fraction(-xs[j]), Fraction(1)])
            denom *= (xs[i] - xs[j])
        w = Fraction(ys[i]) / denom
        for c in range(len(num)):
            poly[c] += w * num[c]
    return poly


def Q_coeffs(a, t):
    """Q_t(a, .) coefficients in v by Lagrange interpolation of
    NumL/W at t integer points v >= a-t (W roots at 0..a-t-1)."""
    v0 = a - t
    xs = [v0 + j for j in range(t)]
    ys = []
    for v in xs:
        w = Wval(a, t, v)
        require(w != 0, "Q: W zero at interpolation node")
        ys.append(Fraction(NumL(a, t, v), w))
    return lagrange_coeffs(xs, ys)


def R_s_coeffs(a, k):
    """Integer s-coefficients of R_k(a,s) = (k-1)^(k-1) Q_k(a,(a-(k-1)+s)/(k-1)).

    Direct binomial expansion: (a-div+s)^i = sum_m comb(i,m) (a-div)^(i-m) s^m.
    """
    div = k - 1
    q = Q_coeffs(a, k)
    require(len(q) == k, "R: Q length %d != k" % len(q))
    out = [Fraction(0)] * k
    for i in range(k):
        c = q[i] * div ** (div - i)   # i <= k-1 = div always
        for m in range(i + 1):
            out[m] += c * comb(i, m) * (a - div) ** (i - m)
    for x in out:
        require(x.denominator == 1, "R: non-integer s-coefficient at a=%d" % a)
    return [int(x) for x in out]


def Rp_s_coeffs(a, k):
    """Integer s-coefficients of R_{k-1}'(a,s) =
    (k-1)^(k-1)(s+1) Q_{k-1}(a,(a-(k-1)+s)/(k-1))."""
    div = k - 1
    t = k - 1
    q = Q_coeffs(a, t)
    require(len(q) == t, "Rp: Q length %d != k-1" % len(q))
    T = [Fraction(0)] * k
    for i in range(t):
        c = q[i] * div ** (div - i)
        for m in range(i + 1):
            T[m] += c * comb(i, m) * (a - div) ** (i - m)
    for x in T:
        require(x.denominator == 1, "Rp: non-integer coefficient at a=%d" % a)
    out = [int(T[m]) + (int(T[m - 1]) if m >= 1 else 0) for m in range(k)]
    return out


def a0_mine(k, lo, hi):
    """Independent THRESH-FLIP scan with minimality window."""
    def ok(A):
        return (k ** (A - 2) <= (k - 1) ** (A - 1)
                and (k - 1) ** A < k ** (A - 1))
    first = None
    for A in range(lo, hi + 1):
        if ok(A):
            first = A
            break
    require(first is not None, "a0: none in window k=%d" % k)
    for A in range(lo, first):
        require(not ok(A), "a0: minimality broken k=%d A=%d" % (k, A))
    return first


# ------------------------------------------------------------ layers ----
def x1_artifacts(kit_dir, repo):
    man = (Path(kit_dir) / "MANIFEST.sha256").read_text()
    listed = {}
    for line in man.strip().splitlines():
        h, name = line.split()
        listed[name] = h
    files = ["README.md", "scripts/k46_48_scan.py",
             "output/val39_report.json", "output/k46_report.json",
             "output/k47_report.json", "output/k48_report.json",
             "output/bases46_report.json", "output/gaps_exact_report.json"]
    require(len(listed) == 8, "X1: manifest lists %d files" % len(listed))
    for rel in files:
        got = sha256_file(Path(kit_dir) / rel)
        require(got == listed[rel], "X1: sha256 mismatch for %s" % rel)
    sp = Path(repo) / ("research/experiments/%s/scripts/verify_t35exact.py" % T35_KIT)
    b = sp.read_bytes()
    blob = hashlib.sha1(b"blob %d\x00" % len(b) + b).hexdigest()
    require(blob == BLOB_SHA_T35, "X1: t35 blob %s != pin" % blob)
    # published report literals
    for mode in MODES:
        d = json.loads((Path(kit_dir) / ("output/%s_report.json" % mode)).read_text())
        require(d.get("status") == "PASS", "X1: %s status %s" % (mode, d.get("status")))
        require(d.get("checks") == EXPECTED_CHECKS[mode],
                "X1: %s checks %s != %d" % (mode, d.get("checks"), EXPECTED_CHECKS[mode]))
        if mode not in ("k46", "k47", "k48"):
            continue
        k = int(mode[1:])
        r = d["%s_results" % mode]
        require(r["a0"] == EXPECTED_A0[k], "X1: k%d a0 %s" % (k, r["a0"]))
        require(r["nexp"] == EXPECTED_NEXP[k], "X1: k%d nexp %s" % (k, r["nexp"]))
        require(r["canonical_base"] == EXPECTED_BASE[k],
                "X1: k%d canonical_base %s" % (k, r["canonical_base"]))
        require(r["first_pass_is_a0_minus_k"] is True,
                "X1: k%d first-pass law flag" % k)
    d39 = json.loads((Path(kit_dir) / "output/val39_report.json").read_text())
    require(d39.get("status") == "PASS", "X1: val39 status")
    require(d39.get("checks") == EXPECTED_CHECKS["val39"],
            "X1: val39 checks %s" % d39.get("checks"))
    return {"manifest_sha256": "8/8", "t35_blob_sha": "match",
            "report_literals": "PASS (5 modes, a0/NEXP/base/first-pass)"}


def x2_rerun(kit_dir, repo, k39_ref):
    res = {}
    for mode in MODES:
        cmd = [sys.executable, str(Path(kit_dir) / "scripts/k46_48_scan.py"),
               str(repo), mode]
        if mode == "val39":
            cmd.append(k39_ref)
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
        require(r.returncode == 0,
                "X2: %s rerun exit %d: %s" % (mode, r.returncode, r.stderr[-300:]))
        pub = (Path(kit_dir) / ("output/%s_report.json" % mode)).read_bytes()
        require(r.stdout.encode() == pub, "X2: %s rerun not byte-identical" % mode)
        res[mode] = "byte-identical (%d checks)" % EXPECTED_CHECKS[mode]
    return res


def x3_a0():
    out = {}
    for k in KS:
        a0 = a0_mine(k, k + 90, 2 * k + 110)
        require(a0 == EXPECTED_A0[k], "X3: a0(%d) %d != %d" % (k, a0, EXPECTED_A0[k]))
        out["a0_%d" % k] = a0
    out["note"] = ("independent THRESH-FLIP power scan with minimality "
                   "window; agrees with the published k46/k47/k48 reports")
    return out


def x4_construction(kit_dir, repo):
    sys.path.insert(0, str(Path(kit_dir) / "scripts"))
    try:
        kitmod = importlib.import_module("k46_48_scan")
    finally:
        sys.path.pop(0)
    M = kitmod.load_published(repo)
    n = 0
    per_k = {}
    for k in KS:
        P_fn, Sp_fn = kitmod.make_builders(M, k)
        for a in A_SPOT[k]:
            mine = R_s_coeffs(a, k)
            theirs = P_fn(a)
            require(mine == theirs, "X4: R_%d mismatch at a=%d" % (k, a))
            mine2 = Rp_s_coeffs(a, k)
            theirs2 = Sp_fn(a)
            require(mine2 == theirs2, "X4: R_%d' mismatch at a=%d" % (k - 1, a))
            n += 2
        per_k[k] = {"a_values": A_SPOT[k], "pairs_checked": len(A_SPOT[k]) * 2}
    return {"builder_spot_checks": n,
            "per_k": per_k,
            "independent_path": ("Lagrange-interpolated Q + binomial "
                                 "substitution (no Q_of/subst_lin); integrality "
                                 "require()-checked")}


def x5_tamper(kit_dir, repo, k39_ref):
    out = {}
    with tempfile.TemporaryDirectory() as td:
        # T1: tampered k46 report must fail the X1 sha256 layer
        bad = Path(td) / "k46_report.json"
        data = (Path(kit_dir) / "output/k46_report.json").read_bytes()
        bad.write_bytes(data.replace(b'"a0": 175', b'"a0": 176', 1))
        got = sha256_file(bad)
        man = (Path(kit_dir) / "MANIFEST.sha256").read_text()
        listed = {}
        for line in man.strip().splitlines():
            h, name = line.split()
            listed[name] = h
        require(got != listed["output/k46_report.json"],
                "T1: tampered report sha still matches manifest")
        out["T1_tampered_report_detected"] = True
        # T2: tampered T35 engine must fail the kit's P0 blob pin
        rep2 = Path(td) / "repo2"
        eng = "research/experiments/%s/scripts/verify_t35exact.py" % T35_KIT
        (rep2 / eng).parent.mkdir(parents=True)
        src = (Path(repo) / eng).read_text()
        (rep2 / eng).write_text(src.replace("def ", "def ", 1).replace("\n", "\n ", 1))
        r2 = subprocess.run([sys.executable, str(Path(kit_dir) / "scripts/k46_48_scan.py"),
                             str(rep2), "k46"], capture_output=True, text=True, timeout=600)
        require(r2.returncode != 0, "T2: tampered engine rerun exited 0")
        require("blob" in r2.stdout or "P0" in r2.stdout or "P0" in r2.stderr,
                "T2: tampered engine failure not a P0 blob failure")
        out["T2_tampered_engine_fail_closed"] = True
        # T3: tampered k39 reference table must fail the val39 mode
        badref = Path(td) / "threshold_k39_report.json"
        ref = json.loads(Path(k39_ref).read_text())
        mt = ref["model_table_39"]
        first_n = sorted(mt, key=int)[0]
        first_i = sorted(mt[first_n], key=int)[0]
        ref["model_table_39"][first_n][first_i] += 1
        badref.write_text(json.dumps(ref, indent=1))
        r3 = subprocess.run([sys.executable, str(Path(kit_dir) / "scripts/k46_48_scan.py"),
                             str(repo), "val39", str(badref)],
                            capture_output=True, text=True, timeout=600)
        require(r3.returncode != 0, "T3: tampered k39 ref rerun exited 0")
        require("k=39 table mismatch" in r3.stdout,
                "T3: tampered k39 ref did not FAIL with a table mismatch")
        out["T3_tampered_k39ref_fail_closed"] = True
    # restore check: originals untouched (sha256 against manifest)
    man = (Path(kit_dir) / "MANIFEST.sha256").read_text()
    listed = {}
    for line in man.strip().splitlines():
        h, name = line.split()
        listed[name] = h
    for rel in ["output/k46_report.json", "scripts/k46_48_scan.py", "README.md"]:
        require(sha256_file(Path(kit_dir) / rel) == listed[rel],
                "T5: original %s drifted during tamper runs" % rel)
    b = (Path(repo) / ("research/experiments/%s/scripts/verify_t35exact.py" % T35_KIT)).read_bytes()
    blob = hashlib.sha1(b"blob %d\x00" % len(b) + b).hexdigest()
    require(blob == BLOB_SHA_T35, "T5: engine drifted during tamper runs")
    out["restore_byte_identical"] = True
    return out


def main():
    if len(sys.argv) != 4:
        print("usage: xcheck_k46_48.py <k46_48_kit_dir> <repo_root> <k39_ref_json>")
        return 2
    kit_dir, repo, k39_ref = sys.argv[1], sys.argv[2], sys.argv[3]
    rep = {"kit": "caps-m4row-enscan-threshold-k46-48-xcheck-20270102",
           "target": "caps-m4row-enscan-threshold-k46-48-20270102 (K8510 provisional, 891f124a)",
           "lane": "0845z long-term lane, 2027-01-02",
           "status": None, "checks": 0}
    try:
        rep["X1_artifacts"] = x1_artifacts(kit_dir, repo)
        rep["X2_rerun"] = x2_rerun(kit_dir, repo, k39_ref)
        rep["X3_a0_independent"] = x3_a0()
        rep["X4_construction_independent"] = x4_construction(kit_dir, repo)
        rep["X5_tamper"] = x5_tamper(kit_dir, repo, k39_ref)
    except XError as e:
        rep["status"] = "FAIL"
        rep["error"] = str(e)
        rep["checks"] = CHECKS["n"]
        print(json.dumps(rep, indent=1, sort_keys=True))
        print("STATUS: FAIL (%d checks)" % CHECKS["n"], file=sys.stderr)
        return 1
    rep["status"] = "ALL PASS"
    rep["checks"] = CHECKS["n"]
    print(json.dumps(rep, indent=1, sort_keys=True))
    print("STATUS: ALL PASS (%d checks)" % CHECKS["n"], file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
