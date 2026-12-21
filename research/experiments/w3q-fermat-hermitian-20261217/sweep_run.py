"""Quick driver for the sweep: print the table for every field."""

import json

import sweep


def main():
    rows = []
    for label, gf in sweep.CHAR2_FIELDS:
        rows.append(sweep.sweep(gf, label, test_identity_points=(gf.size <= 16)))
    for label, gf in sweep.ODD_FIELDS:
        rows.append(sweep.sweep(gf, label, test_identity_points=(gf.size <= 13)))
    for r in rows:
        print(json.dumps(r, sort_keys=True))


if __name__ == "__main__":
    main()
