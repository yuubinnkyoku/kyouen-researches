"""Run every script of this experiment in order and write all output/*.json.

    python scripts/run_all.py
"""

import importlib
import time

MODULES = [
    "01_geometry_and_control",
    "02_zero_sets_deg234",
    "03_character_sets",
    "04_square_class_ratios",
    "05_two_ovoid_route",
]


def main():
    t0 = time.time()
    for name in MODULES:
        t = time.time()
        mod = importlib.import_module(name)
        mod.main()
        print(f"--- {name}: {time.time() - t:.1f} s")
    print(f"=== all five scripts finished in {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
