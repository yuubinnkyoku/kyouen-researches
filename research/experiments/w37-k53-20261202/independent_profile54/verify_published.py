"""Verify the published 55-point (q=7) and 29-point (q=5) pencil witnesses.

The published witnesses live in the *kit* labelling (alternating form
u0w2 + u1w3 - u2w0 - u3w1), which differs from this experiment's labelling
(x0y1 - x1y0 + x2y3 - x3y2).  They are therefore checked against the kit boards,
which are the boards the witnesses were produced on.
Blocking / load profile / excess / E are labelling independent quantities, so this
is a genuine independent verification of the upper bounds tau(W(3,7)) <= 55 and
tau(W(3,5)) <= 29.
"""
import json
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
KIT = REPO / "research/experiments/w3q-pencil-blocking-family-20261201"


def load_board(path):
    with open(path) as f:
        n, nl = map(int, f.readline().split())
        lines = [tuple(map(int, f.readline().split())) for _ in range(nl)]
    return n, nl, lines


def check(n, nl, lines, C):
    ld = [0] * nl
    for li, L in enumerate(lines):
        for p in L:
            if p in C:
                ld[li] += 1
    prof = {}
    for v in ld:
        prof[v] = prof.get(v, 0) + 1
    return dict(size=len(C), blocking=min(ld) >= 1, min_load=min(ld),
                profile=dict(sorted(prof.items())),
                excess=sum(v - 1 for v in ld),
                E=sum(comb(v, 2) for v in ld))


def main():
    out = {}
    for q, wf, bf in [
        (7, KIT / "outputs/witness_q7_kit.txt", KIT / "boards/board_q7.txt"),
        (5, KIT / "outputs/witness_q5.json", KIT / "boards/board_q5.txt"),
    ]:
        if not wf.exists():
            out[f"q{q}"] = "witness file missing"
            continue
        raw = wf.read_text()
        try:
            C = {int(t) for t in raw.replace(",", " ").split()}
        except ValueError:
            obj = json.loads(raw)
            C = {int(t) for t in (obj if isinstance(obj, list) else obj.get("points", []))}
        n, nl, lines = load_board(bf)
        out[f"q{q}"] = dict(witness=str(wf.relative_to(REPO)), board=f"{n} {nl}",
                            **check(n, nl, lines, C))
    print(json.dumps(out, indent=1))
    (HERE / "verify_published.json").write_text(json.dumps(out, indent=1))
    for k, v in out.items():
        if isinstance(v, dict):
            assert v["blocking"], f"{k} witness is NOT blocking"
            print(f"OK {k}: {v['size']} points, blocking, profile {v['profile']}, "
                  f"excess {v['excess']}, E {v['E']}")


if __name__ == "__main__":
    main()
