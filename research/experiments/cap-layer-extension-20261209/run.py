"""Driver for round 60: write output/extension.json and print the summary table.

Every number in the knowledge items comes from this artifact.  The run is
deterministic: the boards are built from field tables, the enumerations are in
increasing-index order, and the JSON is written with sorted keys.

Two things are gates rather than reports.  Each ``layer_report`` asserts the
double-count identity ``sum n_j = |MAX| * C(alpha, j)``, which fails if the
cap enumeration misses anything; and the saturation spectrum is recomputed by
the independent maximal-cap solver in ``exchange.py`` so that the uncovered
counts can be compared against a second algorithm.
"""

import hashlib
import json
import os
import sys
import time

import extension as X


HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")

# Layers to enumerate.  W(3,4) stops at j = 4: layer 5 is a few million caps and
# adds nothing structural, since the trapping depth there is already 3.
PLAN = {
    "doily":    [2, 3, 4],
    "GQ(2,4)":  [2, 3, 4, 5],
    "W(3,3)":   [2, 3, 4, 5, 6],
    "H(3,4)":   [2, 3, 4, 5, 6, 7, 8],
    "W(3,4)":   [2, 3, 4],
}
NOT_COMPUTED = {
    "W(3,4)": "layers 5..16: the layer-4 enumeration is already 388,960 caps "
              "and the trapping depth is 3, so no structural question is open "
              "there",
}

# Sizes at which the saturation spectrum is recomputed as a calibration.  The
# full W(3,4) spectrum belongs to K1863 and would cost a size-9 enumeration of
# 340,680 caps to reproduce, so only the two ends are recomputed here.
SATURATION_SIZES = {
    "doily":   [2, 3, 4, 5],
    "GQ(2,4)": [2, 3, 4, 5, 6],
    "W(3,3)":  [2, 3, 4, 5, 6, 7],
    "H(3,4)":  [2, 3, 4, 5, 6, 7, 8, 9],
    "W(3,4)":  [5, 17],
}


def saturation_spectrum(b):
    """Maximal caps at the calibration sizes, by the independent solver in exchange.py."""
    spec = {}
    for k in SATURATION_SIZES[b["name"]]:
        if k == b["alpha"]:
            masks, info = X.maximum_layer(b)
        else:
            masks, info = X.E.maximal_caps(b["adj"], b["n"], k)
        assert info["exhausted"], (b["name"], k)
        # A maximal cap of size alpha is a maximum cap, and conversely.
        if k == b["alpha"]:
            assert all(X.E.is_maximal(b["adj"], b["n"], m) for m in masks)
        if masks:
            spec[k] = len(masks)
    return {str(k): v for k, v in sorted(spec.items())}


def board_report(name):
    b = X.load_board(name)
    t0 = time.time()
    srg = X.check_strong_regularity(b)
    maxcaps, info = X.maximum_layer(b)
    assert len(maxcaps) == len(set(maxcaps))
    by_point = X.index_by_point(maxcaps, b["n"])
    saturation = saturation_spectrum(b)

    layers = []
    for j in PLAN[name]:
        rep, caps, counts = X.layer_report(b, maxcaps, j, by_point)
        layers.append(rep)

    # Trapping depth: the smallest layer carrying a cap that no maximum cap
    # contains.  None means every enumerated layer is fully covered.
    depths = [rep["j"] for rep in layers if rep["uncovered"] > 0]
    trap = {
        "depth": min(depths) if depths else None,
        "by_layer": {str(rep["j"]): rep["uncovered"] for rep in layers},
        "uncovered_that_are_maximal":
            {str(rep["j"]): rep["uncovered_maximal"] for rep in layers},
    }
    pairs = X.pair_layer(b, maxcaps, by_point)
    # The pair layer must be missing from no pair: transitivity forces a
    # uniform cover and the quotient must be a positive integer.
    assert pairs["uncovered"] == 0 and pairs["quotient_integral"], name

    return {
        "n": b["n"],
        "srg": srg,
        "alpha": b["alpha"],
        "max_caps": len(maxcaps),
        "max_caps_census": b["census"],
        "saturation": saturation,
        "pairs": pairs,
        "layers": layers,
        "trapping": trap,
        "not_computed": NOT_COMPUTED.get(name),
    }


def main():
    boards = {}
    for name in ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)", "W(3,4)"):
        t0 = time.time()
        boards[name] = board_report(name)
        rep = boards[name]
        print("%-8s v=%-3d alpha=%-2d maxcaps=%-5d saturation=%s trap=%s (%.1fs)"
              % (name, rep["n"], rep["alpha"], rep["max_caps"],
                 rep["saturation"], rep["trapping"]["depth"], time.time() - t0),
              flush=True)
        for layer in rep["layers"]:
            print("   j=%-2d caps=%-7d spectrum=%-38s uncovered=%-6d maximal=%d"
                  % (layer["j"], layer["caps"], layer["spectrum"],
                     layer["uncovered"], layer["uncovered_maximal"]), flush=True)

    payload = {
        "round": 60,
        "artifact": "cap layer extension spectra",
        "definition": {
            "n_j(C)": "number of maximum caps containing the j-cap C",
            "spectrum": "multiset of n_j over all j-caps",
            "trapping_depth": "smallest j with a j-cap in no maximum cap",
        },
        "identity": "sum over j-caps of n_j = |MAX| * C(alpha, j)",
        "boards": boards,
    }
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, "extension.json")
    text = json.dumps(payload, ensure_ascii=False, indent=1, sort_keys=True) + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print("wrote %s sha256=%s" % (os.path.basename(path),
                                  hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]))


if __name__ == "__main__":
    sys.exit(main())
