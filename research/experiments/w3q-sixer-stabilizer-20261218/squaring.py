"""Which class squares to the one class still missing?

Base change from F_q to F_{q^2} replaces the Frobenius g by g^2, so a surface realising class
C over F_q realises the class of g^2 over F_{q^2}.  If some already realised class squares to
(2, 2^12 1^3, t = -1) -- the smallest class, which sampling has not found -- then that class is
realised over the quadratic extension of the field where C is realised, with no search at all.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R131 = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for path in (R131, HERE):
    if path in sys.path:
        sys.path.remove(path)
    sys.path.insert(0, path)

import e6  # noqa: E402
import sixer  # noqa: E402

TARGET = (2, tuple([2] * 12 + [1] * 3), -1)


def main():
    group = list(e6.enumerate_group(e6.generators()))
    oracle = e6.TraceOracle()
    classes = sixer.conjugate_classes(group, oracle)
    rep = {key: members[0] for key, members in classes.items()}
    square = {}
    for key, g in rep.items():
        h = e6.compose(g, g)
        for other, members in classes.items():
            if h in members:
                square[key] = other
                break
    preimages = [k for k, v in square.items() if v == TARGET]
    # which classes are already realised somewhere in the repository?
    realised = {
        "F_2": [(1, (1,) * 27, 7)],
        "F_3": [(4, (4,) * 6 + (1,) * 3, 3), (6, (6,) * 4 + (3,), -1)],
    }
    out = {"target": list(map(str, TARGET)), "preimages": [], "realised_preimages": []}
    for k in preimages:
        entry = {"class": [k[0], k[1], k[2]], "size": len(classes[k])}
        out["preimages"].append(entry)
        for field, keys in realised.items():
            if k in keys:
                out["realised_preimages"].append({"class": entry, "realised_over": field})
    return out


if __name__ == "__main__":
    out = main()
    print("target:", out["target"])
    print("classes whose square is the target:", len(out["preimages"]))
    for e in out["preimages"]:
        print("   order %-2d trace %-2d size %d  cycle type %s"
              % (e["class"][0], e["class"][2], e["size"], e["class"][1]))
    print("of those, already realised:", out["realised_preimages"] or "none")
    with open(os.path.join(HERE, "output", "squaring_preimages.json"), "w", encoding="utf-8",
              newline="\n") as fh:
        json.dump(out, fh, indent=1, default=str, sort_keys=True)
