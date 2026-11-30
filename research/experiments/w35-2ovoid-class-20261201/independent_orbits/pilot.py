"""Quick pilot: invariants + Aut + Sp-stabiliser for the stored 2-ovoid."""
import time
import orbits_core as C

t0 = time.time()
stored, stored_pts, news, stage = C.load_examples()
r = C.analyse(stored_pts)
print("invariants", r["invariants"])
print("aut_order", r["aut_order"], "stab_Sp", r["stabiliser_Sp"],
      "stab_PSp", r["stabiliser_PSp"], "-I in stab", r["minus_I_in_stab"])
print("orbit", r["orbit_size_Sp"], r["orbit_size_PSp"])
print("seconds", round(time.time() - t0, 2))
