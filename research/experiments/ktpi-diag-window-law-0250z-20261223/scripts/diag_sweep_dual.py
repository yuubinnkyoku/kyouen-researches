"""ktpi_sweep.py — exact candidate-window sweep for the ktpi ray (k=22j, t=7j).

Per j, computes EXACT integers for:
  - |x_r|, |H_r| for rungs in the four axis families (low r<=C, k/2+-C, k-2C..k)
    and the four diagonal families (near (2m+1)k/8, +-2), via seeded local
    recurrences (binary exponentiation seeds + cheap sequential steps).
  - minTT = 2 * second-smallest |x| (over family rungs; outside-family rungs
    have |x_r|/m >= sin(2*phi*(C-0.5)) which dominates all candidates).
  - top-side window sweep: min-span 5-consecutive window over the collected
    top-side offsets (exact xspan/yspan/uspan/vspan).
  - diagonal windows: 5-consecutive near each of the 4 diagonals (exact W,D).
Outputs JSONL. Resume-safe.

This file is the published ktpi_sweep_hi.py lineage (= ktpi_sweep.py with
sys.set_int_max_str_digits(600000)); C is set per variant:
  - ktpi_sweep_hi.py:   C=16, diagonal families at (2m+1)k//8 (published).
  - diag_true_sweep.py: C=20, diagonal families at round((2m+1)*rho/4)
                        with rho = k/2 - s (true cluster centers).
"""
import sys, json, math, time
sys.set_int_max_str_digits(600000)

SHIFT = 64


def rf(a, b):
    if b == 0:
        return 0.0
    return (a << SHIFT) // b / float(1 << SHIFT)


def gpow(base, e):
    """(a+bi)^e for Gaussian int base, e >= 0."""
    r = (1, 0)
    b = base
    while e:
        if e & 1:
            r = (r[0]*b[0] - r[1]*b[1], r[0]*b[1] + r[1]*b[0])
        b = (b[0]*b[0] - b[1]*b[1], 2*b[0]*b[1])
        e >>= 1
    return r


def ipow(n, e):
    r = 1
    b = n
    while e:
        if e & 1:
            r *= b
        b *= b
        e >>= 1
    return r


def gmul(a, b):
    return (a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0])


def sweep_j(j, C=20, CD=3, diag_mode="k8"):
    k, t = 22*j, 7*j
    N = t*t + 1
    phi = math.atan(1.0/t)
    eps = 22.0*j*math.atan(1.0/(7.0*j)) - math.pi
    s = eps/(2*phi)
    half = k // 2
    rungs = {}   # r -> (xabs, Habs) exact

    def fam(rlo, rhi):
        """rungs rlo..rhi (r>=1): fill rungs[] with exact (|x_r|,|H_r|)."""
        rlo = max(1, rlo)
        if rlo > rhi:
            return
        e0 = 2*rlo
        w = gpow((t, -1), e0)
        n0 = k - rlo
        npow = ipow(N, n0)
        step = gmul((t, -1), (t, -1))
        for r in range(rlo, rhi+1):
            # x_r = Im(w * N^{k-r}) = w[1]*npow ; H_r = w[0]*npow
            rungs[r] = (abs(w[1]*npow), abs(w[0]*npow))
            if r < rhi:
                w = gmul(w, step)
                assert npow % N == 0
                npow //= N

    fam(1, min(C, k))               # low
    fam(max(1, half-C), min(k, half+C))   # k/2 family
    fam(max(1, k-2*C), k)           # k family
    if diag_mode == "k8":
        for m in range(4):
            r0 = ((2*m+1)*k) // 8
            fam(max(1, r0-CD), min(k, r0+CD))  # diagonal families
    else:  # "true": families at the true cluster centers (2m+1)*rho/4
        for m in range(4):
            c = (2*m+1)*k/8.0 - (2*m+1)*s/4.0
            r0 = int(round(c))
            fam(max(1, r0-CD), min(k, r0+CD))
    mval = ipow(N, k)

    # minTT over family rungs
    xs = sorted(rungs.items(), key=lambda kv: (kv[1][0], kv[1][1]))
    r1, r2 = xs[0][0], xs[1][0]
    minTT = 2*xs[1][1][0]
    # top-side circular order: +x points by decreasing offset, then rung 0,
    # then -x points by increasing offset (true circular order near the top;
    # bottom side is the mirror image with identical window values)
    tp = []  # (angle_key, x, y, rung_id)
    for r, (xa, ha) in rungs.items():
        off = abs(math.sin(2.0*r*phi))
        if off < 0.999:
            tp.append((math.pi/2 - math.asin(off), xa, ha, r))    # +x
            tp.append((math.pi/2 + math.asin(off), -xa, ha, r))   # -x
    tp.append((math.pi/2, 0, mval, 0))                            # rung 0 top
    tp.sort()
    best = None
    for i in range(len(tp)-4):
        q = tp[i:i+5]
        xs_ = [p[1] for p in q]
        ys_ = [p[2] for p in q]
        xspan = max(xs_) - min(xs_)
        yspan = max(ys_) - min(ys_)
        Wv = xspan if xspan > yspan else yspan
        us = [p[1]-p[2] for p in q]
        vs = [p[1]+p[2] for p in q]
        Du = max(us)-min(us); Dv = max(vs)-min(vs)
        Dv_ = Du if Du > Dv else Dv
        if best is None or Wv < best[0]:
            best = (Wv, q, Dv_, xspan, yspan)
    Wshadow, wq, Dshadow, xsp, ysp = best
    wrungs = sorted(set(p[3] for p in wq))
    # diagonal windows: 5-consecutive-in-angle near each of the 4 diagonals
    diag_best = None
    for m in range(4):
        target = math.pi/4 + m*math.pi/2
        cand = []
        for r, (xa, ha) in rungs.items():
            for sx in (1, -1):
                for sy in (1, -1):
                    x = sx*xa; y = sy*ha
                    ang = math.atan2(rf(y, mval), rf(x, mval)) % (2*math.pi)
                    d = abs(ang - target)
                    d = min(d, 2*math.pi - d)
                    if d < 0.03:
                        cand.append((ang % (2*math.pi), r, sx, sy, x, y))
        cand.sort()
        for i in range(len(cand)-4):
            q = cand[i:i+5]
            xspan = max(p[4] for p in q) - min(p[4] for p in q)
            yspan = max(p[5] for p in q) - min(p[5] for p in q)
            Wv = xspan if xspan > yspan else yspan
            us = [p[4]-p[5] for p in q]
            vs = [p[4]+p[5] for p in q]
            Du = max(us)-min(us); Dv = max(vs)-min(vs)
            Dd = Du if Du > Dv else Dv
            if diag_best is None or Wv < diag_best[0]:
                diag_best = (Wv, [(p[1], p[2], p[3]) for p in q], Dd)
    if diag_best is None:
        diag_best = (minTT, [], minTT)
    Wdiag, drungs, Ddiag = diag_best
    rec = {
        "j": j, "k": k, "t": t,
        "s": s, "s_frac": s - math.floor(s),
        "eps": eps, "phi": phi,
        "tt_pair": [r1, r2], "minTT": str(minTT),
        "minTT_over_m": rf(minTT, mval),
        "shadow_rungs": wrungs,
        "Wshadow": str(Wshadow), "Wshadow_over_m": rf(Wshadow, mval),
        "shadow_ratio": rf(Wshadow, minTT),
        "Dshadow": str(Dshadow),
        "diag_rungs": drungs,
        "Wdiag": str(Wdiag), "Wdiag_over_m": rf(Wdiag, mval),
        "Ddiag": str(Ddiag),
        "shadow_beats": Wshadow < minTT,
        "diag_beats": Wdiag < minTT,
        "Wpred_over_m": rf(min(Wshadow, Wdiag, minTT), mval),
        "verdict_pred": "NOFAIL" if (Wshadow < minTT or Wdiag < minTT) else "FAIL-cand",
        "m_digits": len(str(mval)),
    }
    return rec


def main():
    jlo, jhi, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    mode = sys.argv[4] if len(sys.argv) > 4 else "k8"
    C = 16 if mode == "hi" else 20
    done = set()
    try:
        with open(out) as f:
            for line in f:
                try:
                    done.add(json.loads(line)["j"])
                except Exception:
                    pass
    except FileNotFoundError:
        pass
    for j in range(jlo, jhi+1):
        if j in done:
            continue
        t0 = time.time()
        rec = sweep_j(j, C=C, CD=3, diag_mode=("k8" if mode == "hi" else "true"))
        rec["elapsed"] = time.time()-t0
        with open(out, "a") as f:
            f.write(json.dumps(rec) + "\n")
        print("j=%d s=%.6f minTT/m=%.6g shadow/m=%.6g ratio=%.8f diag/m=%.6g %s (%.1fs)" %
              (j, rec["s"], rec["minTT_over_m"], rec["Wshadow_over_m"],
               rec["shadow_ratio"], rec["Wdiag_over_m"], rec["verdict_pred"], rec["elapsed"]), flush=True)


if __name__ == "__main__":
    main()
