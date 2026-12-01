"""Measure hardness scale (conflicts) + controls, with flush."""
import sys, time
from satcore import make_solver, solve_extras, verify_blocking, model_to_set, NP, CLASSES
from gq import LINE_SETS, verify_blocking as vb

W29 = [1, 7, 14, 19, 20, 24, 35, 39, 44, 47, 49, 57, 62, 67, 69, 72, 73, 85,
       90, 95, 99, 103, 108, 112, 113, 123, 125, 131, 141]
W = set(W29)
ex = []
for pts in CLASSES:
    hit = [p for p in pts if p in W]
    ex.extend(hit[1:])
print("W29 extras:", ex, flush=True)


def run(extras, label, name="cadical153"):
    s, nv = make_solver(extras, name)
    t0 = time.time()
    r = s.solve()
    dt = time.time() - t0
    st = s.accum_stats()
    print(f"{label:28s} {name:12s} {'SAT' if r else 'UNSAT':6s} {dt:8.2f}s "
          f"conf={st.get('conflicts')} props={st.get('propagations')} nv={nv}", flush=True)
    if r:
        C = model_to_set(s.get_model())
        ok, miss = vb(C)
        print("   |C|=", len(C), "blocking=", ok, "extras_subset=", set(extras) <= C,
              "counts=", {k: sum(1 for L in LINE_SETS if len(L & C) == k) for k in range(0, 7)},
              flush=True)
    s.delete()
    return r, dt


r1 = run([], "0 extras (control)")
r2 = run(ex, "3 extras W29 (control)")
for pr in [(34, 145), (16, 65)]:
    run(list(pr), f"pair {pr}")
