"""sweep_big.py — big-ray variant of tscan_rays.py for huge individual rays.

Identical ray construction and sweep semantics as the published
tscan_rays.py / ray_sweep_gen.py true-center sweep (same C=20 axis
families, same 4 true-center diagonal families with CD=3, same
cutoff = max(0.03, 7.5*phi), same minTT / window / verdict rules).
The ONLY deviations, forced by size (k ~ 1e5-1e6 => N^k ~ 1e6-1e7
digits, whose decimal str() is quadratic and impractical):

  1. the five exact-integer audit fields (minTT, Wshadow, Dshadow,
     Wdiag, Ddiag) are serialized as hex ("0x...") instead of decimal
     when the value exceeds 500000 decimal digits (hex conversion is
     linear); below that they stay decimal, byte-identical to the
     published kit;
  2. m_digits is computed from bit_length (exact digit count) instead
     of len(str(mval)).

Usage: sweep_big.py TLO THI SLO SHI NLO NHI OUT
Resume-safe (skips t already present in OUT).
"""
import sys, json, math, time, importlib.util

sys.set_int_max_str_digits(2000000)
def _load_rsg():
    import importlib.util, os
    for cand in ("scripts/ray_sweep_gen.py",
                 "../ktpi-diag-coset-general-rays-0421z-20261223/scripts/ray_sweep_gen.py"):
        if os.path.exists(cand):
            spec = importlib.util.spec_from_file_location("rsg", cand)
            rsg = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(rsg)
            return rsg
    raise SystemExit("ray_sweep_gen.py not found (scripts/ or 0421z kit)")

rsg = _load_rsg()

DEC_LIMIT = 500000


def ser(x):
    if x.bit_length() * 30103 < DEC_LIMIT * 100000:  # < ~500k digits
        return str(x)
    return hex(x)


def digits_of(x):
    return (x.bit_length() * 100000) // 332193 + 1  # >= decimal digits, exact via bit_length bound


def sweep_ray_big(k, t, fam="tscan", j=None, C=20, CD=3):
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
        w = rsg.gpow((t, -1), e0)
        n0 = k - rlo
        npow = rsg.ipow(N, n0)
        step = rsg.gmul((t, -1), (t, -1))
        for r in range(rlo, rhi+1):
            rungs[r] = (abs(w[1]*npow), abs(w[0]*npow))
            if r < rhi:
                w = rsg.gmul(w, step)
                assert npow % N == 0
                npow //= N

    fam_(1, min(C, k))
    fam_(max(1, half-C), min(k, half+C))
    fam_(max(1, k-2*C), k)
    for m in range(4):
        c = (2*m+1)*k/8.0 - (2*m+1)*s/4.0
        r0 = int(round(c))
        fam_(max(1, r0-CD), min(k, r0+CD))
    mval = rsg.ipow(N, k)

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
                    ang = math.atan2(rsg.rf(y, mval), rsg.rf(x, mval)) % (2*math.pi)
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
        "tt_pair": [r1, r2], "minTT": ser(minTT),
        "minTT_over_m": rsg.rf(minTT, mval),
        "shadow_rungs": wrungs,
        "Wshadow": ser(Wshadow), "Wshadow_over_m": rsg.rf(Wshadow, mval),
        "shadow_ratio": rsg.rf(Wshadow, minTT),
        "Dshadow": ser(Dshadow),
        "diag_rungs": drungs,
        "Wdiag": ser(Wdiag), "Wdiag_over_m": rsg.rf(Wdiag, mval),
        "Ddiag": ser(Ddiag),
        "shadow_beats": Wshadow < minTT,
        "diag_beats": Wdiag < minTT,
        "Wpred_over_m": rsg.rf(min(Wshadow, Wdiag, minTT), mval),
        "verdict_pred": "NOFAIL" if (Wshadow < minTT or Wdiag < minTT) else "FAIL-cand",
        "m_digits": digits_of(mval),
    }
    return rec


def main():
    tlo, thi = int(sys.argv[1]), int(sys.argv[2])
    slo, shi = float(sys.argv[3]), float(sys.argv[4])
    nlo, nhi, out = int(sys.argv[5]), int(sys.argv[6]), sys.argv[7]
    done = set()
    try:
        with open(out) as f:
            for line in f:
                try:
                    done.add(json.loads(line)["t"])
                except Exception:
                    pass
    except FileNotFoundError:
        pass
    sel = []
    for t in range(tlo, thi+1):
        phi = math.atan(1.0/t)
        rho = math.pi/(2.0*phi)
        sf = (-rho) % 1.0
        if slo < sf < shi:
            sel.append((t, rho, sf))
    print("selected %d t values with s* in (%s, %s)" % (len(sel), slo, shi), flush=True)
    for t, rho, sf in sel:
        if t in done:
            continue
        fl = math.floor(rho)
        for n in range(nlo, nhi+1):
            k = 2*fl + 2 + 2*n
            t0 = time.time()
            rec = sweep_ray_big(k, t, fam="tscan-big", j=None)
            rec["band_n"] = n
            rec["elapsed"] = time.time()-t0
            with open(out, "a") as f:
                f.write(json.dumps(rec) + "\n")
            print("t=%d rho=%.4f s*=%.9f band=%d k=%d ratio=%.9f %s (%.1fs)" %
                  (t, rho, sf, n, k, rec["shadow_ratio"], rec["verdict_pred"], rec["elapsed"]), flush=True)
    print("SWEEP_BIG: done -> %s" % out)


if __name__ == "__main__":
    main()
