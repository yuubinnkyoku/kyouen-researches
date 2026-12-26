#!/usr/bin/env python3
"""Round21 step 1: independently verify all eight explicit order-4 elements
from order4_elements.json and calibrate the tracked known 10080 covers (and
their old-1428 subset) against each element's 98 size-4 line orbits.

Outputs:
  output/elements_verified.json
  output/calibration.json
  output/calibration_e{index}.tsv.gz   (per-cover weights for audit)
"""
import gzip
import json
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE / "src"))
from common_c4 import (  # noqa: E402
    OUT, KNOWN_GZ, KNOWN1428_TXT, calibration_for_element, load_all_verified,
    load_geo, load_known_masks, load_raw_elements,
)


def main():
    t0 = time.time()
    geo = load_geo()
    print("geo built", round(time.time() - t0, 2), flush=True)
    raw = load_raw_elements()
    print("raw elements", len(raw), flush=True)
    masks, masks1428 = load_known_masks()
    print("known masks", len(masks), "old1428", len(masks1428), flush=True)
    metas, datas = load_all_verified(geo)
    print("all elements verified; point types",
          Counter(tuple(sorted(m["point_cycle_type"].items())) for m in metas),
          "line types", Counter(tuple(sorted(m["line_cycle_type"].items())) for m in metas), flush=True)
    calibs = []
    for meta, data in zip(metas, datas):
        te = time.time()
        res, records = calibration_for_element(geo, meta, data, masks, masks1428)
        p = OUT / f"calibration_e{meta['index']}.tsv.gz"
        with gzip.open(p, "wt") as f:
            f.write("mask_hex\tshort_selected\tdeviant_long_orbits\tlong_orbit_weights_in_stored_orbit_order\n")
            for m, sc, dev, ws in records:
                f.write(f"{m:0100x}\t{sc}\t{dev}\t{''.join(map(str, ws))}\n")
        calibs.append(res)
        print("element", meta["index"], "balanced", res["balanced_all_98_long_weights_equal_1"],
              "old1428 balanced", res["old1428_balanced"], "dev min/max",
              res["deviant_long_orbits_count_min"], res["deviant_long_orbits_count_max"],
              "patterns", res["distinct_weight_multiset_patterns"],
              "elapsed", round(time.time() - te, 2), flush=True)
    (OUT / "elements_verified.json").write_text(json.dumps(dict(
        source=str(KNOWN_GZ.relative_to(ROOT)),
        verified_at_note="recomputed from explicit M with symlib.apply_matrix; stored line_orbits compared",
        elements=metas,
    ), indent=1) + "\n")
    (OUT / "calibration.json").write_text(json.dumps(dict(
        known_source=str(KNOWN_GZ.relative_to(ROOT)),
        known_count=len(masks), old1428_count=len(masks1428),
        balanced_definition="all 98 size-4 line-orbit weights == 1; total100 then forces exactly 2 short lines",
        per_element=calibs,
        elapsed_s=round(time.time() - t0, 2),
    ), indent=1) + "\n")
    print("TOTAL calibration elapsed", round(time.time() - t0, 2), flush=True)


if __name__ == "__main__":
    main()
