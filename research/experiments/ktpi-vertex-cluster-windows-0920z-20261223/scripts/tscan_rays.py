"""tscan_rays.py — fine-grained individual-ray scan around the b_n breaks.

For each t, all EVEN-k rays share the same s* = frac(-rho(t)), rho = pi/(2*phi),
phi = atan(1/t)  (s = k/2 - rho, k/2 integer). The n-th band ray is
    k = 2*floor(rho) + 2 + 2n      (s = n + s*, s in (n, n+1))
So a t-scan samples s* with granularity ~0.15/(#t) near any target, at
k ~ pi*t + O(n) — individual rays NOT of the form j*(k0, t0).

This driver:
  1. selects t in [TLO, THI] with s*(t) in (SLO, SHI),
  2. sweeps the n = NLO..NHI band rays for each such t (exact, published
     true-center semantics; cutoff = 0.03 for t >= 251),
  3. writes one JSONL record per ray to OUT.

Usage: tscan_rays.py TLO THI SLO SHI NLO NHI OUT
Resume-safe.
"""
import sys, json, math, time, importlib.util

spec = importlib.util.spec_from_file_location("rsg", "scripts/ray_sweep_gen.py")
rsg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rsg)


def rho_of_t(t):
    phi = math.atan(1.0/t)
    return math.pi/(2.0*phi)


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
        rho = rho_of_t(t)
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
            rec = rsg.sweep_ray(k, t, fam="tscan", j=None)
            rec["band_n"] = n
            rec["elapsed"] = time.time()-t0
            with open(out, "a") as f:
                f.write(json.dumps(rec) + "\n")
        print("t=%d rho=%.4f s*=%.6f done (k=%d..%d)" %
              (t, rho, sf, 2*fl+2+2*nlo, 2*fl+2+2*nhi), flush=True)
    print("TSCAN: done -> %s" % out)


if __name__ == "__main__":
    main()
