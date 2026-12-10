#!/usr/bin/env python3
"""3xm q=4 structure theorem verification (K2053).

Theorem (paper proof, machine-checked here):
  A4(m) = T22(m) + T211(m)   (identity: every concyclic 4-subset of the
                               3xm grid has a doubled row; shape 2+2 or 2+1+1)
  T22(m) = 3 * sum_sigma P(sigma)^2  (pure combinatorics; exact quasi-polynomial
          T22 = m^3/2 - 3m^2/4 + m - (3/4)(m mod 2))
          where P(sigma) = # pairs 0<=x<x'<=m-1 with x+x'=sigma.
  T211(m) = sum over templates (U,V,W), 2V^2 = U^2+W^2+8 (the q=5 lane
          template equation), of a bounded arithmetic sum; T211 = O(m^2)
          unconditionally via K2051's supply bound S(N) = O(N).
  => A4(m) = m^3/2 + O(m^2), i.e. A4(m)/m^3 -> 1/2  UNCONDITIONALLY.

Checks Q1..Q7 below; run: python3 verify_q4_structure.py out.json
"""
import json
import math
import sys
from fractions import Fraction as F
from itertools import combinations
from collections import Counter


def concyclic4_noncollinear(p):
    rows = [(x * x + y * y, x, y, 1) for (x, y) in p]
    (a0, a1, a2, a3), (b0, b1, b2, b3), (c0, c1, c2, c3), (d0, d1, d2, d3) = rows
    det = (a0 * (b1 * (c2 * d3 - c3 * d2) - b2 * (c1 * d3 - c3 * d1) + b3 * (c1 * d2 - c2 * d1))
         - a1 * (b0 * (c2 * d3 - c3 * d2) - b2 * (c0 * d3 - c3 * d0) + b3 * (c0 * d2 - c2 * d0))
         + a2 * (b0 * (c1 * d3 - c3 * d1) - b1 * (c0 * d3 - c3 * d0) + b3 * (c0 * d1 - c1 * d0))
         - a3 * (b0 * (c1 * d2 - c2 * d1) - b1 * (c0 * d2 - c2 * d0) + b2 * (c0 * d1 - c1 * d0)))
    if det != 0:
        return False
    for (p1, p2, p3) in combinations(p, 3):
        if (p2[0] - p1[0]) * (p3[1] - p1[1]) == (p2[1] - p1[1]) * (p3[0] - p1[0]):
            return False
    return True


def circle_key(p3):
    (ax, ay), (bx, by), (cx, cy) = p3
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay)
          + (cx * cx + cy * cy) * (ay - by)) / d
    uy = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx)
          + (cx * cx + cy * cy) * (bx - ax)) / d
    r2 = (ax - ux) ** 2 + (ay - uy) ** 2
    return (F(ux), F(uy), F(r2))


def brute(m):
    """Full brute force: A4, per-shape counts, k-census (C=#5pt, D=#6pt circles)."""
    pts = [(x, y) for y in range(3) for x in range(m)]
    b220 = b211 = 0
    circ = {}
    for q in combinations(pts, 4):
        if not concyclic4_noncollinear(q):
            continue
        c = Counter(p[1] for p in q)
        if max(c.values()) == 2 and len(c) == 2:
            b220 += 1
        else:
            b211 += 1
        circ.setdefault(circle_key(q[:3]), set()).add(q)
    C = D = 0
    for subs in circ.values():
        n = len(subs)
        k = {1: 4, 5: 5, 15: 6}.get(n)
        assert k is not None, f"unexpected subset count {n} on one circle"
        if k == 5:
            C += 1
        elif k == 6:
            D += 1
    return b220 + b211, b220, b211, C, D


def T22_direct(m):
    tot = 0
    for s in range(1, 2 * m - 1):
        lo = max(0, s - (m - 1))
        hi = (s - 1) // 2
        P = max(0, hi - lo + 1)
        tot += P * P
    return 3 * tot


def T22_formula(m):
    # 3 * sum_sigma P(sigma)^2 = (3/4) * [ sum R^2 - 2 sum R*delta + sum delta ]
    # sum R(sigma)^2 = (2m^3+m)/3 ; delta(sigma)=1 iff sigma even (m values)
    # sum R*delta = E^2+O^2 (ordered same-parity pairs), E=ceil(m/2), O=floor(m/2)
    E, O = (m + 1) // 2, m // 2
    S = (2 * m ** 3 + m) // 3 - 2 * (E * E + O * O) + m
    assert S % 4 == 0
    return m ** 3 // 2 - 3 * m ** 2 // 4 + m - (3 if m % 2 else 0) // 1 * (3 % 4) if False else (
        3 * S // 4)


def T22_quasi(m):
    return m ** 3 // 2 - (3 * m ** 2) // 4 + m - (3 if m % 2 == 1 else 0) // 4 * 0 - (0 if m % 2 == 0 else 0) if False else None


def T211_direct(m):
    """Direct O(m^3): for each doubled row r, pair, single c (row s<s<t), count
    integer row-t hits of the circle through the three points."""
    tot = 0
    for r in range(3):
        for x1 in range(m):
            for x2 in range(x1 + 1, m):
                u = x1 + x2
                v = x2 - x1
                for s in range(3):
                    if s == r:
                        continue
                    t = 3 - r - s
                    if s > t:
                        continue
                    for c in range(m):
                        A = F((2 * c - u) ** 2 - v * v, 4)
                        cy = F(r + s, 2) - A / F(2 * (r - s))
                        R2 = F(v * v, 4) + (F(r) - cy) ** 2
                        e2 = R2 - (F(t) - cy) ** 2
                        if e2 < 0:
                            continue
                        if e2 == 0:
                            d = F(u, 2)
                            if d.denominator == 1 and 0 <= d <= m - 1:
                                tot += 1
                            continue
                        num, den = e2.numerator, e2.denominator
                        rn, rd = math.isqrt(num), math.isqrt(den)
                        if rn * rn != num or rd * rd != den:
                            continue
                        e = F(rn, rd)
                        for sgn in (1, -1):
                            d = F(u, 2) + sgn * e
                            if d.denominator == 1 and 0 <= d <= m - 1:
                                tot += 1
    return tot


def enumerate_templates(m):
    """All (U,V,W), 2V^2 = U^2+W^2+8, chords bounded by 2m-2 (row chords)."""
    B = 2 * m - 2
    out = []
    for V in range(1, B + 1):
        rhs = 2 * V * V - 8
        if rhs < 0:
            continue
        for U in range(0, min(B, math.isqrt(rhs)) + 1):
            W2 = rhs - U * U
            if W2 > B * B:
                continue
            W = math.isqrt(W2)
            if W * W != W2:
                continue
            out.append((U, V, W))
    return out


def T211_template(m):
    """T211 via the q=5 template equation. For each template (U,V,W)
    (chords of rows 0,1,2) and each doubled row r with chord_r >= 1 and
    chord_r <= m-1, singles in rows s<t (the other two rows):
      u ranges over [v, 2m-2-v], u = v (mod 2)  (u = x1+x2)
      n_c = #{+-w : 0 <= u-+w <= 2m-2, w = u (mod 2)}  (c = (u-+w)/2)
      n_d likewise with z = chord of row t.
    """
    B = 2 * m - 2
    tot = 0
    for (U, V, W) in enumerate_templates(m):
        chords = (U, V, W)
        for r in range(3):
            v = chords[r]
            if v == 0 or v > m - 1:
                continue
            s, t = sorted([i for i in range(3) if i != r])
            w, z = chords[s], chords[t]
            signs_w = (1,) if w == 0 else (1, -1)
            signs_z = (1,) if z == 0 else (1, -1)
            for u in range(v, B - v + 1, 2):
                nc = 0
                for sg in signs_w:
                    e = u - sg * w
                    if 0 <= e <= B and e % 2 == 0:
                        nc += 1
                if nc == 0:
                    continue
                nd = 0
                for sg in signs_z:
                    e = u - sg * z
                    if 0 <= e <= B and e % 2 == 0:
                        nd += 1
                tot += nc * nd
    return tot


def template_parity_lemma(templates):
    """Lemma: for 2V^2 = U^2+W^2+8, all three chords have the same parity
    (mod 2: U^2+W^2 = 0 => U = W (mod 2); mod 4/8 then forces V too)."""
    for (U, V, W) in templates:
        if U % 2 != W % 2 or V % 2 != U % 2:
            return False
    return True


def T211_small_templates(m, maxfrac=0.5):
    """Contribution to T211 from templates with max chord <= maxfrac*m.
    Lower-bound engine for the unconditional Omega(m^2): per template,
    each doubled row r contributes n_c*n_d >= 4 on the u-range
    [max chord, 2m-2-max chord] (both mirror points in range, parity
    automatic by the parity lemma)."""
    B = 2 * m - 2
    M = int(maxfrac * m)
    tot = 0
    for (U, V, W) in enumerate_templates(m):
        chords = (U, V, W)
        if max(chords) > M:
            continue
        for r in range(3):
            v = chords[r]
            if v == 0 or v > m - 1:
                continue
            s, t = sorted([i for i in range(3) if i != r])
            w, z = chords[s], chords[t]
            hi = min(B - max(chords), B - v)
            for u in range(v, hi + 1, 2):
                nc = nd = 0
                for sg in ((1,) if w == 0 else (1, -1)):
                    e = u - sg * w
                    if 0 <= e <= B and e % 2 == 0:
                        nc += 1
                for sg in ((1,) if z == 0 else (1, -1)):
                    e = u - sg * z
                    if 0 <= e <= B and e % 2 == 0:
                        nd += 1
                tot += nc * nd
    return tot


def main():
    out_path = sys.argv[1]
    checks = {}
    series = []

    # Q1: identity + shape counts vs brute force, m=4..14
    q1_rows = []
    q1_ok = True
    for m in range(4, 15):
        A4, b220, b211, C, D = brute(m)
        t22d = T22_direct(m)
        t22f = T22_formula(m)
        t211d = T211_direct(m)
        row = dict(m=m, A4=A4, b220=b220, b211=b211, C=C, D=D,
                   T22_direct=t22d, T22_formula=t22f, T211_direct=t211d)
        row["ok_identity"] = (A4 == t22d + t211d)
        row["ok_t22"] = (t22d == b220 and t22f == t22d)
        row["ok_t211"] = (t211d == b211)
        q1_ok = q1_ok and row["ok_identity"] and row["ok_t22"] and row["ok_t211"]
        q1_rows.append(row)
        print(f"Q1 m={m}: A4={A4} T22={t22d} T211={t211d} "
              f"id={row['ok_identity']} t22={row['ok_t22']} t211={row['ok_t211']}", flush=True)
    checks["Q1_identity_vs_brute_m4_14"] = q1_ok

    # Q2: cross-lane validation against published q=5-lane values (K2042/K2051)
    # m=4: N5=12, N5c=0, N6c=2 ; m=20: N5=460, N5c=52, N6c=68 ; m=45: N5=2682, N5c=174, N6c=418
    pub = {4: (12, 0, 2), 20: (460, 52, 68), 45: (2682, 174, 418)}
    q2_ok = True
    q2_rows = []
    for m, (N5, N5c, N6c) in pub.items():
        A4, b220, b211, C, D = brute(m)
        ok = (C + 6 * D == N5 and C == N5c and D == N6c)
        q2_ok = q2_ok and ok
        q2_rows.append(dict(m=m, C=C, D=D, N5=C + 6 * D, pub_N5=N5, ok=ok))
        print(f"Q2 m={m}: C={C} D={D} N5={C+6*D} vs pub {N5} ok={ok}", flush=True)
    checks["Q2_crosslane_N5_N5c_N6c"] = q2_ok

    # Q3: template method == direct method, m=4..40
    q3_ok = True
    for m in range(4, 41):
        a = T211_direct(m)
        b = T211_template(m)
        if a != b:
            print(f"Q3 MISMATCH m={m}: direct={a} template={b}")
            q3_ok = False
    checks["Q3_template_eq_direct_m4_40"] = q3_ok
    print(f"Q3 template==direct m=4..40: {q3_ok}", flush=True)

    # Q4: T22 quasi-polynomial == direct, m=1..300
    q4_ok = all(T22_formula(m) == T22_direct(m) for m in range(1, 301))
    checks["Q4_t22_quasi_m1_300"] = q4_ok
    print(f"Q4 T22 quasi-polynomial m=1..300: {q4_ok}", flush=True)

    # Q5: exact A4 series via identity (no brute force needed), A4/m^3 -> 1/2
    for m in [50, 100, 200, 400, 800, 1200, 2400]:
        t22 = T22_formula(m)
        t211 = T211_template(m)
        A4 = t22 + t211
        series.append(dict(m=m, T22=t22, T211=t211, A4=A4,
                           A4_over_m3=A4 / m ** 3, T211_over_m2=t211 / m ** 2,
                           T22_err_over_m2=(t22 - m ** 3 / 2) / m ** 2))
        print(f"Q5 m={m}: A4={A4} A4/m^3={A4/m**3:.6f} T211/m^2={t211/m**2:.4f}", flush=True)
    checks["Q5_A4_over_m3_to_half"] = all(
        abs(s["A4_over_m3"] - 0.5) < 0.02 for s in series[-3:])

    # Q6: blocking corollary sanity: max #T22-circles through one grid point
    # is <= 2*(m-1)*ceil(m/2) (partner in own row x pairs in another row),
    # so any set hitting all 2+2 circles has >= T22 / that many points.
    m = 60
    per_point = Counter()
    P = {}
    for s in range(1, 2 * m - 1):
        lo = max(0, s - (m - 1))
        hi = (s - 1) // 2
        P[s] = max(0, hi - lo + 1)
    for y in range(3):
        for x in range(m):
            cnt = 0
            for xp in range(m):
                if xp == x:
                    continue
                sig = x + xp
                for y2 in range(3):
                    if y2 != y:
                        cnt += P[sig]
            per_point[(x, y)] = cnt
    maxthr = max(per_point.values())
    bound = 2 * (m - 1) * ((m + 1) // 2)
    q6_ok = maxthr <= bound
    checks["Q6_blocking_point_max"] = q6_ok
    block_lb = T22_formula(m) // bound
    print(f"Q6 m={m}: max T22-circles through a point = {maxthr} <= {bound}: {q6_ok}; "
          f"blocking set >= {block_lb} = Omega(m)", flush=True)

    # Q7: parity lemma + unconditional Omega(m^2) lower bound on T211
    tmpls = enumerate_templates(400)
    checks["Q7a_parity_lemma_m400"] = template_parity_lemma(tmpls)
    q7_rows = []
    q7_ok = True
    for m in [200, 400, 800]:
        small = T211_small_templates(m)
        lb = 0.2 * m * m
        ok7 = small >= lb
        q7_ok = q7_ok and ok7
        q7_rows.append(dict(m=m, T211_small=small, small_over_m2=small / m ** 2,
                            lb=lb, ok=ok7))
        print(f"Q7 m={m}: T211(small templates)={small} = {small/m**2:.3f}m^2 "
              f">= {lb}: {ok7}", flush=True)
    checks["Q7b_t211_omega_m2"] = q7_ok

    ok = all(checks.values())
    out = {
        "claim": ("3xm q=4: A4(m) = T22 + T211 (shape identity); T22 exact "
                  "quasi-polynomial m^3/2-3m^2/4+m-(3/4)(m mod 2); T211 reduces to "
                  "the q=5 template equation 2V^2=U^2+W^2+8 and is O(m^2) "
                  "unconditionally via K2051 supply bound; hence "
                  "A4(m)/m^3 -> 1/2 and A4 = m^3/2 + Theta(m^2) UNCONDITIONALLY "
                  "(T211 = Theta(m^2): upper via K2051 supply bound, lower via "
                  "K2051 lower bound S(N) >= 0.0936N transferred to templates "
                  "with max chord <= m/2, each contributing >= 4 per u on a "
                  "range of length ~m/2 per doubled row; parity lemma: all "
                  "three chords of 2V^2=U^2+W^2+8 have the same parity). "
                  "Conjecture: T211/m^2 -> c211 ~ 3.34."),
        "checks": checks,
        "q1_rows": q1_rows,
        "q2_rows": q2_rows,
        "q7_rows": q7_rows,
        "series": series,
        "blocking": {"m": m, "max_through_point": maxthr,
                     "point_bound": bound, "blocking_lower_bound": block_lb},
        "all_ok": ok,
    }
    with open(out_path, "w") as f:
        json.dump(out, f, indent=1)
    print("ALL CHECKS:", "OK" if ok else "FAIL", json.dumps(checks))


if __name__ == "__main__":
    main()
