"""ray_sweep_gen.py — exact candidate-window sweep for a GENERAL ray (k, t), k even.
(copied verbatim from research/experiments/ktpi-diag-coset-general-rays-0421z-20261223/scripts/ray_sweep_gen.py, repo yuubinnkyoku/kyouen-researches; regression-checked byte-identical on (228,72) this session)
"""
import sys, json, math, time
sys.set_int_max_str_digits(600000)

SHIFT = 64

def rf(a, b):
    if b == 0:
        return 0.0
    return (a << SHIFT) // b / float(1 << SHIFT)

def gpow(base, e):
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

def sweep_ray(k, t, fam="ray", j=None, C=20, CD=3):
    N = t*t + 1
    phi = math.atan(1.0/t)
    eps = k*math.atan(1.0/t) - math.pi
    s = eps/(2*phi)
    half = k // 2
    rungs = {}

    def fam_(rlo, rhi):
        rlo = max(1, rlo)
        if rlo > rhi:
            return
        e0 = 2*rlo
        w = gpow((t, -1), e0)
        n0 = k - rlo
        npow = ipow(N, n0)
        step = gmul((t, -1), (t, -1))
        for r in range(rlo, rhi+1):
            rungs[r] = (abs(w[1]*npow), abs(w[0]*npow))
            if r < rhi:
                w = gmul(w, step)
                assert npow % N == 0
                npow //= N

    fam_(1, min(C, k))
    fam_(max(1, half-C), min(k, half+C))
    fam_(max(1, k-2*C), k)
    for m in range(4):
        c = (2*m+1)*k/8.0 - (2*m+1)*s/4.0
        r0 = int(round(c))
        fam_(max(1, r0-CD), min(k, r0+CD))
    mval = ipow(N, k)

    xs = sorted(rungs.items(), key=lambda kv: (kv[1][0], kv[1][1]))
    r1, r2 = xs[0][0], xs[1][0]
    minTT = 2*xs[1][1][0]
    tp = []
    for r, (xa, ha) in rungs.items():
        off = abs(math.sin(2.0*r*phi))
        if off < 0.999:
            tp.append((math.pi/2 - math.asin(off), xa, ha, r))
            tp.append((math.pi/2 + math.asin(off), -xa, ha, r))
    tp.append((math.pi/2, 0, mval, 0))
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
    diag_best = None
    cutoff = max(0.03, 7.5*phi)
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
                    if d < cutoff:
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
        "fam": fam, "j": j if j is not None else -1, "k": k, "t": t,
        "kmod8": k % 8,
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
    mode = sys.argv[1]
    if mode == "fam":
        k0, t0 = int(sys.argv[2]), int(sys.argv[3])
        jlo, jhi, out = int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
        famname = "%dx%d" % (k0, t0)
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
            t0_ = time.time()
            rec = sweep_ray(k0*j, t0*j, fam=famname, j=j)
            rec["elapsed"] = time.time()-t0_
            with open(out, "a") as f:
                f.write(json.dumps(rec) + "\n")
            print("fam=%s j=%d k=%d s=%.6f sf=%.6f ratio=%.8f %s" %
                  (famname, j, rec["k"], rec["s"], rec["s_frac"],
                   rec["shadow_ratio"], rec["verdict_pred"]), flush=True)
    elif mode == "ray":
        k, t = int(sys.argv[2]), int(sys.argv[3])
        out = sys.argv[4]
        rec = sweep_ray(k, t, fam="ray%dx%d" % (k, t))
        with open(out, "a") as f:
            f.write(json.dumps(rec) + "\n")
        print("ray (%d,%d) s=%.6f sf=%.6f ratio=%.8f %s" %
              (k, t, rec["s"], rec["s_frac"], rec["shadow_ratio"],
               rec["verdict_pred"]), flush=True)
    else:
        raise SystemExit("mode must be fam or ray")


if __name__ == "__main__":
    main()
