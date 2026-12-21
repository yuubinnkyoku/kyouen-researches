"""Round 118 driver.  Deterministic; writes ``output/duality.json``; ``--check`` reruns."""
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import duality as DUA  # noqa: E402

OUT = os.path.join(HERE, "output")
# Round 114 published these for the point graphs; they are gates, never inputs.
# Round 114 published these for the point graphs.  The doily's group is Ducey--Hill--Sin's
# (Z/5)^3 + Z/15 + (Z/45)^4, so the gate is on the invariant factors, not on an order.
PUBLISHED_GROUP = {"doily": [5, 5, 5, 15, 45, 45, 45, 45]}
PUBLISHED_ORDER = {"doily": 5 ** 3 * 15 * 45 ** 4, "W(3,3)": 2 ** 81 * 5 ** 23}


def main():
    t0 = time.time()
    record = {"round": 118, "boards": {}, "gates": []}
    rows = []
    for name in DUA.BOARDS:
        row = DUA.analyse(DUA.INC.board(name), with_bipartite=True)
        record["boards"][name] = row
        rows.append(row)
        print("%-9s v=%2d b=%2d  |K_p|=%s  |K_l|=%s  isospectral=%s  groups_equal=%s" %
              (name, row["v"], row["b"], _short(row["point"]["order"]),
               _short(row["line"]["order"]), row["isospectral"], row["groups_equal"]))
        if not row["groups_equal"]:
            for p, powers in row["point_primary"].items():
                if row["line_primary"].get(p) != powers:
                    print("             differs at p=%d: point %s  line %s" %
                          (p, powers, row["line_primary"].get(p)))

    gates = DUA.gates(rows, PUBLISHED_ORDER)
    for name, expected in PUBLISHED_GROUP.items():
        row = next((r for r in rows if r["name"] == name), None)
        measured = DUA.group_isomorphism_key(row["point"]["factors"]) if row else None
        gates.append({"name": "%s: point graph reproduces the published critical group" % name,
                      "ok": measured == sorted(expected), "measured": measured,
                      "predicted": sorted(expected)})
    # Transposition: the line side of a quadrangle is the point side of its dual, so the
    # order that appears as a point graph's |K| for H(3,4) must be GQ(2,4)'s line side.
    by_name = {row["name"]: row for row in rows}
    for left, right in (("GQ(2,4)", "H(3,4)"),):
        gates.append({"name": "%s point |K| = %s line |K| (transposition)" % (right, left),
                      "ok": by_name[right]["point"]["order"] == by_name[left]["line"]["order"],
                      "measured": by_name[right]["point"]["order"],
                      "predicted": by_name[left]["line"]["order"]})
    # The duality itself: the line graph of a quadrangle is the point graph of its dual.
    for name in DUA.BOARDS:
        structure = DUA.INC.board(name)
        primal_line = DUA.line_graph(structure)
        dual_point = DUA.INC.dual(structure)["adj"]
        gates.append({"name": "%s: line graph = point graph of the dual" % name,
                      "ok": primal_line == dual_point, "measured": primal_line == dual_point,
                      "predicted": True})
    record["gates"] = [{"name": n, "ok": ok, "measured": m, "predicted": p}
                       for n, ok, m, p in gates]
    failed = [g for g in record["gates"] if not g["ok"]]
    record["summary"] = {"gates": len(record["gates"]), "failed": len(failed)}
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "duality.json"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(record, indent=1, sort_keys=True) + "\n")
    print("\n%d gates, %d failed, %.1fs" % (len(record["gates"]), len(failed), time.time() - t0))
    for gate in failed:
        print("  FAIL %s measured=%r predicted=%r" % (gate["name"], gate["measured"], gate["predicted"]))
    return 1 if failed else 0


def _short(value):
    """Factor a large order into primes for the console line."""
    if value in (0, None):
        return str(value)
    out, rest, divisor = "", value, 2
    while divisor * divisor <= rest:
        exponent = 0
        while rest % divisor == 0:
            rest //= divisor
            exponent += 1
        if exponent:
            out += "%d^%d " % (divisor, exponent)
        divisor += 1
    if rest > 1:
        out += "%d " % rest
    return out.strip() or "1"


def check():
    path = os.path.join(OUT, "duality.json")
    before = open(path, encoding="utf-8", newline="").read() if os.path.exists(path) else None
    code = main()
    after = open(path, encoding="utf-8", newline="").read()
    print("byte-identical rerun:", before == after)
    return code if code else (0 if before == after else 3)


if __name__ == "__main__":
    sys.exit(check() if "--check" in sys.argv else main())
