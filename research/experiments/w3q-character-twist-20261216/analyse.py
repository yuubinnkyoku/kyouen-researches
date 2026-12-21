"""Round 108 summary: what changes when the character changes.

Reads ``output/twist.json`` and prints the comparison table the README quotes, so the
numbers there are reproduced by running this and not copied by hand.
"""

import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load(path=None):
    with open(path or os.path.join(HERE, "output", "twist.json")) as handle:
        return json.load(handle)


def type_orders(text):
    """The torsion orders of one ``type_string``, ignoring the free part."""
    if text in ("0", "Z^0"):
        return ()
    out = []
    for piece in text.split("+"):
        piece = piece.strip()
        if piece.startswith("Z/"):
            out.append(int(piece[2:]))
    return tuple(out)


def torsion(types):
    """All torsion orders of one complex's homology, as a sorted tuple per degree."""
    return tuple(t for t in (type_orders(value) for value in types) if t)


def group_rows(report):
    """``(board, side, subgroup) -> {eps label: row}`` for computed rows."""
    out = {}
    for row in report["rows"]:
        if "types" not in row:
            continue
        key = (row["board"], row["side"], row["subgroup"])
        out.setdefault(key, {})[row["eps"]] = row
    return out


def main():
    report = load()
    grouped = group_rows(report)
    computed = [row for row in report["rows"] if "types" in row]
    print("rows=%d computed=%d skipped=%d raised=%d failures=%d"
          % (report["aggregate"]["rows"], report["aggregate"]["computed"],
             report["aggregate"]["skipped"], report["aggregate"]["raised"],
             report["aggregate"]["failures"]))
    print("characters:", json.dumps(report["characters"], sort_keys=True))

    changed = {"C^H": [], "C_H": [], "Q": []}
    d_counts = {"1": [], "twisted": []}
    for key in sorted(grouped):
        rows = grouped[key]
        if len(rows) < 2:
            continue
        for name in changed:
            values = {label: torsion(row["types"][name]) for label, row in rows.items()}
            if len({repr(value) for value in values.values()}) > 1:
                changed[name].append((key, values))
    print("\nrows where the twist changes the homology:")
    for name in changed:
        print("  %-4s differs in %d of %d multi-character rows"
              % (name, len(changed[name]), sum(1 for k in grouped if len(grouped[k]) > 1)))
    for name in changed:
        for key, values in changed[name][:3]:
            print("   %-4s %-28s %s" % (name, "/".join(key),
                                        {k: v for k, v in sorted(values.items())}))

    # Every prime and order that appears in the obstruction complex's homology.
    orders = set()
    primes = set()
    for row in computed:
        for degree in torsion(row["types"]["Q"]):
            for order in degree:
                orders.add(order)
                for p in (2, 3, 5, 7, 11, 13, 17, 19, 23):
                    if order % p == 0:
                        primes.add(p)
    print("\norders in H_*(Q) over all rows: %s" % sorted(orders))
    print("primes in H_*(Q) over all rows: %s" % sorted(primes))

    live_orders = set()
    for row in computed:
        for degree in row["q_sizes"]:
            for order in degree:
                if order > 1:
                    live_orders.add(order)
    print("stabiliser orders appearing in Q: %s" % sorted(live_orders))

    # Twisted-only defects: Q acyclic at eps = 1 but not at another character.
    created, killed = [], []
    for key, rows in sorted(grouped.items()):
        if "1" not in rows or len(rows) < 2:
            continue
        base = torsion(rows["1"]["types"]["Q"])
        for label, row in rows.items():
            if label == "1":
                continue
            other = torsion(row["types"]["Q"])
            if not base and other:
                created.append((key, label, other))
            if base and not other:
                killed.append((key, label, base))
    print("\nQ created by the twist: %s" % (created or "none"))
    print("Q killed by the twist:  %s" % (killed or "none"))

    # The invariant side is not monotone in the character either.
    print("\nH_*(C^H) per character, the rows where it moves:")
    for key, rows in sorted(grouped.items()):
        values = {label: row["types"]["C^H"] for label, row in sorted(rows.items())}
        if len({repr(v) for v in values.values()}) > 1:
            print("  %-24s %s" % ("/".join(key), values))


if __name__ == "__main__":
    sys.exit(main())
