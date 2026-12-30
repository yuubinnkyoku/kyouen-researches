#!/usr/bin/env python3
"""CAPS w=3 universal below-Phi(3) winner map kit
(kit caps-winnermap-universal-20261230, fast lane 2026-12-30).

HEADLINE THEOREM (all w=3, ALL q, engine level):

  UWM (universal winner map). For every j >= 2, in block j = [q*_{j-1}, q*_j)
  the below-Phi(3) winner is
      B(2,2)      on [q*_{j-1}, cross(j+2))
      B(j+2,1)    on [cross(j+2), q*_j)
  with the explicit closed forms (K8160 Theorem 1)
      q*_j     = 2^j (2j+3)   + floor(j(j-1)/4)          (all j >= 1)
      cross(j+2) = 2^j (2j+1) + floor(j(j-1)/4)         (all j >= 2)
  and rung (j+2,1) = profile (t-j-2, t-1, t) exceeding Phi(3) iff q >= q*_j.

  This removes the "q <= 4.1e22" ceiling of K8159: the winner map is now
  explicit for ALL q. Assembly (no new per-row machinery needed):
    (i)  engine value identity num_jk = A P/Q - (jk+3),
         Delta_jk = A P/Q - (jk-3) for ALL (t, jk)  [G1b all-jk symbolic
         identity theorem, K8145; re-verified self-contained here, WM1];
    (ii) universal dichotomy (K8160 Theorem 4): num <= -1 on [jk, t*),
         num >= 2 on [t*, inf); Delta <= -2 on [jk, tc), Delta >= 2 on
         [tc, inf); decisive integers t* = q*_{jk-2} - 1, tc = cross(jk) - 1
         by the closed form (K8160 Theorem 1);
    (iii) engine convention (K8062): rung (jk,1) exceeds Phi(3) iff
         num >= 2 (definition level);
    (iv) K8069 BT assembly (universal): below-Phi(3) tier =
         max{L, B(2,2)} with L the highest rung below Phi(3); in block j
         the rung (j+1,1) exceeds (by (ii)+(iii) at q >= q*_{j-1}) and
         (j+2,1) is below (q < q*_j), so L = B(j+2,1) (ladder monotonicity
         K8053/K8069); the B(j+2,1) vs B(2,2) comparison is the Delta
         dichotomy (ii): B(2,2) wins iff q < cross(j+2);
    (v)  block membership (NEW, elementary, universal):
         cross(j+2) - q*_{j-1} = 2^{j-1}(2j+1) + D_j,
         D_j = floor(j(j-1)/4) - floor((j-1)(j-2)/4) >= floor((j-1)/2) >= 0
         (floor subadditivity: floor(x+y) >= floor(x)+floor(y) with
         x = (j-1)(j-2)/4, y = (j-1)/2), hence >= 10 > 0 for j >= 2, and
         cross(j+2) < q*_j trivially (difference 2^{j+1} > 0).

CORRIGENDUM (recorded): the K8159 kit README block sentence had the two
winner sides swapped ("ladder B(j+2,1) on [q*_{j-1}, cross(j+2)), main
diagonal B(2,2) on [cross(j+2), q*_j)"). The correct assignment (B(2,2)
left, ladder right) follows from the Delta dichotomy sign, matches the
K8151 item body ("B(2,2) が [q*_{j-1}, cross(j+2)) を、ラダー B(j+2,1) が
[cross(j+2), q*_j) を担う") and the K8069 assembly, and is confirmed here
by exhaustive direct engine scan of blocks 2..8 (every q) plus edge
samples of blocks 9..12 (WM5). The K8159 item scope and all its gates are
unaffected (G7 only checked that cross lies strictly inside the block).

GATES (fail-closed; stdlib + sympy for the symbolic tie):
  WM1  G1b all-jk symbolic identity, re-verified self-contained
       (num = A P/Q - (jk+3), Delta = A P/Q - (jk-3) for ALL (t, jk)).
  WM2  engine identity samples at the NEW rows jk = 71..500
       (t = jk+1 .. jk+8, both families, exact Fractions): engine value
       == algebra value. Extends the engine tie beyond the published
       band jk <= 70 (K8151/K8155/K8159 tied jk <= 70 per row; CF7/CF9
       of K8160 tied jk = 4..10 at the decisive integers).
  WM3  decisive-integer sign checks jk = 71..500 (both families,
       product form, exact bigint): P(t*-1) <= 0 < P(t*), P(jk) < 0,
       t* / tc equal to the closed forms (K8160 CF2 re-run on the new
       band, self-contained).
  WM4  block structure j = 2..1000 (O(1) each): cross identity
       cross(j+2) = q*_j - 2^{j+1}, membership q*_{j-1} <= cross < q*_j,
       the exact decomposition cross - q*_{j-1} = 2^{j-1}(2j+1) + D_j with
       D_j >= floor((j-1)/2) (universal certificate by floor
       subadditivity), diff >= 10, strict monotonicity and growth > 2.
  WM5  exhaustive engine winner scan, blocks 2..8 (EVERY q in each
       block; candidates: rungs (j+1,1), (j+2,1), (j+3,1) and B(2,2)
       with the below-Phi(3) filter; expected winner B(2,2) left of
       cross(j+2), B(j+2,1) right) + block boundary checks (rung (j+1,1)
       exceeds, rung (j+2,1) below, at every q) + B(2,2) below Phi(3) at
       every q + edge samples of blocks 9..12 (q in {q*_{j-1}, cross-1,
       cross, q*_j - 1}).
  WM6  engine dichotomy at the decisive integers jk = 4..14 (direct
       engine values): num(t*-1) <= -1, num(t*) >= 2, Delta(tc-1) <= -2,
       Delta(tc) >= 2. Extends K8160 CF7/CF9 (jk = 4..10) to jk = 14.
  WM7  published regression: q*_j j = 1..68 (engine band), cross jk =
       4..70, K8089 root rows jk = 23..60 vs the closed forms.
  WM8  offset identity by closed form, jk = 4..502:
       cross(jk) = q*_{jk-2} - 2^{jk-1} (exact arithmetic; the closed-
       form counterpart of the published engine offset band jk = 5..70).

Checkpoint design: WM2/WM3/WM5/WM6 records are appended to
output/winnermap_checkpoint.json; --max-seconds N splits the run.
All gates fail-closed.
"""
import json
import os
import sys
import time
from fractions import Fraction
from math import comb as _math_comb
from math import floor as _floor

import sympy as sp
from sympy.functions.combinatorial.factorials import FallingFactorial as FF

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "..", "output")
os.makedirs(OUT_DIR, exist_ok=True)
CKPT = os.path.join(OUT_DIR, "winnermap_checkpoint.json")
FINAL = os.path.join(OUT_DIR, "winnermap_verification.json")

MAX_SECONDS = 240.0
if "--max-seconds" in sys.argv:
    MAX_SECONDS = float(sys.argv[sys.argv.index("--max-seconds") + 1])
t_start = time.time()

fails = []


def gate(name, ok, detail=""):
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {name} ({detail})", flush=True)
    if not ok:
        fails.append(name)


def time_left():
    return time.time() - t_start < MAX_SECONDS


# ---------------- engine (as in K8062/K8145/K8159/K8160 kits) ----------------
def raw_S(p, q):
    tv = q - 1
    k = sum(p)
    D = [r for r in p if r <= tv - 1]
    h = sum(1 for r in p if r == tv)
    caps = sum(2 * _math_comb(k - ri, tv) + ri * _math_comb(k - ri, tv - 1) - 2 * h for ri in D)
    return caps + sum(D)


def Phi3(tv):
    return 2 * _math_comb(2 * tv - 2, tv) + (tv - 1) * _math_comb(2 * tv - 2, tv - 1) + (tv - 1)


def defic_profile(x, y, q, w=3):
    tv = q - 1
    return tuple(sorted([tv - x, tv - y] + [tv] * (w - 2)))


# ---------------- closed forms (K8160 Theorem 1) ----------------
def qstar_cf(j):
    return 2 ** j * (2 * j + 3) + (j * (j - 1)) // 4


def cross_cf(jk):
    j = jk - 2
    return 2 ** j * (2 * j + 1) + (j * (j - 1)) // 4


def tstar_cf(jk):
    return qstar_cf(jk - 2) - 1


def tc_cf(jk):
    return cross_cf(jk) - 1


# ---------------- product form P (K8080/K8146) and Q ----------------
def product_form_P(jk, family, t):
    n = jk - 2
    half = (n + 1) // 2
    fl = n // 2
    FFp = 1
    for k in range(fl):
        FFp *= (t - half - 1 - k)
    quad = t * t + t - 2 * n - 2
    b1 = (1 - 2 * jk) if family == "num" else (3 - 2 * jk)
    B = b1 * t + (jk + 2)
    O = 1
    for i in range(1, fl + 1):
        O *= (2 * t - 2 * i - 1)
    return FFp * quad + (2 ** half) * B * O


def Q_eval(jk, t):
    n = jk - 2
    half = (n + 1) // 2
    Qv = 2 ** half * (t - 1)
    for i in range(1, n // 2 + 1):
        Qv *= (2 * t - 2 * i - 1)
    return Qv


# ---------------- published tables (verbatim from K8160 kit) ----------------
QSTAR_PUB = {1: 10, 2: 28, 3: 73, 4: 179, 5: 421, 6: 967, 7: 2186, 8: 4878,
             9: 10770, 10: 23574, 11: 51227, 12: 110625, 13: 237607,
             14: 507949, 15: 1081396, 16: 2293820,
             17: 4849732, 18: 10223692, 19: 21495893, 20: 45088863,
             21: 94371945, 22: 197132403, 23: 411041918, 24: 855638154,
             25: 1778385046, 26: 3690987682, 27: 7650410671, 28: 15837692093,
             29: 32749125835, 30: 67645735129, 31: 139586437352,
             32: 287762809080, 33: 592705487112, 34: 1219770712344,
             35: 2508260901161, 36: 5153960755515, 37: 10582799417677,
             38: 21715354648927, 39: 44530220925298, 40: 91259465105798,
             41: 186916976722330, 42: 382630046466478, 43: 782852278976963,
             44: 1600888930042329, 45: 3272146604261871, 46: 6685030696878597,
             47: 13651536370467356, 48: 27866022694355508,
             49: 56857945295553100, 50: 115967690404790884,
             51: 236438980436951677, 52: 481885160128643735,
             53: 981784718766768817, 54: 1999598234552500939,
             55: 4071254063142929126, 56: 8286623314361713410,
             57: 16861477004875137822, 58: 34299414762053698362,
             59: 69751751028714242903, 60: 141809345066642178933,
             61: 288230376151711744915, 62: 585684124340278264753,
             63: 1189814992754266080208, 64: 2416523473655951262704,
             65: 4906833923606740730896, 66: 9961241799803157873712,
             67: 20217631504785668572241, 68: 41025558819930042795123}
CROSS_PUB = {4: 20, 5: 57, 6: 147, 7: 357, 8: 839, 9: 1930, 10: 4366,
             11: 9746, 12: 21526, 13: 47131, 14: 102433, 15: 221223,
             16: 475181, 17: 1015860, 18: 2162748,
             19: 4587588, 20: 9699404, 21: 20447317, 22: 42991711,
             23: 90177641, 24: 188743795, 25: 394264702, 26: 822083722,
             27: 1711276182, 28: 3556769954, 29: 7381975215,
             30: 15300821181, 31: 31675384011, 32: 65498251481,
             33: 135291470056, 34: 279172874488, 35: 575525617928,
             36: 1185410973976, 37: 2439541424425, 38: 5016521802043,
             39: 10307921510733, 40: 21165598835039, 41: 43430709297522,
             42: 89060441850246, 43: 182518930211226, 44: 373833953444270,
             45: 765260092932547, 46: 1565704557953497,
             47: 3201777860084207, 48: 6544293208523269,
             49: 13370061393756700, 50: 27303072740934196,
             51: 55732045388710476, 52: 113715890591105636,
             53: 231935380809581181, 54: 472877960873902743,
             55: 963770320257286833, 56: 1963569437533536971,
             57: 3999196469105001190, 58: 8142508126285857538,
             59: 16573246628723426078, 60: 33722954009750274874,
             61: 68598829524107395927, 62: 139503502057428484981,
             63: 283618690133284357011, 64: 576460752303423488945,
             65: 1171368248680556528592, 66: 2379629985508532159472,
             67: 4833046947311902524432, 68: 9813667847213481460784,
             69: 19922483599606315746385, 70: 40435263009571337143411}
# K8089 root-level rows jk=23..60: (ceil(r_n), ceil(r_c))
K8089_ROOT = {23: (94371944, 90177640), 24: (197132402, 188743794),
              25: (411041917, 394264701), 26: (855638153, 822083721),
              27: (1778385045, 1711276181), 28: (3690987681, 3556769953),
              29: (7650410670, 7381975214), 30: (15837692092, 15300821180),
              31: (32749125834, 31675384010), 32: (67645735128, 65498251480),
              33: (139586437351, 135291470055), 34: (287762809079, 279172874487),
              35: (592705487111, 575525617927), 36: (1219770712343, 1185410973975),
              37: (2508260901160, 2439541424424), 38: (5153960755514, 5016521802042),
              39: (10582799417676, 10307921510732), 40: (21715354648926, 21165598835038),
              41: (44530220925297, 43430709297521), 42: (91259465105797, 89060441850245),
              43: (186916976722329, 182518930211225), 44: (382630046466477, 373833953444269),
              45: (782852278976962, 765260092932546), 46: (1600888930042328, 1565704557953496),
              47: (3272146604261870, 3201777860084206), 48: (6685030696878596, 6544293208523268),
              49: (13651536370467355, 13370061393756699), 50: (27866022694355507, 27303072740934195),
              51: (56857945295553099, 55732045388710475), 52: (115967690404790883, 113715890591105635),
              53: (236438980436951676, 231935380809581180), 54: (481885160128643734, 472877960873902742),
              55: (981784718766768816, 963770320257286832), 56: (1999598234552500938, 1963569437533536970),
              57: (4071254063142929125, 3999196469105001189), 58: (8286623314361713409, 8142508126285857537),
              59: (16861477004875137821, 16573246628723426077), 60: (34299414762053698361, 33722954009750274873)}


JK_NEW_LO, JK_NEW_HI = 71, 500   # new band: rows past the published engine band
WM5_BLOCKS = range(2, 9)          # exhaustive winner scan blocks 2..8
WM5_EDGE_BLOCKS = range(9, 13)    # edge-sample blocks 9..12

# ---------------- checkpoint ----------------
if os.path.exists(CKPT):
    with open(CKPT) as f:
        CK = json.load(f)
else:
    CK = {"g1b": None, "wm2": {}, "wm3": {}, "wm5": {}, "wm5_edge": {}, "wm6": {}}


def save_ck():
    with open(CKPT, "w") as f:
        json.dump(CK, f)


# ---------------- WM1: G1b all-jk symbolic identity (self-contained) ----------
def wm1_g1b():
    if CK["g1b"] is not None:
        return CK["g1b"]
    res = {"checked": 0, "bad": 0}
    t_sym = sp.symbols('t', integer=True, positive=True)
    j_sym = sp.symbols('j', integer=True, positive=True)
    n_sym = j_sym - 2
    A_g = sp.gamma(2 * t_sym - 1) / (sp.gamma(t_sym - 1) * sp.gamma(t_sym + 1))

    def binom_g(N, K):
        return sp.gamma(N + 1) / (sp.gamma(K + 1) * sp.gamma(N - K + 1))

    rawS_j = (2 * binom_g(2 * t_sym - 1, t_sym) + (t_sym - j_sym) * binom_g(2 * t_sym - 1, t_sym - 1)
              + 2 * binom_g(2 * t_sym - j_sym, t_sym)
              + (t_sym - 1) * binom_g(2 * t_sym - j_sym, t_sym - 1) - 4 + (2 * t_sym - j_sym - 1))
    Phi3x2 = 4 * A_g + 2 * t_sym * A_g + 2 * t_sym - 2
    rawS_2 = (2 * (2 * binom_g(2 * t_sym - 2, t_sym) + (t_sym - 2) * binom_g(2 * t_sym - 2, t_sym - 1) - 2)
              + (2 * t_sym - 4))
    R_num_g = (2 * (2 * t_sym - 1) / (t_sym - 1) + (t_sym - j_sym) * (2 * t_sym - 1) / (t_sym - 1)
               + 2 * FF(t_sym - 2, n_sym) / FF(2 * t_sym - 2, n_sym)
               + t_sym * FF(t_sym - 1, n_sym) / FF(2 * t_sym - 2, n_sym) - (4 + 2 * t_sym))
    R_cross_g = (-2 + (6 - t_sym - j_sym) * t_sym / (t_sym - 1) + (t_sym - j_sym)
                 + 2 * FF(t_sym - 2, n_sym) / FF(2 * t_sym - 2, n_sym)
                 + (t_sym - 1) * t_sym * FF(t_sym - 2, n_sym - 1) / FF(2 * t_sym - 2, n_sym))
    L5s = sp.simplify(binom_g(2 * t_sym - j_sym, t_sym)
                      - A_g * FF(t_sym - 2, n_sym).rewrite(sp.gamma)
                      / FF(2 * t_sym - 2, n_sym).rewrite(sp.gamma))
    if L5s == 0:
        l5_ok = True
    elif isinstance(L5s, sp.Piecewise):
        l5_ok = any(sp.simplify(e) == 0 and c == (t_sym >= 2)
                    for e, c in L5s.args)
    else:
        l5_ok = False
    res["checked"] += 1
    if not l5_ok:
        res["bad"] += 1
        print("WM1 L5 fail", flush=True)
    L6s = sp.simplify(binom_g(2 * t_sym - j_sym, t_sym - 1)
                      - A_g * t_sym * FF(t_sym - 1, n_sym).rewrite(sp.gamma)
                      / ((t_sym - 1) * FF(2 * t_sym - 2, n_sym).rewrite(sp.gamma)))
    res["checked"] += 1
    if L6s != 0:
        res["bad"] += 1
        print("WM1 L6 fail", flush=True)
    comp_num = sp.simplify(A_g * R_num_g - (j_sym + 3) - (rawS_j - Phi3x2))
    comp_cross = sp.simplify(A_g * R_cross_g - (j_sym - 3) - (rawS_j - rawS_2))
    res["checked"] += 2
    if comp_num != 0:
        res["bad"] += 1
        print("WM1 num composition fail", flush=True)
    if comp_cross != 0:
        res["bad"] += 1
        print("WM1 cross composition fail", flush=True)
    CK["g1b"] = res
    save_ck()
    return res


# ---------------- WM2: engine identity samples jk=71..500 ----------------
def wm2_row(jk):
    rec = {"checks": 0, "bad": 0}
    for tv in range(jk + 1, jk + 9):
        q_ = tv + 1
        A = _math_comb(2 * tv - 2, tv - 2)
        S_jk1 = raw_S(defic_profile(jk, 1, q_, 3), q_)
        S_22 = raw_S(defic_profile(2, 2, q_, 3), q_)
        num_eng = S_jk1 - 2 * Phi3(tv)
        d_eng = S_jk1 - S_22
        v1 = Fraction(A) * Fraction(product_form_P(jk, "num", tv), Q_eval(jk, tv)) - (jk + 3)
        v2 = Fraction(A) * Fraction(product_form_P(jk, "cross", tv), Q_eval(jk, tv)) - (jk - 3)
        rec["checks"] += 2
        if v1 != num_eng:
            rec["bad"] += 1
            print("WM2 num identity fail", jk, tv, flush=True)
        if v2 != d_eng:
            rec["bad"] += 1
            print("WM2 cross identity fail", jk, tv, flush=True)
    return rec


# ---------------- WM3: decisive-integer sign checks jk=71..500 ---------------
def wm3_row(jk):
    rec = {"checks": 0, "bad": 0}
    for family in ("num", "cross"):
        tcf = tstar_cf(jk) if family == "num" else tc_cf(jk)
        p_lo = product_form_P(jk, family, tcf - 1)
        p_hi = product_form_P(jk, family, tcf)
        p_jkv = product_form_P(jk, family, jk)
        ok = (p_lo <= 0 < p_hi) and (p_jkv < 0)
        rec["checks"] += 3
        if not ok:
            rec["bad"] += 1
            print("WM3 sign fail", jk, family, flush=True)
    return rec


# ---------------- WM5 helpers ----------------
def wm5_q_check(j, q_):
    """One q in block j. Returns number of bad checks (0 if clean)."""
    bad = 0
    tv = q_ - 1
    two_phi = 2 * Phi3(tv)
    S = {}
    for jk in (j + 1, j + 2, j + 3):
        S[jk] = raw_S(defic_profile(jk, 1, q_, 3), q_)
    S[0] = raw_S(defic_profile(2, 2, q_, 3), q_)   # B(2,2)
    # block boundary: rung (j+1,1) exceeds, rungs (j+2,1),(j+3,1) below
    if not S[j + 1] - two_phi >= 2:
        bad += 1
    if not S[j + 2] - two_phi <= -1:
        bad += 1
    if not S[j + 3] - two_phi <= -1:
        bad += 1
    # B(2,2) below Phi(3)
    if not S[0] < two_phi:
        bad += 1
    # below-Phi(3) candidates and winner
    cands = [(S[jk], f"B({jk},1)") for jk in (j + 2, j + 3) if S[jk] < two_phi]
    if S[0] < two_phi:
        cands.append((S[0], "B(2,2)"))
    if not cands:
        return bad + 1
    win = max(cands)
    cr = cross_cf(j + 2)
    exp = "B(2,2)" if q_ < cr else f"B({j + 2},1)"
    if win[1] != exp:
        bad += 1
        print(f"WM5 winner mismatch j={j} q={q_}: got {win[1]} exp {exp}", flush=True)
    return bad


def wm5_block(j):
    """Exhaustive scan of block j (resumable). Returns record."""
    key = str(j)
    rec = CK["wm5"].get(key, {"done": False, "q_done": 0, "bad": 0, "n": 0})
    if rec.get("done"):
        return rec
    lo, hi = qstar_cf(j - 1), qstar_cf(j)
    start = lo + rec["q_done"]
    for q_ in range(start, hi):
        rec["bad"] += wm5_q_check(j, q_)
        rec["n"] += 1
        rec["q_done"] = q_ + 1 - lo
        if rec["n"] % 200 == 0:
            if not time_left():
                return rec
            save_ck()
    rec["done"] = True
    return rec


def wm5_edge_block(j):
    lo, hi = qstar_cf(j - 1), qstar_cf(j)
    cr = cross_cf(j + 2)
    bad = 0
    n = 0
    for q_ in sorted({lo, cr - 1, cr, hi - 1}):
        bad += wm5_q_check(j, q_)
        n += 1
    return {"done": True, "q_done": n, "bad": bad, "n": n}


# ---------------- WM6: engine dichotomy at decisive integers jk=4..14 -------
def wm6_row(jk):
    rec = {"checks": 0, "bad": 0}
    tstar, tc = tstar_cf(jk), tc_cf(jk)
    for t, kind in ((tstar - 1, "below"), (tstar, "above")):
        q_ = t + 1
        num_eng = raw_S(defic_profile(jk, 1, q_, 3), q_) - 2 * Phi3(t)
        ok = (num_eng <= -1) if kind == "below" else (num_eng >= 2)
        rec["checks"] += 1
        if not ok:
            rec["bad"] += 1
            print("WM6 num fail", jk, t, kind, flush=True)
    for t, kind in ((tc - 1, "below"), (tc, "above")):
        q_ = t + 1
        d_eng = (raw_S(defic_profile(jk, 1, q_, 3), q_)
                 - raw_S(defic_profile(2, 2, q_, 3), q_))
        ok = (d_eng <= -2) if kind == "below" else (d_eng >= 2)
        rec["checks"] += 1
        if not ok:
            rec["bad"] += 1
            print("WM6 delta fail", jk, t, kind, flush=True)
    return rec


# ---------------- main ----------------
def main_run():
    # WM1
    g1b = wm1_g1b()
    gate("WM1_G1b_alljk_symbolic_identity", g1b["bad"] == 0,
         f"num = A*P/Q-(jk+3), Delta = A*P/Q-(jk-3) for ALL (t,jk); "
         f"{g1b['checked']} symbolic checks, bad={g1b['bad']}")

    # WM2 (checkpointed)
    for jk in range(JK_NEW_LO, JK_NEW_HI + 1):
        if str(jk) in CK["wm2"]:
            continue
        if not time_left():
            print("WM2 checkpoint at jk", jk, flush=True)
            save_ck()
            break
        CK["wm2"][str(jk)] = wm2_row(jk)
        if jk % 25 == 0:
            save_ck()
    save_ck()
    wm2_bad = sum(r["bad"] for r in CK["wm2"].values())
    wm2_checks = sum(r["checks"] for r in CK["wm2"].values())
    gate("WM2_engine_identity_samples_jk71_500",
         len(CK["wm2"]) == JK_NEW_HI - JK_NEW_LO + 1 and wm2_bad == 0,
         f"{len(CK['wm2'])} rows x 8 t-points x 2 families, "
         f"{wm2_checks} checks, bad={wm2_bad}")

    # WM3 (checkpointed)
    for jk in range(JK_NEW_LO, JK_NEW_HI + 1):
        if str(jk) in CK["wm3"]:
            continue
        if not time_left():
            print("WM3 checkpoint at jk", jk, flush=True)
            save_ck()
            break
        CK["wm3"][str(jk)] = wm3_row(jk)
        if jk % 25 == 0:
            save_ck()
    save_ck()
    wm3_bad = sum(r["bad"] for r in CK["wm3"].values())
    wm3_checks = sum(r["checks"] for r in CK["wm3"].values())
    gate("WM3_decisive_sign_checks_jk71_500",
         len(CK["wm3"]) == JK_NEW_HI - JK_NEW_LO + 1 and wm3_bad == 0,
         f"P(t*-1)<=0<P(t*), P(jk)<0 both families, "
         f"{wm3_checks} checks, bad={wm3_bad}")

    # WM4 block structure (fast, O(1) per j)
    bad4 = 0
    for j in range(2, 1001):
        qs_j, qs_prev, cr = qstar_cf(j), qstar_cf(j - 1), cross_cf(j + 2)
        if cr != qs_j - 2 ** (j + 1):
            bad4 += 1
        if not (qs_prev <= cr < qs_j):
            bad4 += 1
        D_j = (j * (j - 1)) // 4 - ((j - 1) * (j - 2)) // 4
        if cr - qs_prev != 2 ** (j - 1) * (2 * j + 1) + D_j:
            bad4 += 1
        if not D_j >= (j - 1) // 2:          # floor subadditivity certificate
            bad4 += 1
        if not cr - qs_prev >= 10:           # left interval nonempty, universal
            bad4 += 1
    for j in range(1, 1000):
        if not qstar_cf(j + 1) > qstar_cf(j):
            bad4 += 1
        if not qstar_cf(j + 1) > 2 * qstar_cf(j):
            bad4 += 1
        if not cross_cf(j + 3) > cross_cf(j + 2):
            bad4 += 1
    gate("WM4_block_structure_j2_1000", bad4 == 0,
         f"cross identity + membership + D_j>=floor((j-1)/2) + diff>=10 + "
         f"mono/growth, bad={bad4}")

    # WM5 exhaustive winner scan (checkpointed per block)
    for j in WM5_BLOCKS:
        key = str(j)
        rec = CK["wm5"].get(key)
        if rec and rec.get("done"):
            continue
        if not time_left():
            print("WM5 checkpoint at block", j, flush=True)
            save_ck()
            break
        CK["wm5"][key] = wm5_block(j)
        save_ck()
        if not CK["wm5"][key].get("done"):
            break
    save_ck()
    wm5_all_done = all(CK["wm5"].get(str(j), {}).get("done") for j in WM5_BLOCKS)
    wm5_bad = sum(r.get("bad", 0) for r in CK["wm5"].values())
    wm5_n = sum(r.get("n", 0) for r in CK["wm5"].values())
    # edge samples blocks 9..12
    for j in WM5_EDGE_BLOCKS:
        key = str(j)
        if key not in CK["wm5_edge"]:
            if not time_left():
                break
            CK["wm5_edge"][key] = wm5_edge_block(j)
            save_ck()
    edge_bad = sum(r["bad"] for r in CK["wm5_edge"].values())
    edge_n = sum(r["n"] for r in CK["wm5_edge"].values())
    gate("WM5_engine_winner_scan",
         wm5_all_done and wm5_bad == 0
         and len(CK["wm5_edge"]) == len(list(WM5_EDGE_BLOCKS)) and edge_bad == 0,
         f"blocks 2..8 exhaustive ({wm5_n} q, bad={wm5_bad}) + "
         f"blocks 9..12 edges ({edge_n} q, bad={edge_bad})")

    # WM6 (checkpointed)
    for jk in range(4, 15):
        if str(jk) in CK["wm6"]:
            continue
        if not time_left():
            print("WM6 checkpoint at jk", jk, flush=True)
            save_ck()
            break
        CK["wm6"][str(jk)] = wm6_row(jk)
        save_ck()
    save_ck()
    wm6_bad = sum(r["bad"] for r in CK["wm6"].values())
    wm6_checks = sum(r["checks"] for r in CK["wm6"].values())
    gate("WM6_engine_dichotomy_decisive_jk4_14",
         len(CK["wm6"]) == 11 and wm6_bad == 0,
         f"num(t*-1)<=-1, num(t*)>=2, Delta(tc-1)<=-2, Delta(tc)>=2; "
         f"{wm6_checks} engine checks, bad={wm6_bad}")

    # WM7 published regression
    bad7 = 0
    for j in range(1, 69):
        if qstar_cf(j) != QSTAR_PUB[j]:
            bad7 += 1
    for jk in range(4, 71):
        if cross_cf(jk) != CROSS_PUB[jk]:
            bad7 += 1
    for jk, (T, tc) in K8089_ROOT.items():
        if tstar_cf(jk) != T or tc_cf(jk) != tc:
            bad7 += 1
    gate("WM7_published_regression", bad7 == 0,
         f"q* j=1..68 (engine band), cross jk=4..70, K8089 root jk=23..60; "
         f"bad={bad7}")

    # WM8 offset identity by closed form
    bad8 = 0
    for jk in range(4, 503):
        if cross_cf(jk) != qstar_cf(jk - 2) - 2 ** (jk - 1):
            bad8 += 1
        if tc_cf(jk) != tstar_cf(jk) - 2 ** (jk - 1):
            bad8 += 1
    gate("WM8_offset_identity_closedform_jk4_502", bad8 == 0,
         f"cross(jk) = q*_{{jk-2}} - 2^(jk-1), tc(jk) = t*(jk) - 2^(jk-1); "
         f"bad={bad8}")

    # final report
    all_pass = (len(fails) == 0)
    report = {
        "kit": "caps-winnermap-universal-20261230",
        "all_pass": all_pass,
        "fails": fails,
        "gates": {n: (n not in fails) for n in [
            "WM1_G1b_alljk_symbolic_identity",
            "WM2_engine_identity_samples_jk71_500",
            "WM3_decisive_sign_checks_jk71_500",
            "WM4_block_structure_j2_1000",
            "WM5_engine_winner_scan",
            "WM6_engine_dichotomy_decisive_jk4_14",
            "WM7_published_regression",
            "WM8_offset_identity_closedform_jk4_502"]},
        "theorem": {
            "winner_map": ("block j = [q*_{j-1}, q*_j): below-Phi(3) winner "
                           "B(2,2) on [q*_{j-1}, cross(j+2)), B(j+2,1) on "
                           "[cross(j+2), q*_j); ALL j >= 2, ALL q"),
            "qstar": "q*_j = 2^j(2j+3) + floor(j(j-1)/4), all j >= 1 (K8160)",
            "cross": "cross(j+2) = 2^j(2j+1) + floor(j(j-1)/4), all j >= 2 (K8160)",
            "membership": ("cross(j+2) - q*_{j-1} = 2^(j-1)(2j+1) + D_j, "
                           "D_j >= floor((j-1)/2) (floor subadditivity), "
                           "hence >= 10 for j >= 2"),
        },
        "wm2_rows": len(CK["wm2"]),
        "wm2_checks": wm2_checks,
        "wm3_rows": len(CK["wm3"]),
        "wm5_exhaustive_q": wm5_n,
        "wm5_edge_q": edge_n,
        "wm6_rows": len(CK["wm6"]),
        "wall_seconds": round(time.time() - t_start, 1),
    }
    with open(FINAL, "w") as f:
        json.dump(report, f, indent=1)
    print("ALL PASS" if all_pass else "FAILS: " + ", ".join(fails), flush=True)
    return all_pass


if __name__ == "__main__":
    ok = main_run()
    sys.exit(0 if ok else 1)
