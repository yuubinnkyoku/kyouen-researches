"""tscan_odd.py — odd-k negative control for the general diagonal coset law.

For each t with s*even(t) = frac(-rho) in (SLO, SHI), the ODD-k rays
    k = 2*floor(rho) + 3   (s = 1.5 - frac(rho),  n=1 band analogue)
    k = 2*floor(rho) + 5   (s = 2.5 - frac(rho),  n=2 band analogue)
have s* = s*even - 0.5 in (SLO-0.5, SHI-0.5) — the same fine s* sampling as
the even t-scan, but with k odd.  Predictions (see gen_law_analysis.py E):
  (a) the four base offsets split into 2 classes differing by 1/2 (mod 1);
  (b) the span-1 law is broken;
  (c) verdict: FAIL-cand for s* in (sqrt(2)/8, 1/5) where even-k rays are
      NOFAIL (no span-1 diagonal protection; S-type ratio (1-s*)/(4s*) > 1).

Usage: tscan_odd.py TLO THI SLO SHI OUT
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
    out = sys.argv[5]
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
    print("selected %d t values with s*even in (%s, %s) -> s*odd in (%.3f, %.3f)"
          % (len(sel), slo, shi, slo-0.5, shi-0.5), flush=True)
    for t, rho, sf in sel:
        if t in done:
            continue
        fl = math.floor(rho)
        for nb, k in ((1, 2*fl+3), (2, 2*fl+5)):
            t0 = time.time()
            rec = rsg.sweep_ray(k, t, fam="tscan-odd", j=None)
            rec["band_n"] = nb
            rec["elapsed"] = time.time()-t0
            with open(out, "a") as f:
                f.write(json.dumps(rec) + "\n")
        print("t=%d rho=%.4f s*even=%.6f s*odd=%.6f done (k=%d,%d)" %
              (t, rho, sf, sf-0.5, 2*fl+3, 2*fl+5), flush=True)
    print("TSCAN-ODD: done -> %s" % out)


if __name__ == "__main__":
    main()
