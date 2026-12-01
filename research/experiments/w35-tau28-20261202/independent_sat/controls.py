"""Controls: (i) 0 extras must be UNSAT; (ii) W29's 3 extras must be SAT with a
directly verified blocking model.  Writes controls.json."""
import json
import time
from pathlib import Path

from satcore import make_solver, model_to_set, CLASSES
from gq import LINE_SETS, verify_blocking, NP

HERE = Path(__file__).resolve().parent
W29 = [1, 7, 14, 19, 20, 24, 35, 39, 44, 47, 49, 57, 62, 67, 69, 72, 73, 85,
       90, 95, 99, 103, 108, 112, 113, 123, 125, 131, 141]
W = set(W29)
EX = []
for pts in CLASSES:
    hit = [p for p in pts if p in W]
    EX.extend(hit[1:])

out = {"board": "W(3,5)=GQ(5,5), 156 points, 156 lines, 6/line, 6/point, srg(156,30,4,6)",
       "spread_lines": None, "w29": {}, "controls": {}}

from satcore import SPREAD
out["spread_lines"] = SPREAD
out["spread_classes"] = CLASSES
out["spread_num"] = len(SPREAD)
assert len(SPREAD) == 26


def run(extras, label):
    s, nv = make_solver(extras)
    t0 = time.time()
    r = s.solve()
    dt = time.time() - t0
    st = s.accum_stats()
    rec = {"extras": extras, "label": label, "result": "SAT" if r else "UNSAT",
           "seconds": round(dt, 2), "conflicts": st.get("conflicts"), "nvars": nv}
    if r:
        C = model_to_set(s.get_model())
        ok, miss = verify_blocking(C)
        rec["model_size"] = len(C)
        rec["model_blocking"] = ok
        rec["model_miss_lines"] = miss
        rec["model_contains_extras"] = set(extras) <= C
        rec["model_line_histogram"] = {k: sum(1 for L in LINE_SETS if len(L & C) == k)
                                       for k in range(0, 7) if any(len(L & C) == k for L in LINE_SETS)}
        rec["model_points"] = sorted(C)
    s.delete()
    return rec


out["controls"]["0_extras_26set_must_be_UNSAT"] = run([], "0 extras")
# control (ii): W29's 3 extras -> must be SAT, model must itself verify as a 29-set
out["controls"]["3_extras_W29_must_be_SAT"] = run(EX, "W29 extras")
out["w29"] = {"points": W29, "size": len(W29), "blocking": verify_blocking(W29)[0],
              "extras_used": EX, "n_extras": len(EX)}
Path(HERE / "controls.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
print(json.dumps({k: {kk: vv for kk, vv in v.items() if kk != "model_points"}
                  for k, v in out["controls"].items()}, indent=1))
print("wrote controls.json")
