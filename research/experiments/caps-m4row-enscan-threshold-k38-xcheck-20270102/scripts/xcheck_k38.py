#!/usr/bin/env python3
"""caps-m4row-enscan-threshold-k38-xcheck (2027-01-02, 0610z long-term lane)

Third-party independent xcheck of the published k=38 threshold kit
caps-m4row-enscan-threshold-k38-20270102 (K8498, 0500z fast lane):
the first-ever k=38 en_scan table (two paths), a0(38)/a0(39)
re-derivation, ncP laws, jmax census, anatomy (first-ever
window-start stall, degenerate exit-missing pair), row-0 truncation
soundness, two-reading census and the first base-sensitivity study.

Independent engine policy (sibling xcheck convention): the published
kit script is rerun for byte-identity (X2) and imported ONLY for
direct object comparison (X4); every mathematical object is
recomputed through structurally different code written for this kit:

  - NumL via the from-scratch integer-range product engine (T35
    xcheck lineage), NOT the published NumL_poly;
  - Q_k(a, .) via Lagrange interpolation of NumL/W at integer
    points (W = falling factorial evaluated directly), NOT the
    published polynomial division Q_of;
  - R_39 / R_38' s-coefficients via direct binomial expansion of
    the substitution v = (a-38+s)/38, NOT the published subst_lin;
  - Newton coefficients via the binomial transform (sum formula),
    NOT the published forward-difference table;
  - the model/direct tables, jmax census and anatomy recomputed
    from these independent objects and compared entry-by-entry
    against the published report dumps;
  - a0 via an independent THRESH-FLIP power-comparison scan.

Usage:
  python3 xcheck_k38.py <k38_kit_dir> <repo_root>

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

K = 38
DIV = 37
BASE = 135
NWIN = (55, 100)
KIT = "caps-m4row-enscan-threshold-k38-20270102"
T35_KIT = "caps-m4row-t35exact-20270102"
BLOB_SHA_T35 = "3f36104fef5db16957c966242804072d8c0546fe"
EXPECTED = {
    "README.md": "a677a14866e1e13cfb9df224a38adca320b19157f0645245c554aee2e61819d3",
    "scripts/threshold_k38_scan.py": "2a8b3b87572eaa8e56317817ea64b1f7ea7062fb6c9dae382ed2eef193f486ee",
    "output/threshold_k38_report.json": "a5f4a6ae672354d2b808d9e080eb0d4a68bb18ef7264cb7678558aeac9f3e6d3",
}
RERUN_MD5 = "2170dcf28357d69c2d342c23fb6abd0a"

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

    NOTE: the published W_poly uses the factor [ -m, t ] = t*x - m
    (falling factorial in t*v, NOT in v).  Integer roots only at
    v = 0, so any integer v >= 1 is a safe interpolation node.
    """
    tv = t * v
    r = 1
    for m in range(0, a - t):
        r *= (tv - m)
    return r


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


def pmul(p, q):
    out = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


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
    """Integer s-coefficients of R_{k-1}'(a,s) = (k-1)^(k-1)(s+1) Q_{k-1}(a,(a-(k-1)+s)/(k-1))."""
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


def newton_binom(vals):
    n = len(vals)
    return [sum((-1) ** (j - i) * comb(j, i) * vals[i] for i in range(j + 1))
            for j in range(n)]


def nbad_of(nc):
    return sum(1 for c in nc if c < 0) + (1 if nc[0] <= 0 else 0)


def r_of(k, N):
    return Fraction(k ** (N - 1), (k - 1) ** N)


def a0_mine(k, lo, hi):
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
    name_map = {"README.md": "README.md",
                "scripts/threshold_k38_scan.py": "scripts/threshold_k38_scan.py",
                "output/threshold_k38_report.json": "output/threshold_k38_report.json"}
    for man_name, rel in name_map.items():
        exp = EXPECTED[rel]
        require(sha256_file(Path(kit_dir) / rel) == exp == listed.get(man_name),
                "X1: sha256 mismatch for %s" % rel)
    sp = Path(repo) / ("research/experiments/%s/scripts/verify_t35exact.py" % T35_KIT)
    b = sp.read_bytes()
    blob = hashlib.sha1(b"blob %d\x00" % len(b) + b).hexdigest()
    require(blob == BLOB_SHA_T35, "X1: t35 blob %s != pin" % blob)
    return {"manifest_sha256": "3/3", "t35_blob_sha": "match"}


def x2_rerun(kit_dir, repo):
    with tempfile.TemporaryDirectory() as td:
        script = Path(td) / "threshold_k38_scan.py"
        shutil.copy(Path(kit_dir) / "scripts/threshold_k38_scan.py", script)
        r = subprocess.run([sys.executable, str(script), str(repo)],
                           capture_output=True, text=True, timeout=600)
        require(r.returncode == 0, "X2: rerun exit %d: %s" % (r.returncode, r.stderr[-300:]))
        pub = Path(kit_dir) / "output/threshold_k38_report.json"
        require(r.stdout.encode() == pub.read_bytes(), "X2: rerun not byte-identical")
        m = md5_file(pub)
        require(m == RERUN_MD5, "X2: published report md5 %s" % m)
    return {"byte_identical": True, "md5": RERUN_MD5}


def x3_a0():
    a038 = a0_mine(38, 60, 150)
    a039 = a0_mine(39, 60, 155)
    require(a038 == 137, "X3: a0(38) %d != 137" % a038)
    require(a039 == 142, "X3: a0(39) %d != 142" % a039)
    return {"a0_38": 137, "a0_39": 142,
            "note": "independent THRESH-FLIP power scan; agrees with K8500 xcheck X11 literals"}


def x4_construction(kit_dir, repo, M, kitmod):
    # my builders vs the kit's builders (kit imported for comparison only)
    P_kit, Sp_kit = kitmod.make_builders(M, 38)
    apts = list(range(50, 89))
    spts = list(range(50, 88))
    require(apts == list(range(K + 12, 2 * K + 13)), "X4: apts shape")
    require(spts == list(range(K + 12, 2 * K + 12)), "X4: spts shape")
    n = 0
    for a in apts + [137, 138, 150, 165]:
        mine = R_s_coeffs(a, 38)
        theirs = P_kit(a)
        require(mine == theirs, "X4: R_38 mismatch at a=%d" % a)
        n += 1
    for a in spts + [137, 138, 150, 165]:
        mine = Rp_s_coeffs(a, 38)
        theirs = Sp_kit(a)
        require(mine == theirs, "X4: R_37' mismatch at a=%d" % a)
        n += 1
    # deg_a law from my own objects: P_0 lead nonzero at 40 pts, P_i (i>=1) deg <= 38
    Pv = {a: R_s_coeffs(a, 38) for a in apts}
    Sv = {a: Rp_s_coeffs(a, 38) for a in spts}
    famP_mine = [newton_binom([Pv[a][i] for a in apts]) for i in range(38)]
    famS_mine = [newton_binom([Sv[a][i] for a in spts]) for i in range(38)]
    require(famP_mine[0][38] != 0, "X4: my P_0 lead zero")
    for i in range(1, 38):
        require(famP_mine[i][38] == 0, "X4: my P_%d lead nonzero (deg)" % i)
    # cross-check my family Newton forms against the kit's famP/famS
    obj = kitmod.build_family(M, 38)
    for i in range(38):
        require(famP_mine[i] == obj["famP"][i], "X4: famP[%d] mismatch" % i)
        require(famS_mine[i] == obj["famS"][i], "X4: famS[%d] mismatch" % i)
        n += 1
    # ncP/ncS at base 140: mine (direct construction values) vs kit's
    EVAL = list(range(BASE, BASE + 38))
    ncP_mine = [newton_binom([Pv40(a)[i] for a in EVAL]) for i in range(38)]
    ncS_mine = [newton_binom([Sv39(a)[i] for a in EVAL]) for i in range(38)]
    _, ncP_kit, ncS_kit = kitmod.nc_forms(M, obj, BASE)
    for i in range(38):
        require(ncP_mine[i] == ncP_kit[i], "X4: ncP[%d] mismatch" % i)
        require(ncS_mine[i] == ncS_kit[i], "X4: ncS[%d] mismatch" % i)
        n += 1
    return {"builders_match": n, "famP_famS": "38+38 rows exact",
            "ncP_ncS_base135": "38+38 rows exact",
            "independent_path": "Lagrange-interpolated Q + binomial substitution (no Q_of/subst_lin)"}


_P_CACHE = {}
_S_CACHE = {}


def Pv40(a):
    if a not in _P_CACHE:
        _P_CACHE[a] = R_s_coeffs(a, 38)
    return _P_CACHE[a]


def Sv39(a):
    if a not in _S_CACHE:
        _S_CACHE[a] = Rp_s_coeffs(a, 38)
    return _S_CACHE[a]


def x5_tables(rep_pub):
    # my model table
    EVAL = list(range(BASE, BASE + 38))
    ncP = [newton_binom([Pv40(a)[i] for a in EVAL]) for i in range(38)]
    ncS = [newton_binom([Sv39(a)[i] for a in EVAL]) for i in range(38)]
    mt = {}
    for N in range(NWIN[0], NWIN[1]):
        r = r_of(38, N)
        bad = {}
        for i in range(38):
            s = [r * ncP[i][j] - ncS[i][j] for j in range(38)]
            nb = sum(1 for c in s if c < 0) + (1 if s[0] <= 0 else 0)
            if nb:
                bad[i] = nb
        mt[N] = bad
    # my direct table (independent: direct construction values, no families)
    dt = {}
    for N in range(NWIN[0], NWIN[1]):
        bad = {}
        for i in range(38):
            ev = [38 ** N * Pv40(a)[i] - 38 * 37 ** N * Sv39(a)[i]
                  for a in EVAL]
            nc = newton_binom(ev)
            nb = nbad_of(nc)
            if nb:
                bad[i] = nb
        dt[N] = bad
    mism = [N for N in mt if mt[N] != dt[N]]
    require(not mism, "X5: my model vs my direct mismatches at N=%s" % mism[:5])
    # compare against the published dump
    pub = rep_pub["model_table_38"]
    require(len(pub) == 45, "X5: published table has %d N" % len(pub))
    for N in range(NWIN[0], NWIN[1]):
        mine = {str(i): c for i, c in mt[N].items()}
        require(mine == pub[str(N)],
                "X5: table mismatch at N=%d" % N)
    nbad_total = sum(len(t) for t in mt.values())
    require(nbad_total == 688, "X5: bad entries %d != 688" % nbad_total)
    first = [N for N in range(55, 100) if not mt[N]]
    require(first == [99], "X5: first pass %s != [99]" % first[:3])
    require(99 == 137 - 38, "X5: first pass != a0-k")
    return {"model_table": "45/45 N exact match vs published dump",
            "two_path_mismatches": 0, "bad_entries": nbad_total,
            "first_pass": 99, "_mt": mt}


def x6_census_anatomy(rep_pub, mt):
    EVAL = list(range(BASE, BASE + 38))
    ncP = [newton_binom([Pv40(a)[i] for a in EVAL]) for i in range(38)]
    ncS = [newton_binom([Sv39(a)[i] for a in EVAL]) for i in range(38)]
    # jmax census
    cens = {}
    for i in range(38):
        ths = {j: Fraction(ncS[i][j], ncP[i][j])
               for j in range(38) if ncP[i][j] > 0}
        cens[i] = max(ths, key=lambda j: ths[j])
    pub_cens = {int(k): v for k, v in rep_pub["jmax_census_38"].items()}
    require(cens == pub_cens, "X6: jmax census mismatch")
    viol = [i for i in range(38) if cens[i] != 0]
    require(viol == list(range(23, 37)), "X6: violations %s" % viol)
    for i in viol:
        require(cens[i] == 38 - i, "X6: jmax != k-i at row %d" % i)
    # anatomy from my table
    ident = [N for N in range(55, 99) if mt[N] and mt[N] == mt.get(N + 1)]
    dev = [N for N in range(55, 99)
           if mt[N] and mt[N] != mt.get(N + 1)
           and sorted(mt[N]) == sorted(mt.get(N + 1, {}))]
    exits = {}
    for i in range(38):
        if mt[55].get(i):
            for N in range(56, 100):
                if not mt[N].get(i):
                    exits[i] = N
                    break
    ex = sorted(exits.values())
    gaps = [b - a for a, b in zip(ex, ex[1:])]
    dips = {}
    for i in exits:
        Nf = exits[i] - 1
        c = mt[Nf].get(i)
        if c is not None and c != 40 - i:
            dips["%d,%d" % (Nf, i)] = c
    a5 = rep_pub["a5_anatomy38"]
    require(a5["f55"] == min(mt[55]) == 12, "X6: f55")
    require(a5["identical_count"] == len(ident) == 14, "X6: identical stalls")
    require(a5["identical_stalls"] == ident, "X6: identical stall list")
    require(a5["deviant_count"] == len(dev) == 4, "X6: deviant count")
    require(a5["deviant_stalls"] == dev, "X6: deviant list")
    require({int(k): v for k, v in a5["exits"].items()} == exits, "X6: exits")
    require(a5["gaps"] == gaps, "X6: gaps")
    require(a5["start_gap"] == ex[0] - 55 == 2, "X6: start gap")
    pub_dips = a5["dips"]
    require(set(dips) == set(pub_dips), "X6: dip keys %s vs %s" % (dips, list(pub_dips)))
    for key, c in dips.items():
        i = int(key.split(",")[1])
        require(pub_dips[key]["count"] == c, "X6: dip count %s" % key)
        require(pub_dips[key]["depth"] == c - (40 - i), "X6: dip depth %s" % key)
        require(pub_dips[key]["at_exit_minus_1"] is True, "X6: dip exit-1 %s" % key)
    require(dips == {"62,14": 15, "67,16": 9, "85,26": 5, "89,29": 9},
            "X6: dip literals")
    # first-ever window-start stall: mt[55] == mt[56]
    require(mt[55] == mt[56], "X6: window-start stall N=55")
    # degenerate exit-missing pair: mt[97] == mt[98] == {37:3}, row 37 never exits
    require(mt[97] == {37: 3} and mt[98] == {37: 3}, "X6: degenerate pair")
    require(exits.get(37) == 99, "X6: degenerate pair row 37 exit != 99")
    # staircase rows 12..37 at N=55: count = 40-i
    for i in range(12, 38):
        require(mt[55].get(i) == 40 - i, "X6: staircase broken at i=%d" % i)
    # G6 soundness from my own leads
    apts = list(range(50, 89))
    spts = list(range(50, 88))
    Pv = {a: R_s_coeffs(a, 38) for a in apts}
    Sv = {a: Rp_s_coeffs(a, 38) for a in spts}
    LP = newton_binom([Pv[a][0] for a in apts])[38]
    LS = newton_binom([Sv[a][0] for a in spts])[37]
    require(LP > 37 * LS, "X6: LP <= 37*LS (soundness lemma)")
    require(LP.bit_length() == 349, "X6: LP bits %d" % LP.bit_length())
    require(LS.bit_length() == 342, "X6: LS bits %d" % LS.bit_length())
    return {"jmax_census": "38/38 exact", "anatomy": "exact (stalls/deviant/exits/gaps/dips)",
            "f55": 12, "window_start_stall": "N=55 (first ever)",
            "degenerate_pair": "mt[97]==mt[98]=={37:3}",
            "g6_LP_LS": "LP > 37*LS, 349/342 bits"}


def x7_tamper(kit_dir, repo, M, kitmod):
    found = {}
    # (1) flip a model-table entry in a report copy -> X5 detects
    with tempfile.TemporaryDirectory() as td:
        kit = Path(td) / "kit"
        shutil.copytree(kit_dir, kit)
        rp = kit / "output/threshold_k38_report.json"
        rep = json.loads(rp.read_text())
        rep["model_table_38"]["70"]["20"] = 99
        rp.write_text(json.dumps(rep, indent=1, sort_keys=True))
        try:
            x5_tables(rep)
            raise XError("X7: table tamper NOT detected")
        except XError as e:
            if "NOT detected" in str(e):
                raise
            found["model_table_flip"] = "detected"
        # (2) flip a0 in the report copy -> independent a0 rescan disagrees
        rep = json.loads(rp.read_text())
        del rep["model_table_38"]["70"]["20"]
        rep["p1_a0"]["a0_38"] = 138
        rp.write_text(json.dumps(rep, indent=1, sort_keys=True))
        require(rep["p1_a0"]["a0_38"] != a0_mine(38, 60, 150),
                "X7: a0 tamper NOT detected")
        found["a0_flip"] = "detected (independent a0 rescan disagrees)"
        # (3) flip jmax census -> X6 detects
        rep["p1_a0"]["a0_38"] = 137
        rep["jmax_census_38"]["23"] = 14
        rp.write_text(json.dumps(rep, indent=1, sort_keys=True))
        try:
            EVAL = list(range(BASE, BASE + 38))
            ncP = [newton_binom([Pv40(a)[i] for a in EVAL]) for i in range(38)]
            ncS = [newton_binom([Sv39(a)[i] for a in EVAL]) for i in range(38)]
            cens = {}
            for i in range(38):
                ths = {j: Fraction(ncS[i][j], ncP[i][j]) for j in range(38) if ncP[i][j] > 0}
                cens[i] = max(ths, key=lambda j: ths[j])
            pub = {int(k): v for k, v in rep["jmax_census_38"].items()}
            require(cens == pub, "X7: jmax tamper")
            raise XError("X7: census tamper NOT detected")
        except XError as e:
            if "NOT detected" in str(e):
                raise
            found["jmax_flip"] = "detected"
    # (4) T35 blob tamper -> published kit P0 exits 1
    with tempfile.TemporaryDirectory() as td:
        r2 = Path(td) / "repo"
        shutil.copytree(Path(repo) / "research", r2 / "research")
        sp = r2 / ("research/experiments/%s/scripts/verify_t35exact.py" % T35_KIT)
        sp.write_text(sp.read_text().replace("def newton_to_taylor(nc):", "def newton_to_taylor_(nc):", 1))
        script = Path(td) / "threshold_k38_scan.py"
        shutil.copy(Path(kit_dir) / "scripts/threshold_k38_scan.py", script)
        r = subprocess.run([sys.executable, str(script), str(r2)],
                           capture_output=True, text=True, timeout=600)
        require(r.returncode != 0, "X7: blob tamper NOT detected by kit P0")
        found["t35_blob_tamper"] = "detected (kit P0, exit %d)" % r.returncode
    return found


def main():
    kit_dir = sys.argv[1]
    repo = sys.argv[2]
    rep = {"kit": KIT + "-xcheck",
           "xcheck": "caps-m4row-enscan-threshold-k38 (K8498, kit " + KIT + ")",
           "xcheck_by": "independent long-term lane, 2027-01-02"}
    rep["x1_artifacts"] = x1_artifacts(kit_dir, repo)
    rep["x2_rerun"] = x2_rerun(kit_dir, repo)
    rep["x3_a0"] = x3_a0()

    # published engine + kit module (for object comparison only)
    sp = Path(repo) / ("research/experiments/%s/scripts/verify_t35exact.py" % T35_KIT)
    sys.path.insert(0, str(sp.parent))
    try:
        M = importlib.import_module("verify_t35exact")
    finally:
        sys.path.pop(0)
    ksp = Path(kit_dir) / "scripts"
    sys.path.insert(0, str(ksp))
    try:
        kitmod = importlib.import_module("threshold_k38_scan")
    finally:
        sys.path.pop(0)

    rep["x4_construction"] = x4_construction(kit_dir, repo, M, kitmod)
    rep_pub = json.loads((Path(kit_dir) / "output/threshold_k38_report.json").read_text())
    x5 = x5_tables(rep_pub)
    mt = x5.pop("_mt")
    rep["x5_tables"] = x5
    rep["x6_census_anatomy"] = x6_census_anatomy(rep_pub, mt)
    rep["x7_tamper"] = x7_tamper(kit_dir, repo, M, kitmod)
    rep["checks"] = CHECKS["n"]
    rep["status"] = "ALL PASS"
    out = Path(__file__).resolve().parent.parent / "output/xcheck_k38_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(rep, indent=1) + "\n")
    print("ALL PASS: 7 layers, %d checks, report %s" % (CHECKS["n"], out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
