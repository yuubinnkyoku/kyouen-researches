"""The identity class (1^27, trace 7, size 1) is explicitly realised by the Fermat cubic over F_4.

Fermat: F = x^3 + y^3 + z^3 + w^3 over F_4.
Frobenius acts trivially on the 27 lines iff all 27 lines are F_4-rational (#Fix(g) = 27).
We check: smooth (GF(4) judge), #X(F_4) = 1 + 16 + 4*7 = 45  ->  trace 7 = identity class,
and 27 F_4-rational lines.  Trace 7 occurs only for the identity class in the 25-class table.

Writes output/fermat_identity.json.
"""
import json
import os

import census
import cubic
import gf4_smooth
import lines_on_surface as L

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    f = {tuple(e): 1 for e in census.MONO if sorted(e) == [0, 0, 0, 3]}
    F4 = census.field(4)
    n = cubic.count_points(F4, {e: F4.mul(F4.one, c % 4) for e, c in f.items()})
    smooth = gf4_smooth.is_smooth(f)
    nl = L.count_lines(f, 4)
    trace = (n - 1 - 16) // 4
    out = {"form": "x^3 + y^3 + z^3 + w^3 over F_4", "sort": "fermat",
           "smooth": smooth, "points_F4": n, "trace": trace, "lines_F4": nl,
           "class": {"order": 1, "cycle_type": "1^27", "trace": 7, "size": 1},
           "check": smooth is True and n == 45 and trace == 7 and nl == 27}
    with open(os.path.join(HERE, "output", "fermat_identity.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print(out)
    return out


if __name__ == "__main__":
    main()
