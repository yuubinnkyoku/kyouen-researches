import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from s0_minnorm_theorem import candidate, norm_of, all_sets_norm_le
from mu4_hierarchy_check import layers, mus_from_layers, spectrum

t0 = time.time()
# structural mu5 (depth 4) d=2..12
fails = n = 0
for d in range(2, 13):
    for k in range(0, 2 * d):
        s0 = (d - k) % (2 * d)
        W, Ps = layers(d, s0, 4)
        ms = mus_from_layers(Ps, 5)
        n += 1
        if len(ms) < 4:
            fails += 1
            print(f"depth FAIL d={d} k={k}: {ms}")
print(f"mu5 structural (depth-4 layers) d=2..12, {n} residues: "
      f"fails={fails} ({time.time()-t0:.0f}s)")
# spectrum cross-check mu2..mu5 d=2..6
fails2 = n2 = 0
for d in range(2, 7):
    for k in range(0, 2 * d):
        s0 = (d - k) % (2 * d)
        W, Ps = layers(d, s0, 4)
        m2, m3, m4, m5 = mus_from_layers(Ps, 5)
        mus, mu1 = spectrum(d, s0, 200)
        n2 += 1
        ok = (len(mus) >= 5 and mus[1]-mu1 == m2 and mus[2]-mu1 == m3
              and mus[3]-mu1 == m4 and mus[4]-mu1 == m5)
        if not ok:
            fails2 += 1
            print(f"mu5 FAIL d={d} k={k}: spec={[m-mu1 for m in mus[:5]]} "
                  f"layers={(m2, m3, m4, m5)}")
print(f"mu5 spectrum cross-check d=2..6, {n2} residues: "
      f"fails={fails2} ({time.time()-t0:.0f}s)")
