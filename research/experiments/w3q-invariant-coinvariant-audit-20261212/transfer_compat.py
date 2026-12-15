"""Transfer compatibility of the invariant and coinvariant tables.

Two published tables are produced by disjoint code bases:

  C^P  (invariants)   : w3q-invariant-lattice-20261211 (round 85, K2113)
                        w3q-transfer-lattice-20261211  (round 86, K2115)
  C_P  (coinvariants) : w3q-torsion-type-20261211      (round 97, K2142)

What the transfer theorem actually forces
-----------------------------------------
For a finite group P acting on a complex C of free abelian groups the transfer
N = sum_{g in P} g factors as C_P -> C^P, with kernel and cokernel annihilated
by |P|.  Consequences:

  * the free ranks of H_*(C_P) and H_*(C^P) agree in every degree;
  * the q-primary parts agree for every prime q not dividing |P|.

On the Sylow-p rows |P| is a power of p, so the two tables must agree on every
other prime.  On the global rows |G| = 51840 = 2^7 * 3^4 * 5, so the transfer
forces nothing about the 2-, 3- and 5-parts.  That asymmetry is the point of
this script: the round 99 suspicion of an engine defect was based on reading
K2118 as claiming C^H = L integrally.  K2118 measures only
rank H_*(L) = rank H_*(C^H); it never claims that, so no contradiction follows
from a difference in the 3-part.

Honest limitation, measured below and reported with the result: on the
Sylow-2 rows every torsion value in both tables is a power of 2, so the
"other primes agree" test has no content there.  It is vacuous, and the
script says so instead of counting it as a pass.  What does have content is
(i) rank agreement, on degrees whose rank is nonzero, and (ii) the check that
both engines independently report p-primary torsion on the Sylow-p rows.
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
OUT = os.path.join(HERE, "output", "transfer_compat.json")

BOARDS = {"doily": "doily", "GQ(2,4)": "GQ(2,4)", "W(3,3)": "W(3,3)",
          "H(3,4)": "H(3,4)"}
SIDES = {"M": "M", "delta": "delta"}


def strip_prime(factors, q):
    out = []
    for f in factors:
        f = int(f)
        if f <= 1:
            continue
        while f % q == 0:
            f //= q
        if f > 1:
            out.append(f)
    return out


def prime_support(factors):
    s = set()
    for f in factors:
        f = int(f)
        d = 2
        while d * d <= f:
            while f % d == 0:
                s.add(d)
                f //= d
            d += 1
        if f > 1:
            s.add(f)
    return s


def entries(tr, ty):
    cov = {}
    for row in ty["rows"]:
        cov[(row["board"], row["side"], row["subgroup"])] = row
    out = []
    for board, bv in sorted(tr["boards"].items()):
        for side, sv in sorted(bv["sides"].items()):
            for label in sorted(sv["rows"]):
                p = sv["rows"][label]["p"]
                key = (BOARDS.get(board, board), SIDES.get(side, side), label)
                if key not in cov:
                    continue
                inv = {d[0]: (d[1], d[2])
                       for d in sv["rows"][label]["homology"]}
                out.append({
                    "board": key[0], "side": key[1], "label": label,
                    "prime": (int(p) if p is not None else None),
                    "order": int(sv["rows"][label]["order"]),
                    "coinvariant": cov[key], "invariant": inv,
                })
    return out


def main():
    tr = json.load(open(TRANSFER, encoding="utf-8"))
    ty = json.load(open(TYPES, encoding="utf-8"))
    ents = entries(tr, ty)

    report = {"rows": [], "totals": {}}
    rank_checked = rank_agree = 0
    rank_nonzero = 0
    other_prime_checked = other_prime_content = other_prime_bad = 0
    cov_primary = inv_primary = 0
    sylow_degrees = 0

    for e in ents:
        c, inv, p = e["coinvariant"], e["invariant"], e["prime"]
        row = {"board": e["board"], "side": e["side"], "label": e["label"],
               "prime": p, "order": e["order"], "degrees": []}
        for deg in c["degrees"]:
            k = deg["degree"]
            cv_rank, cv_tor = deg["free"], [f for f in deg["factors"] if f > 1]
            iv_rank, iv_tor = inv.get(k, (0, []))
            iv_tor = [f for f in iv_tor if f > 1]
            rec = {"degree": k,
                   "coinvariant": [cv_rank, cv_tor],
                   "invariant": [iv_rank, iv_tor],
                   "rank_agree": cv_rank == iv_rank}
            rank_checked += 1
            rank_agree += int(rec["rank_agree"])
            rank_nonzero += int(cv_rank > 0 or iv_rank > 0)

            if p is not None:
                sylow_degrees += 1
                if all(f == 1 or f % p == 0 for f in [1]) and \
                        prime_support(cv_tor) <= {p}:
                    cov_primary += 1
                if prime_support(iv_tor) <= {p}:
                    inv_primary += 1
                q = p
                for q2 in sorted(prime_support(cv_tor) | prime_support(iv_tor)):
                    if q2 == q:
                        continue
                    other_prime_checked += 1
                    if strip_prime(cv_tor, q) != strip_prime(iv_tor, q):
                        other_prime_bad += 1
                    else:
                        other_prime_content += 1
            row["degrees"].append(rec)
        report["rows"].append(row)

    report["totals"] = {
        "rows": len(ents),
        "rank_checked": rank_checked,
        "rank_agree": rank_agree,
        "rank_nonzero_degrees": rank_nonzero,
        "sylow_degrees": sylow_degrees,
        "sylow_coinvariant_p_primary": cov_primary,
        "sylow_invariant_p_primary": inv_primary,
        "other_prime_comparisons": other_prime_checked,
        "other_prime_agreeing": other_prime_content,
        "other_prime_violations": other_prime_bad,
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(report, open(OUT, "w", encoding="utf-8"),
              indent=1, sort_keys=True, ensure_ascii=False)

    t = report["totals"]
    print("rows %d, degrees %d" % (t["rows"], t["rank_checked"]))
    print("rank agreement: %d/%d  (degrees with nonzero rank: %d)"
          % (t["rank_agree"], t["rank_checked"], t["rank_nonzero_degrees"]))
    print("Sylow rows: %d degrees; coinvariant p-primary %d, invariant p-primary %d"
          % (t["sylow_degrees"], t["sylow_coinvariant_p_primary"],
             t["sylow_invariant_p_primary"]))
    print("other-prime comparisons: %d, agreeing %d, violating %d"
          % (t["other_prime_comparisons"], t["other_prime_agreeing"],
             t["other_prime_violations"]))

    # The global row is where the two tables disagree; name the differences.
    print("\nglobal-row differences (primes dividing |G| = 2^7*3^4*5 are allowed):")
    ndiff = 0
    for row in report["rows"]:
        if row["prime"] is not None:
            continue
        for rec in row["degrees"]:
            cv_t, iv_t = rec["coinvariant"][1], rec["invariant"][1]
            if strip_prime(cv_t, 2) != strip_prime(iv_t, 2) or cv_t != iv_t:
                supp = prime_support(cv_t) | prime_support(iv_t)
                ndiff += 1
                print("  %-10s %-6s k=%d  cov %s  inv %s  primes %s%s"
                      % (row["board"], row["side"], rec["degree"], cv_t, iv_t,
                         sorted(supp),
                         "" if supp <= {2, 3, 5} else "  <-- OUTSIDE |G|"))
    print("  total differing degrees: %d" % ndiff)

    ok = (t["rank_agree"] == t["rank_checked"]
          and t["other_prime_violations"] == 0
          and t["sylow_coinvariant_p_primary"] == t["sylow_degrees"]
          and t["sylow_invariant_p_primary"] == t["sylow_degrees"])
    print("\nverdict:", "OK" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
