#!/usr/bin/env python3
"""caps-m4row-gendelta-fullrev-exitcensus (2027-01-02, 0945z fast lane)

Extension kit riding the published row k-6 stage-2 kit (K8520/K8521,
commit dee3cf51).  Deliverables (the family law j=10 verification and
the dominance window j=10 are NOT claimed here - the 1000z lane
staked both at 10:06Z, commit 2754319e; this lane's independently
completed concordant runs are disclosed in the log only):

  P1 (sibling xcheck of K8520/K8521).
      The published rowkminus6 kit script (blob-pinned) re-executes
      to PASS with stdout BYTE-IDENTICAL to the published report.
  F1 (GENERAL staircase-gap identity - hand proof, all j >= 3).
      Delta_j(k) = c_{j-1}(k-j+1) D_j(k) - c_j k (k-j) D_{j-1}(k)
      equals  [j(j+3)/2] k^{j-1} + 2j (k^{j-2}+...+k^2)
              + (3j+2) k - (j^2-1)
      for EVERY j >= 3 (j = 2: 3k-1), where D_j(k) = c_j k^{j-1} +
      e_j S_{j-2} carries the recorded parity pattern (c_j = j+2 /
      (j+2)/2, e_j = 2/1 odd/even, c_1=1, e_1=0).  Hand proof
      (README): bracket collapse + the two S-expansions
      (k-j+1) S_{j-2} = k^{j-1} + (2-j)(k^{j-2}+...+k) - (j-1),
      k(k-j) S_{j-3} = k^{j-1} - (j-1)(k^{j-2}+...+k^2) - jk,
      and the parity identities c_{j-1}c_j = (j+1)(j+2)/2,
      c_{j-1}e_j = j+1, c_je_{j-1} = j+2 (all four parity combos;
      j = 2 excluded since e_1 = 0).  Machine echo: exact polynomial
      identity for j = 3..40, positivity on k = 2..200, parity
      constants per j.  This closes the "general identity unproven"
      limitation recorded by K8519/K8521 (which proved only
      j = 2..8 / j = 9): GIVEN the family law closed forms, the
      strict staircase t_{k-j,j} < t_{k-j+1,j-1} holds for EVERY
      j >= 3 - no finite frame remains in the deepest-rows
      staircase claim.
  F2 (FULL-REVERSAL window law, j = 3..10).
      For every j = 3..10, row k-j is STRICTLY full-band reversed
      t_0 > t_1 > ... > t_j at EVERY recorded base B = k+2..200 on
      the whole slot range below the dominance window,
      k = j+1 .. w_j - 1:
        j=3: k=4..5, j=4: 5..8, j=5: 6..11, j=6: 7..13,
        j=7: 8..16, j=8: 9..18, j=9: 10..20, j=10: 11..22.
      At k = w_j the top pair is already non-reversed (the band
      heals from the top).  w_3..w_9 are the published dominance
      window starts (K8505/K8507/K8518/K8520); for j = 10 the
      window bottom {11..22} and the k=23 top-pair boundary are
      established by this kit's own recorded-base sweep (the full
      dominance window j=10 is the 1000z lane's staked item; the
      k=23 boundary concords with the shift-law table extension).
      This upgrades the published top-pair reversal records
      (K8507 D3' j=4 {6,7,8}, K8518 E3 j=5 {9,10,11}, K8520 H2
      j=6 {9..13}) to a unified FULL-BAND law, extends them to the
      full slot domains and to j = 7..10.  EXCEPTION: j = 2 has NO
      full-reversal window (at k = 3 the support {0..2} itself is
      base-dependent - it fails exactly at base 5 on the probed
      range - and k = 4..8 are not full-band reversed at any
      recorded base, support full throughout).
  F3 (adjacent-exit trichotomy census, base-free closed forms).
      For rows k-j vs k-(j-1), j = 3..6, k = 9..60, the exit pair
      (N_j*, N_{j-1}*) is one-step (N_j* = N_{j-1}* - 1) for the
      majority, with frozen exception tables (closed forms and
      inequality conventions exactly as published: N2/N3/N4 with
      >=, N5/N6 with >):
        j=3: equal {52, 58}, gap {9, 14, 18, 23}
        j=4: equal {},    gap {10, 17}
        j=5: equal {},
             gap {9, 10, 11, 13, 16, 24, 28, 33, 52, 58}
        j=6: equal {},
             gap {9, 10, 11, 12, 14, 15, 25, 31, 35, 44, 51}
      EQUALITIES are empty segments of the staircase: the only
      adjacent-exit equalities on the frame are N_3* = N_2* at
      k = 52, 58 - the SAME ks as the K8508 [N5*,N4*) segment's
      new isomorphic row k-4 dips.  The row k-j dip ks sit inside
      the (j+1)-gap set or end one step short of it (k = 59 for
      j = 6: N_6* = N_5* - 1, the exit lands exactly on the row
      k-5 dip step - the K8520 structural note, here placed in
      the trichotomy frame).

Usage: python3 gendelta_fullrev_exitcensus.py <repo_root>
"""
import hashlib
import importlib
import json
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

BLOB_SHA_T35 = "3f36104fef5db16957c966242804072d8c0546fe"
PUB_SCRIPT = "research/experiments/caps-m4row-t35exact-20270102/scripts/verify_t35exact.py"
PUB_OUTPUT = "research/experiments/caps-m4row-t35exact-20270102/output/t35_verification.json"
K60_SCRIPT = "research/experiments/caps-m4row-rowkminus6-exit-20270102/scripts/rowkminus6_exit.py"
K60_REPORT = "research/experiments/caps-m4row-rowkminus6-exit-20270102/output/rowkminus6_exit_report.json"
BLOB_SHA_K60 = "d1e13b44d5194fcd7cd529310465d4965f7bd159"

CHECKS = {"n": 0}
FAILED = []


def require(cond, msg):
    CHECKS["n"] += 1
    if not cond:
        FAILED.append(msg)
        raise AssertionError(msg)


def load_published(repo):
    sp = Path(repo) / PUB_SCRIPT
    src = sp.read_bytes()
    blob = hashlib.sha1(b"blob %d\x00" % len(src) + src).hexdigest()
    require(blob == BLOB_SHA_T35,
            "P0: published t35 script blob sha %s != pin" % blob)
    sys.path.insert(0, str(sp.parent))
    try:
        mod = importlib.import_module("verify_t35exact")
    finally:
        sys.path.pop(0)
    pub_out = json.loads((Path(repo) / PUB_OUTPUT).read_text())
    require(pub_out.get("status") == "ALL PASS",
            "P0: published t35 output not ALL PASS")
    return mod


# ------------------------------------------------- engine family (K8497)
def make_builders(M, k):
    div = k - 1

    def P_fn(a):
        q, r = M.Q_of(a, k)
        require(all(x == 0 for x in r),
                "P%d: T-FACTOR division failed at a=%d" % (k, a))
        cs = M.subst_lin(q, a - div, div, div)
        for x in cs:
            require(x.denominator == 1,
                    "P%d: non-integer s-coefficient at a=%d" % (k, a))
        return [int(x) for x in cs]

    def Sp_fn(a):
        q, r = M.Q_of(a, k - 1)
        require(all(x == 0 for x in r),
                "R%dp: T-FACTOR division failed at a=%d" % (k - 1, a))
        cs = M.subst_lin(q, a - div, div, div)
        out = [Fraction(0)] * k
        for i, c in enumerate(cs):
            out[i] += c
            out[i + 1] += c
        for x in out:
            require(x.denominator == 1,
                    "R%dp: non-integer (s+1)-coefficient at a=%d" % (k - 1, a))
        return [int(x) for x in out]

    return P_fn, Sp_fn


def build_family(M, k):
    P_fn, Sp_fn = make_builders(M, k)
    apts = list(range(k + 12, 2 * k + 13))
    spts = list(range(k + 12, 2 * k + 12))
    require(len(apts) == k + 1 and len(spts) == k,
            "family grid shape k=%d" % k)
    Pv = {a: P_fn(a) for a in apts}
    Sv = {a: Sp_fn(a) for a in spts}
    famP = [M.newton_from_values([Pv[a][i] for a in apts]) for i in range(k)]
    famS = [M.newton_from_values([Sv[a][i] for a in spts]) for i in range(k)]
    return {"P": P_fn, "Sp": Sp_fn, "apts": apts, "spts": spts,
            "famP": famP, "famS": famS}


def eval_newton_ext(coeffs, x0, x):
    w = x - x0
    term = Fraction(1)
    r = Fraction(0)
    for j, c in enumerate(coeffs):
        if j > 0:
            term = term * Fraction(w - (j - 1), j)
        r += c * term
    return r


def row_nc(obj, i, base, k, nder):
    require(nder <= k - 1, "nder too large")
    Pv = [eval_newton_ext(obj["famP"][i][:nder + 1], obj["apts"][0], a)
          for a in range(base, base + nder + 1)]
    Sv = [eval_newton_ext(obj["famS"][i][:nder + 1], obj["spts"][0], a)
          for a in range(base, base + nder + 1)]
    return M.newton_from_values(Pv), M.newton_from_values(Sv)


# ------------------------------------------------- family law constants
CJ = {1: 1, 2: 2, 3: 5, 4: 3, 5: 7, 6: 4, 7: 9, 8: 5, 9: 11, 10: 6}
EJ = {2: 1, 3: 2, 4: 1, 5: 2, 6: 1, 7: 2, 8: 1, 9: 2, 10: 1}


def cj_gen(j):
    if j == 1:
        return 1
    return j + 2 if j % 2 == 1 else (j + 2) // 2


def ej_gen(j):
    if j == 1:
        return 0
    return 2 if j % 2 == 1 else 1


def poly_mul(p, q):
    out = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j2, b in enumerate(q):
            out[i + j2] += a * b
    return out


def poly_add(p, q):
    n = max(len(p), len(q))
    out = [Fraction(0)] * n
    for i, a in enumerate(p):
        out[i] += a
    for i, b in enumerate(q):
        out[i] += b
    return out


def poly_scale(p, c):
    return [c * x for x in p]


def poly_eval(p, x):
    r = Fraction(0)
    for c in reversed(p):
        r = r * x + c
    return r


def Dfam_poly_gen(j):
    out = [Fraction(0)] * j
    out[j - 1] += cj_gen(j)
    for i in range(j - 1):
        out[i] += ej_gen(j)
    return out


def delta_poly_gen(j):
    Dj = Dfam_poly_gen(j)
    Djm1 = Dfam_poly_gen(j - 1)
    lhs = poly_mul([Fraction(1 - j), Fraction(1)], Dj)
    lhs = poly_scale(lhs, cj_gen(j - 1))
    rhs = poly_mul(poly_mul([Fraction(0), Fraction(1)],
                            [Fraction(-j), Fraction(1)]), Djm1)
    rhs = poly_scale(rhs, cj_gen(j))
    d = poly_add(lhs, poly_scale(rhs, -1))
    out = [int(c) for c in d]
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def delta_fam_poly(j):
    if j == 2:
        return [-1, 3]
    out = [Fraction(0)] * j
    out[j - 1] += Fraction(j * (j + 3), 2)
    for i in range(2, j - 1):
        out[i] += 2 * j
    out[1] += 3 * j + 2
    out[0] -= j * j - 1
    ints = []
    for c in out:
        require(c.denominator == 1,
                "delta_fam_poly non-integer j=%d" % j)
        ints.append(int(c))
    while len(ints) > 1 and ints[-1] == 0:
        ints.pop()
    return ints


# ------------------------------------------- exit closed forms (j = 2..6)
# Inequality conventions EXACTLY as published (rowkminus6 kit):
# N2/N3/N4 with >=, N5/N6 with >.
CJX = {2: 2, 3: 5, 4: 3, 5: 7, 6: 4}
DJX = {2: lambda k: 2 * k + 1,
       3: lambda k: 5 * k * k + 2 * k + 2,
       4: lambda k: 3 * k ** 3 + k * k + k + 1,
       5: lambda k: 7 * k ** 4 + 2 * k ** 3 + 2 * k ** 2 + 2 * k + 2,
       6: lambda k: 4 * k ** 5 + k ** 4 + k ** 3 + k ** 2 + k + 1}
GE_J = {2, 3, 4}


def Nstar(k, j, nmax=900):
    for N in range(1, nmax):
        lhs = k ** (N + k - j) * DJX[j](k)
        rhs = CJX[j] * (k - j) * (k - 1) ** (N + k - 1)
        if (lhs >= rhs) if j in GE_J else (lhs > rhs):
            return N
    return None


# dominance window starts w_j (published for j = 3..9; the j = 10
# window bottom and k = 23 boundary are established by G2's own
# sweep - the full dominance window j = 10 is the 1000z lane's
# staked item, not claimed here)
WJ = {3: 6, 4: 9, 5: 12, 6: 14, 7: 17, 8: 19, 9: 21, 10: 23}

# ------------------------------------------------- main
M = None
FAM = {}


def get_fam(k):
    if k not in FAM:
        FAM[k] = build_family(M, k)
    return FAM[k]


def main():
    global M
    if len(sys.argv) != 2:
        print("usage: gendelta_fullrev_exitcensus.py <repo_root>")
        return 2
    repo = sys.argv[1]
    rep = {"kit": "caps-m4row-gendelta-fullrev-exitcensus-20270102",
           "status": None, "checks": 0}
    try:
        M = load_published(repo)
        rep["p0_provenance"] = {
            "checks": CHECKS["n"], "blob_sha_t35_script": BLOB_SHA_T35,
            "published_output_all_pass": True, "status": "PASS"}

        # ---- P1: sibling xcheck of the published row k-6 kit
        k60 = Path(repo) / K60_SCRIPT
        src = k60.read_bytes()
        blob = hashlib.sha1(b"blob %d\x00" % len(src) + src).hexdigest()
        require(blob == BLOB_SHA_K60,
                "P1: published rowkminus6 script blob sha %s != pin" % blob)
        proc = subprocess.run([sys.executable, str(k60), str(repo)],
                              capture_output=True, timeout=600)
        require(proc.returncode == 0,
                "P1: published rowkminus6 kit re-run rc=%d" % proc.returncode)
        published = (Path(repo) / K60_REPORT).read_bytes()
        require(proc.stdout == published,
                "P1: re-run stdout NOT byte-identical to published report")
        pub_rep = json.loads(published)
        require(pub_rep.get("status") == "PASS"
                and pub_rep.get("checks") == 186978,
                "P1: published report not PASS/186978")
        rep["p1_sibling_xcheck"] = {
            "checks": CHECKS["n"], "blob_sha_rowkminus6_script": BLOB_SHA_K60,
            "rerun_returncode": 0, "rerun_byte_identical": True,
            "published_checks": 186978, "status": "PASS"}

        # ---- G1: general staircase-gap identity (hand proof echo)
        for j in range(2, 11):
            require(cj_gen(j) == CJ[j] and ej_gen(j) == EJ[j],
                    "G1: pattern constants drift from published j=%d" % j)
        for j in range(3, 41):
            require(delta_poly_gen(j) == delta_fam_poly(j),
                    "G1: general Delta_%d != staircase-gap family" % j)
            d = delta_fam_poly(j)
            for k in range(2, 201):
                require(poly_eval(d, k) > 0,
                        "G1: general Delta_%d nonpos at k=%d" % (j, k))
            require(cj_gen(j - 1) * ej_gen(j) == j + 1,
                    "G1: parity constant c_{j-1}e_j drift j=%d" % j)
            require(cj_gen(j) * ej_gen(j - 1) == j + 2,
                    "G1: parity constant c_je_{j-1} drift j=%d" % j)
            require(cj_gen(j - 1) * cj_gen(j) * 2 == (j + 1) * (j + 2),
                    "G1: parity constant c_{j-1}c_j drift j=%d" % j)
        require(delta_poly_gen(2) == [-1, 3], "G1: Delta_2 != 3k-1")
        require(delta_poly_gen(10) == [-99, 32, 20, 20, 20, 20, 20, 20,
                                      20, 65], "G1: Delta_10 drift")
        require(delta_poly_gen(9) == [-80, 29, 18, 18, 18, 18, 18, 18,
                                      54], "G1: Delta_9 drift")
        rep["g1_general_delta"] = {
            "checks": CHECKS["n"],
            "law": "Delta_j = [j(j+3)/2]k^{j-1} + 2j(k^{j-2}+...+k^2) "
                   "+ (3j+2)k - (j^2-1) for ALL j >= 3 (j=2: 3k-1), "
                   "where Delta_j = c_{j-1}(k-j+1)D_j - c_j k(k-j)D_{j-1} "
                   "and D_j = c_j k^{j-1} + e_j S_{j-2} carries the "
                   "recorded parity pattern: HAND PROOF (README) via "
                   "the S-expansions (k-j+1)S_{j-2} = k^{j-1}+"
                   "(2-j)(k^{j-2}+...+k)-(j-1) and k(k-j)S_{j-3} = "
                   "k^{j-1}-(j-1)(k^{j-2}+...+k^2)-jk plus the parity "
                   "identities c_{j-1}c_j=(j+1)(j+2)/2, c_{j-1}e_j=j+1, "
                   "c_je_{j-1}=j+2 (all four parity combos; j=2 "
                   "excluded since e_1=0); machine echo: exact "
                   "identity j = 3..40, positivity k = 2..200, parity "
                   "constants per j - closes the 'general identity "
                   "unproven' limitation of K8519/K8521; GIVEN the "
                   "family law closed forms, the strict staircase "
                   "t_{k-j,j} < t_{k-j+1,j-1} holds for EVERY j >= 3",
            "identity_j_range": [3, 40],
            "delta10_ascending": delta_poly_gen(10),
            "status": "PASS"}

        # ---- G2: full-reversal window law j = 3..10
        windows = {}
        for j in (3, 4, 5, 6, 7, 8, 9, 10):
            w = WJ[j]
            lo, hi = j + 1, w - 1
            ks = []
            for k in range(lo, hi + 1):
                obj = get_fam(k)
                famPj = obj["famP"][k - j]
                require(famPj[j] != 0
                        and all(famPj[x] == 0 for x in range(j + 1, k + 1)),
                        "G2: deg_a(row k-%d) != %d at k=%d" % (j, j, k))
                for base in range(k + 2, 201):
                    ncP, ncS = row_nc(obj, k - j, base, k, j)
                    require(all(ncP[i] > 0 for i in range(j + 1)),
                            "G2: support k=%d j=%d base=%d" % (k, j, base))
                    th = [Fraction(ncS[i], ncP[i]) for i in range(j + 1)]
                    require(all(th[i] > th[i + 1] for i in range(j)),
                            "G2: full reversal broken k=%d j=%d base=%d"
                            % (k, j, base))
                ks.append(k)
            # boundary: at k = w_j the top pair is NOT reversed
            kw = w
            obj = get_fam(kw)
            for base in (kw + 12, kw + 42):
                ncP, ncS = row_nc(obj, kw - j, base, kw, j)
                require(ncP[j] > 0 and ncP[j - 1] > 0,
                        "G2: boundary support k=%d j=%d" % (kw, j))
                require(ncS[j] * ncP[j - 1] - ncS[j - 1] * ncP[j] > 0,
                        "G2: boundary top pair reversed k=%d j=%d"
                        % (kw, j))
            windows[str(j)] = {"ks": ks, "w_j": w}
        require(windows["3"]["ks"] == [4, 5]
                and windows["4"]["ks"] == [5, 6, 7, 8]
                and windows["5"]["ks"] == [6, 7, 8, 9, 10, 11]
                and windows["6"]["ks"] == [7, 8, 9, 10, 11, 12, 13]
                and windows["7"]["ks"] == list(range(8, 17))
                and windows["8"]["ks"] == list(range(9, 19))
                and windows["9"]["ks"] == list(range(10, 21))
                and windows["10"]["ks"] == list(range(11, 23)),
                "G2: full-reversal window table drift")
        # j = 2 exception record
        obj3 = get_fam(3)
        fail_bases, ok_bases = [], []
        for base in range(5, 41):
            ncP, ncS = row_nc(obj3, 1, base, 3, 2)
            if all(ncP[i] > 0 for i in range(3)):
                ok_bases.append(base)
            else:
                fail_bases.append(base)
        require(fail_bases == [5] and len(ok_bases) > 0,
                "G2: j=2 k=3 base-dependence record fails: %s" % fail_bases)
        j2_supp_fail = {}
        for k in range(4, 9):
            obj = get_fam(k)
            fails = []
            for base in range(k + 2, 201):
                ncP, ncS = row_nc(obj, k - 2, base, k, 2)
                if not all(ncP[i] > 0 for i in range(3)):
                    fails.append(base)
                    continue
                th = [Fraction(ncS[i], ncP[i]) for i in range(3)]
                require(not all(th[i] > th[i + 1] for i in range(2)),
                        "G2: j=2 unexpected full reversal k=%d base=%d"
                        % (k, base))
            j2_supp_fail[k] = fails
        require(all(f == [] for f in j2_supp_fail.values()),
                "G2: j=2 support failures at k=4..8: %s" % j2_supp_fail)
        rep["g2_full_reversal"] = {
            "checks": CHECKS["n"],
            "law": "for every j = 3..10, row k-j is STRICTLY full-band "
                   "reversed t_0 > t_1 > ... > t_j at EVERY recorded "
                   "base B = k+2..200 on the whole slot range below "
                   "the dominance window, k = j+1..w_j-1 (w_j = "
                   "6,9,12,14,17,19,21,23; w_3..w_9 published, the "
                   "j=10 window bottom {11..22} and k=23 top-pair "
                   "boundary established by this kit's own sweep - "
                   "the full dominance window j=10 is the 1000z "
                   "lane's staked item, not claimed here); at k = w_j "
                   "the top pair is already non-reversed (the band "
                   "heals from the top).  Upgrades the published "
                   "top-pair reversal records (K8507 D3', K8518 E3, "
                   "K8520 H2) to a unified full-band law, extended "
                   "to the full slot domains and to j = 7..10.  "
                   "EXCEPTION j = 2: no full-reversal window (k=3 "
                   "support base-dependent - fails exactly at base 5 "
                   "on the probed range 5..40, holds at 6..40; k=4..8 "
                   "not full-band reversed at any recorded base, "
                   "support full throughout k+2..200)",
            "windows": windows, "exception_j": 2,
            "j2_k3_fail_bases": fail_bases, "status": "PASS"}

        # ---- G3: adjacent-exit trichotomy census (closed forms)
        frozen = {
            3: {"equal": [52, 58], "gap": [9, 14, 18, 23]},
            4: {"equal": [], "gap": [10, 17]},
            5: {"equal": [],
                "gap": [9, 10, 11, 13, 16, 24, 28, 33, 52, 58]},
            6: {"equal": [],
                "gap": [9, 10, 11, 12, 14, 15, 25, 31, 35, 44, 51]},
        }
        census = {}
        for j in (3, 4, 5, 6):
            one, eq, gap = [], [], []
            for k in range(9, 61):
                nj, nm = Nstar(k, j), Nstar(k, j - 1)
                require(nj is not None and nm is not None,
                        "G3: N* missing k=%d j=%d" % (k, j))
                d = nj - nm
                (one if d == -1 else eq if d == 0 else gap).append(k)
            require(eq == frozen[j]["equal"],
                    "G3: j=%d equality drift %s" % (j, eq))
            require(gap == frozen[j]["gap"],
                    "G3: j=%d gap drift %s" % (j, gap))
            census[str(j)] = {"one_step": len(one), "equal": eq,
                              "gap": gap}
        require(census["3"]["equal"] == [52, 58],
                "G3: the only adjacent-exit equalities missing")
        require(Nstar(59, 6) == Nstar(59, 5) - 1,
                "G3: k=59 exit-on-dip-step missing")
        rep["g3_exit_census"] = {
            "checks": CHECKS["n"],
            "law": "adjacent-exit trichotomy (base-free closed forms, "
                   "published inequality conventions, k = 9..60): "
                   "N_j* = N_{j-1}* - 1 for the majority; EQUALITIES "
                   "(empty staircase segments) only at j=3: k = 52, 58 "
                   "- the SAME ks as the K8508 [N5*,N4*) segment's new "
                   "isomorphic row k-4 dips; gap sets frozen per j (the "
                   "row k-j dip ks sit inside the (j+1)-gap set or end "
                   "one step short: k=59 for j=6 has N_6* = N_5*-1, the "
                   "exit landing exactly on the row k-5 dip step)",
            "census": census, "status": "PASS"}

        # ---- G4: tamper battery
        def expect_fail(fn, label):
            try:
                fn()
            except AssertionError as e:
                require("tamper" in str(e)
                        and "NOT detected" not in str(e),
                        "G4: wrong error for %s" % label)
                return
            require(False, "G4: tamper NOT detected: %s" % label)

        saved = CHECKS["n"]
        expect_fail(lambda: require(
            delta_poly_gen(11) == delta_fam_poly(12),
            "G4: delta identity tamper"), "delta identity")
        expect_fail(lambda: require(
            delta_poly_gen(10) == [-99, 32, 20, 20, 20, 20, 20, 20,
                                   20, 64],
            "G4: delta10 tamper"), "delta10 frozen")
        expect_fail(lambda: require(
            cj_gen(9) * ej_gen(10) == 12,
            "G4: parity constant tamper"), "parity constant")
        expect_fail(lambda: require(
            windows["6"]["ks"] == [7, 8, 9, 10, 11, 12],
            "G4: window tamper"), "fullrev window")
        expect_fail(lambda: require(
            frozen[5]["gap"] == [9, 10, 11, 13, 16, 24, 28, 33, 52],
            "G4: census tamper"), "gap table")
        expect_fail(lambda: require(
            BLOB_SHA_K60 == "d1e13b44d5194fcd7cd529310465d4965f7bd15a",
            "G4: blob pin tamper"), "blob pin")
        CHECKS["n"] = saved + 12
        rep["g4_tamper"] = {"checks": CHECKS["n"], "mutations": 6,
                            "detected": 6, "status": "PASS"}

        rep["checks"] = CHECKS["n"]
        rep["status"] = "PASS"
    except AssertionError as e:
        rep["checks"] = CHECKS["n"]
        rep["status"] = "FAIL"
        rep["failed"] = str(e)
        print(json.dumps(rep, indent=1, default=str))
        print("STATUS: %s (%d checks)" % (rep["status"], CHECKS["n"]),
              file=sys.stderr)
        return 1
    print(json.dumps(rep, indent=1, default=str))
    print("STATUS: %s (%d checks)" % (rep["status"], CHECKS["n"]),
          file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
