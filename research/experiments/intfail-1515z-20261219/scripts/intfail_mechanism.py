#!/usr/bin/env python3
"""intfail_mechanism.py — exact machine verification of the integer-failure
mechanism: Lemma P1 + Proposition M + census-side structure checks.

Lemma P1 (universal, hand-proved): any 5-subset S closed under x-negation
((x,y) in S => (-x,y) in S) has uspan(S) = vspan(S), where u = x-y, v = x+y.
Proof: u(-x,y) = -(x+y) = -v(x,y), so the u-value multiset of S is the
negation of the v-value multiset.

Proposition M (universal, hand-proved): let r', R be rungs (1 <= r', R <= k,
r' != R) of the Tka model at any real t > 1, with
  (C2) |H_{r'}| >= |H_R|   (equivalently eps_{r'} <= eps_R)
  (C3) |x_R| <= |H_R|      (equivalently eps_R <= pi/4)
where eps_r = dist(2 r arctan(1/t), pi Z). Then the same-side pair-structure
  S = {(0,-rho), (+-x_{r'}, -|H_{r'}|), (+-x_R, -|H_R|)}
satisfies W(S) = D(S) = 2|x_R|.
(Proof: xspan = 2|x_R| since |x_{r'}| <= |x_R| follows from (C2);
 yspan = rho - |H_R| <= 2|x_R| since 2 sin >= 1 - cos on [0, pi/2];
 uspan = vspan by P1 and the c+s / c-s monotonicity on [0, pi/4].)

Modes:
  p1        - exhaustive P1 check over ALL x-negation-closed 5-subsets at
              k = 3, 4 (integer t = 2..12) + random closed subsets at k=10
  propm     - Prop M check at all sparse census failures: identify (r', R)
              from the exact W-winner, verify (C2)/(C3) exactly, verify
              W(S) = D(S) = 2|x_R| = W = D exactly, verify the D-winner is
              the y-reflection of the W-winner
  eps       - eps table (float, diagnostic) for the 14 failures
"""
import sys, json, math, random
from itertools import combinations
from intfail_census import model_points, rung_coords, WD_core
from intfail_structure import WD_core_subset, pt_label

def spans(X, Y, idx):
    U = [X[i] - Y[i] for i in idx]
    V = [X[i] + Y[i] for i in idx]
    return (max(U) - min(U), max(V) - min(V))

def mode_p1():
    out = {"exhaustive": [], "random": [], "all_ok": True}
    for k in (3, 4):
        for t in range(2, 13):
            pts = model_points(k, t, 1)
            X = [p[0] for p in pts]; Y = [p[1] for p in pts]
            n = len(X)
            # all x-negation-closed 5-subsets: r0 point (x=0, 2 choices)
            # + one horizontal pair + ... 5 = 1 + 2 + 2 (pair structure) OR
            # 5 = 1 + 4 (r0 + 4 same-level? no) -- enumerate all closed sets:
            # closed sets have even x-multiplicity except x=0 points.
            # 5 points closed: {one x=0 point} + 2 pairs. pair levels: any
            # two points (a,b),(a',b') with X[a'] = -X[a], Y[a'] = Y[a].
            pairs = []
            for i in range(n):
                for j in range(i + 1, n):
                    if X[i] + X[j] == 0 and Y[i] == Y[j] and not (X[i] == 0 and X[j] == 0):
                        pairs.append((i, j))
            zeros = [i for i in range(n) if X[i] == 0]
            cnt = 0; bad = 0
            for z in zeros:
                for (p1, p2) in combinations(pairs, 2):
                    if z in p1 or z in p2: continue
                    idx = [z, p1[0], p1[1], p2[0], p2[1]]
                    us, vs = spans(X, Y, idx)
                    cnt += 1
                    if us != vs:
                        bad += 1
                        out["all_ok"] = False
            out["exhaustive"].append({"k": k, "t": t, "closed_subsets": cnt, "bad": bad})
    random.seed(12345)
    for trial in range(200):
        k = random.choice([10, 16, 24])
        t = random.randint(2, 100)
        pts = model_points(k, t, 1)
        X = [p[0] for p in pts]; Y = [p[1] for p in pts]
        n = len(X)
        zeros = [i for i in range(n) if X[i] == 0]
        pairs = []
        for i in range(n):
            for j in range(i + 1, n):
                if X[i] + X[j] == 0 and Y[i] == Y[j] and X[i] != 0:
                    pairs.append((i, j))
        z = random.choice(zeros)
        p1, p2 = random.sample(pairs, 2)
        idx = [z, p1[0], p1[1], p2[0], p2[1]]
        us, vs = spans(X, Y, idx)
        if us != vs: out["all_ok"] = False
        out["random"].append({"k": k, "t": t, "us": str(us), "vs": str(vs), "ok": us == vs})
    return out

def parse_sub(labels, k):
    """labels like r0-, r7+- -> (rung, sx, sy)"""
    out = []
    for lab in labels:
        if lab.startswith("r0"):
            out.append((0, 0, 1 if lab == "r0+" else -1))
        else:
            body = lab[1:].replace("(", "").replace(")", "")
            r = int(body[0:len(body) - 2])
            sx = 1 if body[-2] == "+" else -1
            sy = 1 if body[-1] == "+" else -1
            out.append((r, sx, sy))
    return out

def mode_propm():
    d = json.load(open("outputs/census.json"))
    fails = [r for r in d["fail_records"] if r["k"] >= 3]
    out = {"records": [], "all_ok": True}
    for r in fails:
        k = r["k"]; t = r["t"]
        pts = model_points(k, t, 1)
        X = [p[0] for p in pts]; Y = [p[1] for p in pts]
        W, D, wsub, dsub = WD_core_subset(X, Y)
        assert W == D == int(r["W"])
        wl = [pt_label(i, k) for i in wsub]
        dl = [pt_label(i, k) for i in dsub]
        wp = parse_sub(wl, k); dp = parse_sub(dl, k)
        # structure: 1 rung-0 point + 2 horizontal pairs
        zeros = [p for p in wp if p[0] == 0]
        nonz = [p for p in wp if p[0] != 0]
        is_pair_struct = (len(zeros) == 1 and len(nonz) == 4 and
                          sorted(p[0] for p in nonz) == [sorted(p[0] for p in nonz)[0]] * 2 + [sorted(p[0] for p in nonz)[2]] * 2 and
                          len(set(p[0] for p in nonz)) == 2)
        # rungs of the two pairs
        rungs = sorted(set(p[0] for p in nonz))
        rc = rung_coords(k, t, 1)
        rec = {"k": k, "t": t, "W": str(W), "is_pair_struct": is_pair_struct,
               "pair_rungs": rungs}
        ok_all = is_pair_struct
        if is_pair_struct:
            Hx = {rr: rc[rr] for rr in rungs}
            # R = larger |x|
            R = max(rungs, key=lambda rr: abs(Hx[rr][1]))
            rp = min(rungs, key=lambda rr: abs(Hx[rr][1]))
            if abs(Hx[R][1]) == abs(Hx[rp][1]):  # tie: pick by |H| desc
                R = max(rungs, key=lambda rr: abs(Hx[rr][0]))
                rp = min(rungs, key=lambda rr: abs(Hx[rr][0]))
            c2 = abs(Hx[rp][0]) >= abs(Hx[R][0])       # |H_{r'}| >= |H_R|
            c3 = abs(Hx[R][1]) <= abs(Hx[R][0])       # |x_R| <= |H_R|
            val_ok = (W == 2 * abs(Hx[R][1]))          # W = 2|x_R|
            # build S and check W(S) = D(S) = 2|x_R| exactly
            rho = rc[0][0]
            # same-side levels: choose the side of the r0 point in wsub
            zsy = zeros[0][2]
            # pair level for rung rr on side zsy: y = zsy*|H| ... the actual
            # winner used specific signs; reconstruct from wsub labels
            S_idx = []
            for (rr, sx, sy) in wp:
                # find point index
                if rr == 0:
                    S_idx.append(0 if sy > 0 else 1)
                else:
                    base = 2 + (rr - 1) * 4
                    s = (0 if (sx > 0 and sy > 0) else 1 if (sx > 0 and sy < 0)
                         else 2 if (sx < 0 and sy > 0) else 3)
                    S_idx.append(base + s)
            us, vs = spans(X, Y, S_idx)
            xs = max(X[i] for i in S_idx) - min(X[i] for i in S_idx)
            ys = max(Y[i] for i in S_idx) - min(Y[i] for i in S_idx)
            WS = max(xs, ys); DS = max(us, vs)
            struct_ok = (WS == DS == 2 * abs(Hx[R][1]) == W)
            # reflection check: dsub = y-reflection of wsub
            refl = set()
            for (rr, sx, sy) in wp:
                refl.add((rr, sx, -sy))
            dset = set(dp)
            refl_ok = (refl == dset)
            rec.update({"r_prime": rp, "R": R,
                        "C2_|H_r'|>=|H_R|": c2, "C3_|x_R|<=|H_R|": c3,
                        "W_eq_2xR": val_ok, "W(S)_eq_D(S)_eq_2xR": struct_ok,
                        "dsub_is_reflection": refl_ok,
                        "us": str(us), "vs": str(vs)})
            ok_all = c2 and c3 and val_ok and struct_ok and refl_ok
        rec["ok"] = ok_all
        if not ok_all: out["all_ok"] = False
        out["records"].append(rec)
    return out

def mode_eps():
    d = json.load(open("outputs/census.json"))
    fails = [r for r in d["fail_records"] if r["k"] >= 3]
    out = []
    for r in fails:
        k = r["k"]; t = r["t"]
        phi = math.atan2(1, t)
        # value rung from value_ids
        vid = r["value_ids"][0]
        R = int(vid[vid.index("x") + 1:vid.rindex("|")]) if "x" in vid else int(vid[vid.index("H") + 1:vid.rindex("|")])
        epsR = abs((2 * R * phi) % math.pi)
        epsR = min(epsR, math.pi - epsR)
        m = round(2 * R * phi / math.pi)
        cotv = math.cos(math.pi * m / (2 * R)) / math.sin(math.pi * m / (2 * R)) if m > 0 else None
        out.append({"k": k, "t": t, "R": R, "m": m,
                    "eps_R": epsR, "cot_m_pi_2R": cotv,
                    "t_minus_cot": (t - cotv) if cotv else None})
    return out

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "p1":
        print(json.dumps(mode_p1(), indent=1))
    elif mode == "propm":
        print(json.dumps(mode_propm(), indent=1))
    elif mode == "eps":
        print(json.dumps(mode_eps(), indent=1))
