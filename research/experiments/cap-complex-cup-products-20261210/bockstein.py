"""Driver: the first Steenrod square on every cap complex, as its own artifact.

Usage:  python bockstein.py [--write]

The ring artifact (`run.py`) answers "is the mod 2 ring that of a wedge?".
This one answers a different question about the same eight complexes: does the
mod 2 structure sit on 2-torsion, or is every class the reduction of an integral
class?  The Bockstein of the coefficient sequence
0 -> Z/2 -> Z/4 -> Z/2 -> 0 is exactly that test, and it is cheap: no integral
linear algebra, just one integer coboundary per basis class and a halving.

Gates:

  * the Betti numbers agree with the ring artifact, which is itself gated on
    round 62's;
  * `Complex.bockstein` refuses a non-cocycle, refuses a lift whose integer
    coboundary is odd (which would mean the orientation signs are wrong), and
    refuses a Bockstein cochain that is not a cocycle.

The calibration is two-sided and lives in the tests: RP^2 has 2-torsion in H^1
and its Bockstein is non-zero, the torus is torsion-free and its Bockstein is
identically zero.  So a zero result here is a result, not a silence.
"""

import hashlib
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import cohomology as C  # noqa: E402

RING = os.path.join(HERE, "output", "cohomology-ring.json")


def ring_betti():
    with open(RING, encoding="utf-8") as fh:
        old = json.load(fh)
    return {(name, tag): old["boards"][name][tag]["betti"]
            for name in old["boards"] for tag in ("delta", "M")}


def analyse(levels, name, expected):
    K = C.Complex(levels, name)
    betti = K.betti()
    if betti != list(expected):
        raise RuntimeError("%s: Betti numbers disagree with the ring artifact" % name)
    degrees = []
    for p in range(1, len(betti)):
        # p = 0 is skipped: the unit class always lifts (its lift is 1), so its
        # Bockstein is zero by definition and would only pad the counts
        if not betti[p]:
            continue
        if p + 1 >= len(betti):
            # Sq^1 of a top-degree class lands in H^{top+1} = 0, so it vanishes
            # without being computed.  Counted, not silently dropped: an earlier
            # version of this driver dropped these and its totals then disagreed
            # with the sum of the Betti numbers.
            degrees.append({"p": p, "classes": betti[p], "vanishing": betti[p],
                            "reason": "above the top degree"})
            continue
        flags = [zero for _cochain, zero in K.bocksteins(p)]
        degrees.append({"p": p, "classes": len(flags),
                        "vanishing": sum(1 for z in flags if z)})
    total = sum(d["classes"] for d in degrees)
    nonzero = sum(d["classes"] - d["vanishing"] for d in degrees)
    return {"name": name, "betti": betti, "degrees": degrees,
            "classes": total, "bockstein_nonzero": nonzero}


def main(argv):
    expected = ring_betti()
    boards = {}
    for name in C.BOARD_ORDER:
        t0 = time.time()
        levels, m_levels = C.board_complexes(name)
        payload = {}
        for tag, lv in (("delta", levels), ("M", m_levels)):
            payload[tag] = analyse(lv, "%s/%s" % (name, tag), expected[(name, tag)])
        boards[name] = payload
        print("%-9s done in %.0fs" % (name, time.time() - t0), flush=True)

    artifact = {
        "artifact": "cap-complex-bockstein",
        "round": 67,
        "bockstein": ("the connecting map of 0 -> Z/2 -> Z/4 -> Z/2 -> 0, "
                      "computed as (1/2) delta_Z(z~) mod 2 for the 0/1 lift"),
        "reads": "a non-zero value proves 2-torsion in the integral cohomology; "
                 "zero says the class lifts to an integral class",
        "boards": boards,
    }
    blob = json.dumps(artifact, sort_keys=True, indent=1) + "\n"
    print("sha256", hashlib.sha256(blob.encode()).hexdigest())
    for name in boards:
        for tag in ("delta", "M"):
            r = boards[name][tag]
            print("%-9s %-6s classes=%-5d bockstein_nonzero=%d"
                  % (name, tag, r["classes"], r["bockstein_nonzero"]))
    if "--write" in argv:
        out = os.path.join(HERE, "output", "bockstein.json")
        with open(out, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(blob)
        print("wrote", out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
