"""Transfer test: invariants C^P versus coinvariants C_P, away from p.

For a finite group P acting on a chain complex C of free abelian groups, the
transfer N = sum_{g in P} g factors as C_P -> C^P and both its kernel and its
cokernel are annihilated by |P|.  Hence for every prime q with q not dividing
|P| the q-primary parts of H_*(C_P) and H_*(C^P) agree degree by degree, and
so do the free ranks.

The published tables compute the two objects with disjoint code bases:

  C^P  (invariants)  : research/experiments/w3q-invariant-lattice-20261211
                       and research/experiments/w3q-transfer-lattice-20261211
  C_P  (coinvariants): research/experiments/w3q-torsion-type-20261211

On the Sylow-2 row |P| = 128, so the odd parts (3, 5, 7, ...) must agree
exactly.  This script tests that.  It is a real test: the two tables disagree
on the 2-part almost everywhere, so an accidental pass is not automatic.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))

TRANSFER = os.path.join(
    ROOT, "research", "experiments", "w3q-transfer-lattice-20261211",
    "output", "transfer.json")
TYPES = os.path.join(
    ROOT, "research", "experiments", "w3q-torsion-type-20261211",
    "output", "types.json")

BOARDS = {"doily": "doily", "GQ(2,4)": "GQ(2,4)", "W(3,3)": "W(3,3)",
          "H(3,4)": "H(3,4)"}
SIDES = {"M": "M", "delta": "delta"}


def strip_primes(factors, prime):
    """Remove every factor of `prime` from each invariant factor."""
    out = []
    for f in factors:
        f = int(f)
        if f <= 1:
            continue
        while f % prime == 0:
            f //= prime
        if f > 1:
            out.append(f)
    return out


def pairs(tr, ty):
    """Yield (key, p, coinvariant_row, invariant_degree_map)."""
    cov = {}
    for row in ty["rows"]:
        cov[(row["board"], row["side"], row["subgroup"])] = row
    out = []
    for board, bv in sorted(tr["boards"].items()):
        for side, sv in sorted(bv["sides"].items()):
            for label in sorted(sv["rows"]):
                if not label.startswith("Sylow"):
                    continue
                p = sv["rows"][label]["p"]
                if p is None:
                    continue
                key = (BOARDS.get(board, board), SIDES.get(side, side), label)
                if key not in cov:
                    continue
                inv = {d[0]: (d[1], d[2])
                       for d in sv["rows"][label]["homology"]}
                out.append((key, int(p), cov[key], inv,
                            int(sv["rows"][label]["order"])))
    return out


def compare(entries, prime_of):
    """Return (n_degrees, violations, n_nontrivial_odd)."""
    n_deg = 0
    bad = []
    content = 0
    for key, p, c, inv, order in entries:
        q = prime_of(p)
        for deg in c["degrees"]:
            k = deg["degree"]
            cv_rank = deg["free"]
            cv_odd = strip_primes(deg["factors"], q)
            iv_rank, iv_tor = inv.get(k, (0, []))
            iv_odd = strip_primes(iv_tor, q)
            n_deg += 1
            if cv_odd or iv_odd:
                content += 1
            if cv_rank != iv_rank or cv_odd != iv_odd:
                bad.append((key, k, q, (cv_rank, cv_odd), (iv_rank, iv_odd)))
    return n_deg, bad, content


def main():
    tr = json.load(open(TRANSFER, encoding="utf-8"))
    ty = json.load(open(TYPES, encoding="utf-8"))
    entries = pairs(tr, ty)

    for key, p, c, inv, order in entries:
        assert c["order"] == order, (key, c["order"], order)

    n_deg, bad, content = compare(entries, lambda p: p)
    for key, p, _, _, order in entries:
        print("  %-24s |P|=%-4d" % (str(key), order))
    print("\nmain test: %d degrees, %d with a nontrivial odd part, violations %d"
          % (n_deg, content, len(bad)))
    for b in bad:
        print("  VIOLATION", b)
    ok = not bad

    # Control 1: strip a prime that does divide |P|.  The theorem says nothing
    # here, and the 2-part really is different, so this must fail.
    n2, bad2, _ = compare(entries, lambda p: 2)
    print("control (strip 2 instead of p): violations %d -> %s"
          % (len(bad2), "fails as expected" if bad2 else "DID NOT FAIL"))
    if not bad2:
        ok = False

    # Control 2: compare each coinvariant row against a different board's
    # invariant row.  Must fail, otherwise the test is not looking at anything.
    shifted = []
    by_board = {}
    for e in entries:
        by_board.setdefault(e[0][0], []).append(e)
    boards = sorted(by_board)
    for i, b in enumerate(boards):
        other = boards[(i + 1) % len(boards)]
        for key, p, c, _, order in by_board[b]:
            peer = [e for e in by_board[other] if e[0][1:] == key[1:]]
            if not peer:
                continue
            shifted.append((key, p, c, peer[0][3], order))
    n3, bad3, _ = compare(shifted, lambda p: p)
    print("control (wrong board): %d degrees, violations %d -> %s"
          % (n3, len(bad3), "fails as expected" if bad3 else "DID NOT FAIL"))
    if not bad3:
        ok = False

    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
