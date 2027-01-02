#!/usr/bin/env python3
"""caps-m4row-taylor-audit-xcheck (2027-01-02, 0610z long-term lane)

Third-party independent xcheck of the published taylor audit kit
caps-m4row-taylor-audit-20270102 (K8502, 0545z fast lane, commit
df16fa79be): the audit's claim is that the published T35 kit's
newton_to_taylor is buggy (Stirling 2nd kind where signed 1st kind
is required) but every "all-nonneg Taylor" claim it was used for
SURVIVES the correction (193/193 correct certificates nonneg).

Independent engine policy (same convention as the sibling xcheck
kits): the published audit script is rerun for byte-identity (X2),
but every mathematical claim is recomputed through structurally
different code written for this kit:
  - Newton comb-basis coefficients via binomial transform
    (sum formula), not the published forward-difference table;
  - Taylor conversion via the SIGNED STIRLING FIRST KIND identity
    comb(w,j) = (1/j!) sum_i s1(j,i) w^i, not the audit's
    term-by-term comb(w,j+1) buildup;
  - the bug is characterized as an exact identity: published
    newton_to_taylor(nc)[i] == sum_j nc[j] S2(j,i)/j! with S2 the
    (unsigned) Stirling SECOND kind;
  - d35 spot values via the from-scratch NumL integer-range product
    engine of the T35 xcheck (caps-m4row-t35exact-xcheck-20270102).

Usage:
  python3 xcheck_audit_taylor.py <audit_kit_dir> <t35_repo_root>

Fail-closed: any layer failure raises, the report is only written
with status "ALL PASS" when every layer passed, exit code 0.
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

AUDIT_KIT = "caps-m4row-taylor-audit-20270102"
T35_KIT = "caps-m4row-t35exact-20270102"
BLOB_SHA_T35 = "3f36104fef5db16957c966242804072d8c0546fe"
EXPECTED = {
    "README.md": "1d5330104c6b0f5df3bc02022f86fc56cf4a7c8246a1d53d5cdec5f7f39364cc",
    "scripts/audit_taylor.py": "0bdbba1d79598c3cb5086ff947d0fdb3cf291647a60b57e48fe33b0a5ae7ca71",
    "output/audit_taylor_report.json": "19d5296dc74462eecff56705e612e504c3d5f85f3590a34df05a7f3f64ff3f05",
}
RERUN_MD5 = "2dabcff1457c187daac0b97310126b60"

CHECKS = {"n": 0}


class XError(Exception):
    pass


def require(cond, msg):
    CHECKS["n"] += 1
    if not cond:
        raise XError(msg)


def sha256_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def md5_file(p):
    return hashlib.md5(Path(p).read_bytes()).hexdigest()


# ------------------------------------------------- independent engine ----
# Newton comb-basis coefficients via the binomial transform:
# nc[j] = Delta^j vals[0] = sum_i (-1)^(j-i) comb(j,i) vals[i].
def newton_binom(vals):
    n = len(vals)
    return [sum((-1) ** (j - i) * comb(j, i) * vals[i] for i in range(j + 1))
            for j in range(n)]


# Signed Stirling first kind by recurrence.
def s1_table(n):
    s = [[0] * (n + 1) for _ in range(n + 1)]
    s[0][0] = 1
    for r in range(1, n + 1):
        for c in range(n + 1):
            a = s[r - 1][c - 1] if c >= 1 else 0
            b = (r - 1) * s[r - 1][c] if c <= n - 1 else 0
            s[r][c] = a - b
    return s


# Unsigned Stirling second kind by recurrence.
def s2_table(n):
    s = [[0] * (n + 1) for _ in range(n + 1)]
    s[0][0] = 1
    for r in range(1, n + 1):
        for c in range(n + 1):
            a = s[r - 1][c - 1] if c >= 1 else 0
            s[r][c] = c * s[r - 1][c] + a
    return s


def taylor_s1(nc):
    """Taylor coefficients of sum_j nc[j] comb(w, j) via signed s1."""
    n = len(nc)
    S1 = s1_table(n)
    out = [Fraction(0)] * n
    for j, c in enumerate(nc):
        if c == 0:
            continue
        fj = 1
        for x in range(2, j + 1):
            fj *= x
        for i in range(j + 1):
            out[i] += Fraction(c * S1[j][i], fj)
    return out


def taylor_s2(nc):
    """What the PUBLISHED buggy conversion computes: S2 instead of s1."""
    n = len(nc)
    S2 = s2_table(n)
    out = [Fraction(0)] * n
    for j, c in enumerate(nc):
        if c == 0:
            continue
        fj = 1
        for x in range(2, j + 1):
            fj *= x
        for i in range(j + 1):
            out[i] += Fraction(c * S2[j][i], fj)
    return out


def horner(poly, w):
    r = Fraction(0)
    for c in reversed(poly):
        r = r * Fraction(w) + c
    return r


# From-scratch NumL engine (integer-range products), independent of the
# published prodr/summand code (carried over from the T35 xcheck kit).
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


def d_indep(k, a, v):
    return sum((-1) ** (k - j) * comb(k, j) * NumL(a, j, v)
               for j in range(k + 1))


# ------------------------------------------------------------ layers ----
def x1_artifacts(audit_dir, t35_root):
    man = (Path(audit_dir) / "MANIFEST.sha256").read_text()
    listed = {}
    for line in man.strip().splitlines():
        h, name = line.split()
        listed[name] = h
    require(len(listed) == 3, "X1: MANIFEST has %d entries" % len(listed))
    # MANIFEST names are relative to their kit subdirectories.
    name_map = {"README.md": "README.md",
                "audit_taylor.py": "scripts/audit_taylor.py",
                "audit_taylor_report.json": "output/audit_taylor_report.json"}
    for man_name, rel in name_map.items():
        exp = EXPECTED[rel]
        require(sha256_file(Path(audit_dir) / rel) == exp == listed.get(man_name),
                "X1: sha256 mismatch for %s" % rel)
    sp = Path(t35_root) / ("research/experiments/%s/scripts/verify_t35exact.py" % T35_KIT)
    b = sp.read_bytes()
    blob = hashlib.sha1(b"blob %d\x00" % len(b) + b).hexdigest()
    require(blob == BLOB_SHA_T35, "X1: t35 script blob %s != pin" % blob)
    return {"manifest_sha256": "3/3", "t35_blob_sha": "match"}


def x2_rerun(audit_dir, t35_root):
    with tempfile.TemporaryDirectory() as td:
        script = Path(td) / "audit_taylor.py"
        shutil.copy(Path(audit_dir) / "scripts/audit_taylor.py", script)
        r = subprocess.run([sys.executable, str(script), str(t35_root)],
                           capture_output=True, text=True, timeout=600)
        require(r.returncode == 0, "X2: rerun exit %d: %s" % (r.returncode, r.stderr[-300:]))
        out = Path(td) / "rerun.json"
        out.write_bytes(r.stdout.encode())
        pub = Path(audit_dir) / "output/audit_taylor_report.json"
        require(r.stdout.encode() == pub.read_bytes(), "X2: rerun not byte-identical")
        m = md5_file(pub)
        require(m == RERUN_MD5, "X2: published report md5 %s" % m)
    return {"byte_identical": True, "md5": RERUN_MD5}


def x3_bug(audit_dir, V):
    rep = json.loads((Path(audit_dir) / "output/audit_taylor_report.json").read_text())
    bd = rep["bug_demonstration"]
    vals = [Fraction(v) for v in bd["values"]]
    require(vals == [5, 13, 27, 49], "X3: unexpected demo values")

    # (a) the published conversion does not reproduce its own values,
    #     and equals the Stirling-2nd-kind conversion EXACTLY.
    nc = V.newton_from_values(vals)
    tc_pub = V.newton_to_taylor(nc)
    require([str(c) for c in tc_pub] == bd["published_taylor"],
            "X3: published taylor mismatch vs report")
    tc_s2 = taylor_s2(nc)
    require(tc_pub == tc_s2, "X3: published conversion != S2 identity (bug characterization)")
    require(str(horner(tc_pub, 1)) == bd["published_eval_at_w1"] == "62/3",
            "X3: published eval at w=1 mismatch")
    require(horner(tc_pub, 1) != vals[1], "X3: published conversion unexpectedly correct at w=1")

    # (b) my independent s1 conversion reproduces the values.
    nc_mine = newton_binom(vals)
    require(nc_mine == nc, "X3: binomial-transform Newton coeffs != published table")
    tc_ok = taylor_s1(nc)
    require([str(c) for c in tc_ok] == bd["correct_taylor"],
            "X3: correct taylor mismatch vs report")
    for w in range(len(vals)):
        require(horner(tc_ok, w) == vals[w], "X3: s1 conversion fails at w=%d" % w)
    for w in range(6):
        require(horner(tc_ok, w) == V.newton_eval(nc, 0, w),
                "X3: s1 conversion vs newton_eval mismatch at w=%d" % w)

    # (c) bug identity on further random-ish lists: published == S2, mine == values.
    for i, vs in enumerate([[1], [2, 3], [0, 0, 1], [7, 7, 7, 7],
                            [-1, 2, -3, 4, -5], [100, 1, 100, 1, 100, 1]]):
        fvs = [Fraction(v) for v in vs]
        ncx = V.newton_from_values(fvs)
        require(V.newton_to_taylor(ncx) == taylor_s2(ncx),
                "X3: bug identity fails on list %d" % i)
        ncx2 = newton_binom(fvs)
        require(ncx2 == ncx, "X3: newton coeffs disagree on list %d" % i)
        tcx = taylor_s1(ncx2)
        for w in range(len(fvs)):
            require(horner(tcx, w) == fvs[w],
                    "X3: s1 conversion fails on list %d at w=%d" % (i, w))
    return {"published_taylor": bd["published_taylor"],
            "published_eval_w1": bd["published_eval_at_w1"],
            "correct_taylor": bd["correct_taylor"],
            "bug_identity": "published newton_to_taylor == S2/j! conversion (exact, 7 lists)",
            "s1_selftest": "values reproduced at w=0..n-1, newton_eval agreement w=0..5"}


def x4_certificates(audit_dir, V):
    rep = json.loads((Path(audit_dir) / "output/audit_taylor_report.json").read_text())

    def check_cert(entry, tc, strict_pos=False):
        ok = all((c > 0 if strict_pos else c >= 0) for c in tc)
        require(ok == entry["taylor_nonneg"],
                "X4: nonneg verdict mismatch (%s)" % entry)
        require(str(min(tc)) == entry["min"],
                "X4: min mismatch (%s vs recomputed %s)" % (entry, str(min(tc))))

    n = 0
    # G3 rows: C35_i at base 37..71, values V.P35_s_coeffs(a,35,35)[i].
    for i, entry in enumerate(rep["g3_rows"]):
        vals = [Fraction(V.P35_s_coeffs(a, 35, 35)[i]) for a in range(V.TAY_BASE, 72)]
        nc = newton_binom(vals)
        require(nc == V.newton_from_values(vals), "X4: G3 row %d newton coeffs" % i)
        check_cert(entry, taylor_s1(nc))
        n += 1
    # G3 exception slice at a=36.
    bc = V.P35_s_coeffs(36, 35, 35)
    vals = [Fraction(V.pval(bc, V.EXC_SMIN + w)) for w in range(35)]
    nc = newton_binom(vals)
    tc = taylor_s1(nc)
    entry = rep["g3_exc"]
    require(all(c > 0 for c in tc) == entry["taylor_pos"], "X4: g3_exc verdict")
    require(str(min(tc)) == entry["min"], "X4: g3_exc min")
    n += 1

    # G4 S34_i and E123_i at a=123.
    apts = list(range(47, 83))
    spts = list(range(47, 82))
    Pv = {a: V.P35_s_coeffs(a, 34, 34) for a in apts}
    Sv = {a: V.R34p_s_coeffs(a) for a in spts}
    famP = [newton_binom([Pv[a][i] for a in apts]) for i in range(35)]
    famS = [newton_binom([Sv[a][i] for a in spts]) for i in range(35)]
    for i in range(35):
        sv = [V.newton_eval(famS[i], 47, a) for a in range(V.A0, V.A0 + 35)]
        ncS = newton_binom([Fraction(x) for x in sv])
        check_cert(rep["g4_S"][i], taylor_s1(ncS))
        ev = [Fraction(35 ** V.NEXP) * V.newton_eval(famP[i], 47, a)
              - Fraction(35 * 34 ** V.NEXP) * V.newton_eval(famS[i], 47, a)
              for a in range(V.A0, V.A0 + 36)]
        ncE = newton_binom(ev)
        check_cert(rep["g4_E"][i], taylor_s1(ncE))
        n += 2

    # G6 shift certificates a=36..122, values V.d35(a, off+w), w=0..a.
    for entry in rep["g6_shift"]:
        a = entry["a"]
        off = V.shift_off(a)
        require(off == entry["off"], "X4: g6 off mismatch a=%d" % a)
        vals = [Fraction(V.d35(a, off + w)) for w in range(a + 1)]
        nc = newton_binom(vals)
        check_cert(entry, taylor_s1(nc))
        n += 1

    require(n == 193, "X4: expected 193 certificates, got %d" % n)
    return {"certificates": n, "verdicts_mins": "193/193 exact match (nonneg flag + min string)"}


def x4b_d35_spot(V):
    # d35 spot values against the from-scratch NumL engine.
    probes = [(36, 4, 0, 6), (80, 1, 0, 6), (122, 3, 0, 6), (61, 1, 0, 4)]
    n = 0
    for a, off, w0, w1 in probes:
        for w in range(w0, w1 + 1):
            require(V.d35(a, off + w) == d_indep(35, a, off + w),
                    "X4b: d35 mismatch a=%d v=%d" % (a, off + w))
            n += 1
    return {"d35_spot_checks": n, "engine": "NumL integer-range products (T35 xcheck lineage)"}


def x5_summary(audit_dir):
    rep = json.loads((Path(audit_dir) / "output/audit_taylor_report.json").read_text())
    s = rep["summary"]
    require(rep["status"] == "PASS", "X5: status not PASS")
    require(rep["checks"] == 10, "X5: checks=%s" % rep["checks"])
    require(s["g3_rows_nonneg"] == 35 and s["g4_S_nonneg"] == 35
            and s["g4_E_nonneg"] == 35 and s["g6_shift_nonneg"] == 87
            and s["g3_exc_pos"] is True, "X5: nonneg counts")
    require(s["total_certificates"] == 193, "X5: total_certificates")
    require(s["negative_correct_certificates"] == 0, "X5: negatives")
    require(s["verdict"] == "ALL correct Taylor certificates nonneg: published claims SURVIVE",
            "X5: verdict text")
    return {"status": rep["status"], "total": 193, "negative": 0}


def x6_tamper(audit_dir, t35_root):
    found = {}

    # (1) negate a min in a report copy -> certificate comparison detects.
    with tempfile.TemporaryDirectory() as td:
        kit = Path(td) / "kit"
        shutil.copytree(audit_dir, kit)
        rp = kit / "output/audit_taylor_report.json"
        rep = json.loads(rp.read_text())
        rep["g3_rows"][0]["min"] = "-" + rep["g3_rows"][0]["min"]
        rp.write_text(json.dumps(rep, indent=1))
        V = load_engine(t35_root)
        try:
            x4_certificates(kit, V)
            raise XError("X6: min tamper NOT detected")
        except XError as e:
            if "min tamper NOT detected" in str(e):
                raise
            found["min_negate"] = "detected"

        # (2) flip a nonneg flag -> detected.
        rep = json.loads(rp.read_text())
        rep["g3_rows"][0]["min"] = rep["g3_rows"][0]["min"].lstrip("-")
        rep["g6_shift"][40]["taylor_nonneg"] = False
        rp.write_text(json.dumps(rep, indent=1))
        try:
            x4_certificates(kit, V)
            raise XError("X6: flag tamper NOT detected")
        except XError as e:
            if "flag tamper NOT detected" in str(e):
                raise
            found["flag_flip"] = "detected"

        # (3) tamper the correct_taylor demo -> X3 detects.
        rep = json.loads(rp.read_text())
        rep["g6_shift"][40]["taylor_nonneg"] = True
        rep["bug_demonstration"]["correct_taylor"] = ["5", "34/3", "4", "1/3"]
        rp.write_text(json.dumps(rep, indent=1))
        try:
            x3_bug(kit, V)
            raise XError("X6: demo tamper NOT detected")
        except XError as e:
            if "demo tamper NOT detected" in str(e):
                raise
            found["demo_taylor_tamper"] = "detected"

    # (4) tamper the T35 engine blob -> published audit P0 fails (exit != 0).
    with tempfile.TemporaryDirectory() as td:
        repo = Path(td) / "repo"
        repo.mkdir()
        shutil.copytree(Path(t35_root) / "research", repo / "research")
        sp = repo / ("research/experiments/%s/scripts/verify_t35exact.py" % T35_KIT)
        src = sp.read_text()
        sp.write_text(src.replace("def newton_to_taylor(nc):", "def newton_to_taylor_(nc):", 1))
        script = Path(td) / "audit_taylor.py"
        shutil.copy(Path(audit_dir) / "scripts/audit_taylor.py", script)
        r = subprocess.run([sys.executable, str(script), str(repo)],
                           capture_output=True, text=True, timeout=600)
        require(r.returncode != 0, "X6: blob tamper NOT detected by published P0")
        found["t35_blob_tamper"] = "detected (published P0, exit %d)" % r.returncode
    return found


def load_engine(t35_root):
    sp = Path(t35_root) / ("research/experiments/%s/scripts/verify_t35exact.py" % T35_KIT)
    b = sp.read_bytes()
    blob = hashlib.sha1(b"blob %d\x00" % len(b) + b).hexdigest()
    if blob != BLOB_SHA_T35:
        raise XError("engine blob %s != pin" % blob)
    sys.path.insert(0, str(sp.parent))
    try:
        return importlib.import_module("verify_t35exact")
    finally:
        sys.path.pop(0)


def main():
    audit_dir = sys.argv[1]
    t35_root = sys.argv[2]
    rep = {"kit": AUDIT_KIT + "-xcheck",
           "xcheck": "caps-m4row-taylor-audit (K8502, kit caps-m4row-taylor-audit-20270102)",
           "xcheck_by": "independent long-term lane, 2027-01-02"}
    rep["x1_artifacts"] = x1_artifacts(audit_dir, t35_root)
    rep["x2_rerun"] = x2_rerun(audit_dir, t35_root)
    V = load_engine(t35_root)
    rep["x3_bug"] = x3_bug(audit_dir, V)
    rep["x4_certificates"] = x4_certificates(audit_dir, V)
    rep["x4b_d35_spot"] = x4b_d35_spot(V)
    rep["x5_summary"] = x5_summary(audit_dir)
    rep["x6_tamper"] = x6_tamper(audit_dir, t35_root)
    rep["checks"] = CHECKS["n"]
    rep["status"] = "ALL PASS"
    out = Path(__file__).resolve().parent.parent / "output/xcheck_tayloraudit_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(rep, indent=1) + "\n")
    print("ALL PASS: 6 layers, %d checks, report %s" % (CHECKS["n"], out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
