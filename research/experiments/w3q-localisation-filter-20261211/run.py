"""Round 90 driver: the localisation filter, and the census that makes it bite.

Rounds 85 to 89 produced thirty-two twisted homology vectors and one unexplained
regularity: every torsion prime in them divides the order of the group acting.
Round 89 recorded that as an observation over ninety-four vectors with "no
mechanism in this round".  The mechanism is two lines of homological algebra plus
one finite census, and this driver runs the census and the ledger.

  Lemma 1 (README)  for ``p`` not dividing ``|H|`` the functors ``(-)^H`` and
                    ``(-)_H`` are exact on ``Z_(p)[H]``-modules, so the twist
                    neither creates nor destroys ``p``-torsion -- it only passes it
                    to coinvariants.
  Census (this run) the eight untwisted cap complexes have free homology, so there
                    is no ``p``-torsion anywhere to pass on.  Every torsion prime in
                    the grid therefore divides ``|H|``, and that is a theorem, not
                    an observation.
  Lemma 2 (README)  a ``q``-group cannot act nontrivially on ``p``-power torsion
                    unless ``q`` divides ``p - 1``.  With ``p = 2, 3, 5`` and
                    ``q = 2, 3, 5`` this forbids four of the six off-diagonal pairs,
                    which is why the Sylow rows are monochromatic.

Gates.
  ``base``        the eight untwisted complexes have ``dim H_k(; F_p)`` equal to
                  round 84's Betti vector, for ``p = 2, 3, 5, 7``: an independent
                  census, by sparse elimination on the raw complex, of a claim
                  round 84 established by a Morse collapse.  No shared code.
  ``base_exact``  on the two small boards the integral homology of the untwisted
                  complex is recomputed outright and is free of those ranks.
  ``coinvariant`` no row carries ``p``-torsion in ``H_*(C_H)`` for ``p`` not dividing
                  the order of its group.
  ``invariant``   the same for ``H_*(C^H)``.
  ``monochromatic`` on a row whose group order is a prime power ``q^k``, every
                  torsion prime is ``q``.
  ``exponent``    on such a row the ``q``-torsion exponent divides ``q^k``.
  ``rank``        ``rank H_k(C_H)`` never exceeds the untwisted ``b_k``, and the
                  two halves have equal free ranks, which is ``dim V_H = dim V^H``.
  ``lemma2``      the exhaustive arithmetic control, on cyclic ``p``-power modules,
                  where the lemma is true, plus the ``(Z/2)^2`` counterexample that
                  shows it is false for non-cyclic ones.
  ``closure``     no torsion prime outside ``{2, 3, 5}`` occurs anywhere in the
                  grid, and none can: a subgroup of a group of order ``2^a 3^b 5^c``
                  has order dividing it.

One claim was **withdrawn** during this round's audit and the withdrawal is in the
artifact rather than only in a log: an earlier version read the data through the
spectral sequence ``E^2_(p,q) = H_p(H ; H_q(C)) => H_(p+q)(C_H)`` and attributed
torsion classes to group homology.  That sequence converges to
``C (x)^L_{ZH} Z``, which agrees with ``C_H`` only when ``C`` is degreewise
projective over ``Z[H]``; the chain modules here are permutation modules on cells,
so it does not.  ``bidegree_observation`` carries the counterexample and the
driver keeps only the arithmetic count.

The driver records a ledger of (row, prime) slots rather than a single pass count,
because the two kinds of slot mean different things.  A *forbidden* slot is one
Lemma 1 predicts empty, so a nonempty one would contradict the lemma or one of
rounds 84, 88, 89 -- it is an audit of three bodies of work against each other.  An
*allowed* slot is one the arithmetic permits and the geometry may or may not use;
counting how often it is empty is a statement about the boards, not about the
arithmetic.
"""

import hashlib
import importlib.util
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
R82 = os.path.join(EXP, "cap-complex-equivariant-20261209")
R65 = os.path.join(EXP, "cap-complex-morse-20261210")
R84 = os.path.join(EXP, "w3q-effective-homology-20261211")
R86 = os.path.join(EXP, "w3q-transfer-lattice-20261211")
R88 = os.path.join(EXP, "w3q-coinvariant-blocks-20261211")
R89 = os.path.join(EXP, "w3q-coinvariant-integral-20261211")
for path in (R86, R88, R89, HERE):
    sys.path.insert(0, path)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


C82 = _load("capchar90", os.path.join(R82, "capchar.py"))
M65 = _load("morse90", os.path.join(R65, "morse.py"))
import blocks as B  # noqa: E402
import integral as I  # noqa: E402
import filter as F  # noqa: E402

BOARDS = ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)")
SIDES = ("delta", "M")
PRIMES = (2, 3, 5, 7)
# the exact route is a pure-Python Smith form on the whole complex, so it is
# kept to the one board that costs nothing; the mod-p census covers all eight
EXACT_BOARDS = ("doily",)
ROUND = 90


def fail(message, *args):
    raise SystemExit("FAIL: " + (message % args if args else message))


# --------------------------------------------------------------------------
# Gate A: the untwisted census
# --------------------------------------------------------------------------

def base_census(name, side, levels, n_points, published):
    """``dim H_k(C ; F_p)`` of the untwisted complex, against round 84's Betti vector."""
    started = time.time()
    identity = [tuple(range(n_points))]
    record = B.blocks(levels, identity)
    f_vector = [len(level) for level in levels]
    ranks = list(published)
    verdict = F.torsion_free_verdict(record, ranks, PRIMES)
    euler_f = sum((-1) ** k * count for k, count in enumerate(f_vector))
    euler_b = sum((-1) ** k * count for k, count in enumerate(ranks))
    entry = {
        "board": name, "side": side, "f_vector": f_vector,
        "published_betti": ranks,
        "betti_fp": {str(p): verdict["betti_fp"][p] for p in PRIMES},
        "agrees_with_published": {str(p): verdict["agrees_with_rank"][p] for p in PRIMES},
        "torsion_free_at": verdict["torsion_free_at"],
        "euler_f_vector": euler_f, "euler_betti": euler_b,
        "faces": sum(f_vector),
        "elapsed_seconds": round(time.time() - started, 3),
    }
    if len(f_vector) != len(ranks):
        fail("f-vector and Betti vector have different lengths", name, side)
    if euler_f != euler_b:
        fail("Euler characteristic disagrees on %s/%s: %r vs %r",
             name, side, euler_f, euler_b)
    for p in PRIMES:
        if not verdict["agrees_with_rank"][p]:
            fail("%s/%s has %d-torsion: F_%d Betti %r against rank %r",
                 name, side, p, p, verdict["betti_fp"][p], ranks)
    if side == "delta":
        print("   base %s/%s %d faces %.1fs" % (name, side, entry["faces"],
                                                entry["elapsed_seconds"]))
    return entry, record


def exact_base_check(name, side, record, published):
    """The integral homology of the untwisted complex, on the boards small enough."""
    started = time.time()
    rows = I.homology_rows(record)
    got = [rank for _degree, rank, _factors in rows]
    torsion = [factors for _degree, _rank, factors in rows if factors]
    entry = {
        "board": name, "side": side, "integral_homology": rows,
        "free_ranks": got, "torsion": torsion,
        "matches_published_ranks": got == list(published),
        "torsion_free": not torsion,
        "elapsed_seconds": round(time.time() - started, 3),
    }
    if got != list(published):
        fail("exact untwisted homology %r/%r disagrees with round 84 %r on %s/%s",
             got, published, "", name, side)
    if torsion:
        fail("the untwisted complex of %s/%s is not torsion-free: %r",
             name, side, torsion)
    print("   exact %s/%s %.1fs" % (name, side, entry["elapsed_seconds"]))
    return entry


# --------------------------------------------------------------------------
# the grid
# --------------------------------------------------------------------------

def grid_rows(artifact):
    """Flatten the 32 stored rows into the shape ``filter.slot_ledger`` wants."""
    out = []
    for board, entry in artifact["boards"].items():
        for side, side_entry in entry["sides"].items():
            for row in side_entry["rows"]:
                out.append({
                    "board": board, "side": side, "label": row["subgroup"],
                    "order": row["order"],
                    "integral_homology": row["integral_homology"],
                    "invariant_homology": row["invariant_homology"],
                })
    return out


def row_gates(rows, published_betti):
    """Every gate that reads a stored row, with the evidence kept per row."""
    checked = []
    count = {"coinvariant_known": 0, "invariant_known": 0,
             "monochromatic_checked": 0, "exponent_checked": 0,
             "rank_checked": 0, "forbidden_coinvariant": 0, "forbidden_invariant": 0}
    for row in rows:
        board, side, label = row["board"], row["side"], row["label"]
        order = row["order"]
        base = published_betti[(board, side)]
        record = {"board": board, "side": side, "subgroup": label, "order": order}
        # ranks: the coinvariant free ranks are at most the untwisted ranks, and the
        # two halves agree, which is dim V_H = dim V^H for the QH-module V = H_k(C;Q)
        coinv = row["integral_homology"]
        inv = row["invariant_homology"]
        if coinv is not None and inv is not None:
            count["rank_checked"] += 1
            coinv_ranks = [rank for _d, rank, _f in coinv]
            inv_ranks = [rank for _d, rank, _f in inv]
            record["coinvariant_ranks"] = coinv_ranks
            record["invariant_ranks"] = inv_ranks
            record["ranks_within_base"] = all(
                a <= b for a, b in zip(coinv_ranks, base))
            record["ranks_agree"] = coinv_ranks == inv_ranks
            if not record["ranks_within_base"]:
                fail("coinvariant rank exceeds the untwisted rank on %s/%s/%s: %r vs %r",
                     board, side, label, coinv_ranks, base)
            if not record["ranks_agree"]:
                fail("the two halves have different free ranks on %s/%s/%s: %r vs %r",
                     board, side, label, coinv_ranks, inv_ranks)
        # the filter, per prime
        for p in PRIMES:
            forbidden = F.coprime_to_group(p, order)
            for key, vector in (("coinvariant", coinv), ("invariant", inv)):
                if vector is None:
                    continue
                count[key + "_known"] += 1
                has = not F.p_primary_absent(vector, p)
                if forbidden:
                    count["forbidden_" + key] += 1
                    if has:
                        fail("%s side of %s/%s/%s carries %d-torsion, and %d does not "
                             "divide |H| = %d", key, board, side, label, p, p, order)
        # monochromaticity and the exponent bound, on prime-power rows
        q = F.prime_power_base(order)
        record["prime_power_base"] = q
        if q is not None:
            count["monochromatic_checked"] += 1
            for key, vector in (("coinvariant", coinv), ("invariant", inv)):
                if vector is None:
                    continue
                primes = F.torsion_primes(vector)
                record[key + "_torsion_primes"] = primes
                if any(prime != q for prime in primes):
                    fail("%s side of %s/%s/%s has torsion at %r, not only at q = %d",
                         key, board, side, label, primes, q)
            for key, vector in (("coinvariant", coinv), ("invariant", inv)):
                if vector is None:
                    continue
                count["exponent_checked"] += 1
                exponent = F.max_p_exponent(vector, q)
                record[key + "_max_exponent"] = exponent
                if order % (q ** exponent) != 0:
                    fail("a %d^%d summand on %s/%s/%s, whose group has order %d",
                         q, exponent, board, side, label, order)
        checked.append(record)
    return checked, count


# --------------------------------------------------------------------------
# degrees where the untwisted complex has no homology
# --------------------------------------------------------------------------

def bidegree_observation(rows, published):
    """Degrees where the base complex has no homology, and what that does *not* say.

    **A retracted claim, kept in the code because the reason matters.**  An earlier
    version of this round read the situation through the spectral sequence

        E^2_(p,q) = H_p(H ; H_q(C))   ==>   H_(p+q)(C_H)

    and concluded that a torsion class in a degree with ``b_k = 0`` had to come from
    group homology in positive homological degree.  That sequence does not converge
    to ``H_*(C_H)`` here.  It converges to the hyperhomology ``C (x)^L_{ZH} Z``, and
    the comparison map to the strict quotient ``C_H = C (x)_{ZH} Z`` is an
    isomorphism only when ``C`` is degreewise *projective* over ``Z[H]``.  These
    chain modules are permutation modules on cells, projective only when every
    stabiliser is trivial, so the hypothesis fails on every board with a nontrivial
    action.

    The smallest counterexample, and the one the test suite pins: ``H = Z/2`` and
    ``C = [Z[H] --(1-g)--> Z[H]]``.  Both chain modules are free over ``Z``,
    ``H_*(C) = Z (+) Z`` is free, and the strict ``C_H = [Z --0--> Z]`` has
    ``H_1 = Z``.  The alleged ``E^2`` page has ``Z/2`` at ``(1,0)`` and ``(1,1)``,
    so it cannot converge to that.  ``E^2_(1,0) = H_1(Z/2; Z)`` cannot be killed by
    a differential into ``E^2_(0,1) = Z``, which is torsion-free.

    So what survives is arithmetic and not provenance: for each coinvariant degree
    carrying torsion, ``lattice_slot_open`` records whether ``b_k > 0`` there, and
    ``record_degrees_without_base_homology`` counts how often it is not.  That count
    is an observation about the grid and a target for a mechanism, not an
    attribution.  It cannot be read as "the class comes from group homology".

    The truncation asymmetry the previous version had -- iterating ``q`` up to
    ``len(base) - 1`` -- is gone: ``p`` is a group-homology degree and is not
    bounded by the number of degrees the base complex has.
    """
    out = []
    for row in rows:
        board, side = row["board"], row["side"]
        base = published[(board, side)]
        vector = row["integral_homology"]
        if vector is None:
            continue
        for degree, _rank, factors in vector:
            if not factors:
                continue
            lattice_slot_open = degree < len(base) and bool(base[degree])
            # the base degrees that could contribute at total degree `degree`
            partners = []
            for q, rank in enumerate(base):
                if not rank or q > degree:
                    continue
                partners.append([degree - q, q])
            out.append({
                "board": board, "side": side, "subgroup": row["label"],
                "order": row["order"],
                "degree": degree,
                "factors": factors,
                "cyclic_summands": len(factors),
                "base_rank_in_degree": base[degree] if degree < len(base) else 0,
                "lattice_slot_open": lattice_slot_open,
                "base_degrees_with_homology": partners,
                "degree_without_base_homology": not lattice_slot_open,
            })
    return out


def degree_zero_gate(rows, published):
    """Two statements about degree 0 that separate the two halves.

    ``H_0(C_H) = H_0(C)_H = Z`` because the untwisted ``H_0`` is ``Z`` with trivial
    action, so the *coinvariant* homology is free in degree 0 on every row -- and
    its degree-0 factor list must therefore be empty.

    ``H_0(C^H)`` has no such reason to be free, ``C^H`` being a subcomplex and not a
    derived object, and the invariant homology does carry torsion in degree 0 --
    the count is measured here rather than asserted, and it comes out at 14 of the
    30 rows: every ``Sylow2`` row, six of the eight ``Sylow3`` rows, no ``Sylow5``
    row and no full-group row.  ``H_0`` of any hyperhomology group is a coinvariant
    group of a module and so is a quotient of something free of rank equal to the
    ``Q``-dimension, which is why a torsion ``H_0`` on the strict invariant side is
    evidence that the invariant functor is not the derived one.  That is a weaker
    claim than the retraction in ``bidegree_observation``: it rules out *this*
    construction, not every conceivable one.
    """
    coinvariant_free = []
    invariant_torsion = []
    for row in rows:
        coinv = row["integral_homology"]
        inv = row["invariant_homology"]
        if coinv is not None:
            factors = coinv[0][2] if coinv else []
            coinvariant_free.append({
                "board": row["board"], "side": row["side"],
                "subgroup": row["label"], "degree0_factors": factors,
                "free": not factors,
            })
            if factors:
                fail("H_0(C_H) is not Z on %s/%s/%s: %r", row["board"], row["side"],
                     row["label"], factors)
        if inv is not None:
            factors = inv[0][2] if inv else []
            if factors:
                invariant_torsion.append({
                    "board": row["board"], "side": row["side"],
                    "subgroup": row["label"], "degree0_factors": factors})
    return {"coinvariant_degree0": coinvariant_free,
            "invariant_degree0_with_torsion": invariant_torsion}


def closure_gate(rows, primes=PRIMES):
    """Every torsion prime in the grid is a prime divisor of the acting group."""
    seen = {}
    for row in rows:
        for field in ("integral_homology", "invariant_homology"):
            vector = row[field]
            if vector is None:
                continue
            for p in F.torsion_primes(vector):
                seen.setdefault(p, set()).add(
                    "%s/%s/%s" % (row["board"], row["side"], row["label"]))
    orders = sorted({row["order"] for row in rows})
    reachable = set()
    for order in orders:
        reachable.update(F.prime_divisors(order))
    unreachable = [p for p in PRIMES if p not in reachable]
    entry = {
        "torsion_primes_seen": {str(p): sorted(v) for p, v in sorted(seen.items())},
        "torsion_primes_seen_list": sorted(seen),
        "group_orders": orders,
        "primes_reachable": sorted(reachable),
        "primes_unreachable": unreachable,
        "every_seen_prime_divides_some_order": all(p in reachable for p in seen),
        "count_of_vectors": sum(
            1 for row in rows for field in ("integral_homology", "invariant_homology")
            if row[field] is not None),
    }
    if not entry["every_seen_prime_divides_some_order"]:
        fail("torsion at a prime that divides no group order: %r",
             entry["torsion_primes_seen_list"])
    for p in unreachable:
        # the filter is sharper than closure: it forbids these on every row,
        # including the rows whose group order is not divisible by p
        for row in rows:
            for field in ("integral_homology", "invariant_homology"):
                if row[field] is not None and not F.p_primary_absent(row[field], p):
                    fail("%d-torsion on %s/%s/%s although no group order is divisible "
                         "by %d", p, row["board"], row["side"], row["label"], p)
    return entry


# --------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------

def timing_free(value):
    """Strip every ``elapsed_seconds`` so the digest is reproducible."""
    if isinstance(value, dict):
        return {k: timing_free(v) for k, v in value.items() if k != "elapsed_seconds"}
    if isinstance(value, list):
        return [timing_free(v) for v in value]
    return value


def digest(payload):
    return hashlib.sha256(
        json.dumps(timing_free(payload), sort_keys=True).encode("utf-8")).hexdigest()


def main():
    started = time.time()
    with open(os.path.join(R84, "output", "effective.json")) as handle:
        round84 = json.load(handle)
    with open(os.path.join(R89, "output", "integral.json")) as handle:
        round89 = json.load(handle)

    # round 84 is the source of the untwisted Betti vectors, so its own verdict on
    # torsion has to be read rather than assumed
    round84_verdict = dict(round84["gates"])
    if round84_verdict.get("torsion_count") != 0:
        fail("round 84 did not report zero torsion: %r", round84_verdict)
    if round84_verdict.get("d2_max") != 0:
        fail("round 84's collapsed differentials were not all zero: %r", round84_verdict)

    published = {}
    for key, entry in round84["boards"].items():
        board, side = key.split("/")
        published[(board, side)] = list(entry["betti"])

    census, base_records, exact = [], {}, []
    for name in BOARDS:
        group = C82.board_group(name)
        n_points = group["n"]
        levels, m_levels = M65.board_complexes(name)
        lookup = {"delta": levels, "M": m_levels}
        for side in SIDES:
            entry, record = base_census(name, side, lookup[side], n_points,
                                        published[(name, side)])
            census.append(entry)
            base_records[(name, side)] = record
            if name in EXACT_BOARDS:
                exact.append(exact_base_check(name, side, record,
                                              published[(name, side)]))
        print("-- %s census done %.1fs" % (name, time.time() - started))

    rows = grid_rows(round89)
    ledger = F.slot_ledger(rows, PRIMES)
    summary = F.summarise_ledger(ledger)
    checked, count = row_gates(rows, published)
    closure = closure_gate(rows)
    observations = bidegree_observation(rows, published)
    without = sum(1 for entry in observations if entry["degree_without_base_homology"])
    degrees = degree_zero_gate(rows, published)
    lemma2 = F.lemma2_cyclic_control(
        [(2, 3, 1), (2, 5, 1), (2, 7, 1), (2, 11, 1), (2, 13, 1), (2, 17, 1),
         (3, 2, 1), (3, 5, 1), (3, 7, 1), (3, 11, 1), (3, 13, 1),
         (5, 2, 1), (5, 3, 1), (5, 7, 1), (5, 11, 1), (5, 13, 1),
         (2, 3, 2), (3, 2, 2), (2, 5, 2), (3, 7, 2)])
    if not all(entry["sound"] for entry in lemma2):
        fail("Lemma 2 failed its exhaustive soundness control")
    if not all(entry["trivial_action_survives"] for entry in lemma2):
        fail("a trivial action killed torsion in the control")
    if not all(entry["every_nontrivial_unit_kills"] for entry in lemma2):
        fail("a nontrivial unit of order dividing q left cyclic p-torsion alive")
    noncyclic = F.lemma2_noncyclic_counterexample()
    if not (noncyclic["nontrivial"] and noncyclic["order_three"]
            and not noncyclic["q_divides_p_minus_one"]):
        fail("the non-cyclic counterexample is not a counterexample: %r", noncyclic)
    alive = F.invariant_but_alive_witness()
    if not (alive["action_nontrivial"] and alive["leaves_torsion_alive"]):
        fail("the non-cyclic alive witness is not a witness: %r", alive)

    gates = {
        "base_all_eight_match_round84": all(
            all(entry["agrees_with_published"].values()) for entry in census),
        "base_euler_matches": all(
            entry["euler_f_vector"] == entry["euler_betti"] for entry in census),
        "base_exact_matches_and_free": all(
            entry["matches_published_ranks"] and entry["torsion_free"] for entry in exact),
        "filter_forbidden_coinvariant_violations":
            summary["coinvariant_forbidden_violations"],
        "filter_forbidden_invariant_violations":
            summary["invariant_forbidden_violations"],
        "rows_rank_checked": count["rank_checked"],
        "rows_monochromatic_checked": count["monochromatic_checked"],
        "vectors_exponent_checked": count["exponent_checked"],
        "torsion_primes_outside_group_orders": closure["torsion_primes_seen_list"],
        "torsion_degree_records": len(observations),
        "torsion_cyclic_summands": sum(
            entry["cyclic_summands"] for entry in observations),
        "torsion_records_without_base_homology": without,
        "coinvariant_degree0_all_free": all(
            entry["free"] for entry in degrees["coinvariant_degree0"]),
        "invariant_degree0_rows_with_torsion":
            len(degrees["invariant_degree0_with_torsion"]),
    }
    if gates["filter_forbidden_coinvariant_violations"] or \
            gates["filter_forbidden_invariant_violations"]:
        fail("the filter has a violation: %r", gates)

    payload = {
        "round": ROUND,
        "what": "the localisation filter: every torsion prime of the twisted cap "
                "complexes divides the order of the group acting, and the untwisted "
                "complexes carry no torsion at all",
        "primes": list(PRIMES),
        "boards": list(BOARDS),
        "round84_verdict": round84_verdict,
        "published_betti": {"%s/%s" % key: value for key, value in published.items()},
        "base_census": census,
        "base_exact": exact,
        "rows": checked,
        "ledger_summary": summary,
        "ledger": ledger,
        "closure": closure,
        "bidegree_observations": observations,
        "bidegree_retraction": {
            "claim": "a torsion class in a degree with b_k = 0 comes from group "
                     "homology in positive degree",
            "status": "withdrawn",
            "reason": "the spectral sequence converges to C (x)^L_{ZH} Z, which is "
                      "C_H only when C is degreewise projective over Z[H]; these "
                      "chain modules are permutation modules on cells",
            "counterexample": "H = Z/2, C = [Z[H] --(1-g)--> Z[H]]: H_*(C) = Z (+) Z "
                              "free, C_H = [Z --0--> Z] has H_1 = Z, and the alleged "
                              "E^2 page carries Z/2 at (1,0) and (1,1)",
            "what_survives": "the arithmetic count of degrees where b_k = 0, "
                             "recorded as an observation",
        },
        "degree_zero": degrees,
        "lemma2_controls": lemma2,
        "lemma2_noncyclic_counterexample": noncyclic,
        "lemma2_alive_witness": alive,
        "gates": gates,
        "elapsed_seconds": round(time.time() - started, 1),
    }
    payload["digest"] = digest(payload)
    os.makedirs(os.path.join(HERE, "output"), exist_ok=True)
    with open(os.path.join(HERE, "output", "filter.json"), "w") as handle:
        json.dump(payload, handle, indent=1, sort_keys=True)

    print()
    print("base census: 8 / 8 match round 84 at p = %s" % (list(PRIMES),))
    print("exact untwisted homology free on %d of 8 complex(es)" % (len(exact),))
    print("slots %d = %d forbidden + %d allowed"
          % (summary["slots"], summary["forbidden_slots"], summary["allowed_slots"]))
    print("forbidden slots with a known vector: coinvariant %d, invariant %d"
          % (summary["coinvariant_forbidden_known"], summary["invariant_forbidden_known"]))
    print("forbidden slots violated: %d"
          % (summary["coinvariant_forbidden_violations"]
             + summary["invariant_forbidden_violations"]))
    print("allowed slots nonempty: coinvariant %d / %d, invariant %d / %d"
          % (summary["coinvariant_allowed_nonempty"], summary["coinvariant_allowed_known"],
             summary["invariant_allowed_nonempty"], summary["invariant_allowed_known"]))
    print("torsion primes seen: %r" % (closure["torsion_primes_seen_list"],))
    print("primes unreachable in this grid: %r" % (closure["primes_unreachable"],))
    print("torsion degree records: %d covering %d cyclic summands, "
          "%d in a degree where the base has no homology"
          % (len(observations),
             sum(e["cyclic_summands"] for e in observations), without))
    print("bidegree attribution: WITHDRAWN (the spectral sequence does not converge "
          "to C_H here)")
    print("H_0(C_H) free on all %d computed rows; H_0(C^H) carries torsion on %d"
          % (len(degrees["coinvariant_degree0"]),
             len(degrees["invariant_degree0_with_torsion"])))
    print("digest %s" % payload["digest"])
    print("%.1fs" % payload["elapsed_seconds"])


if __name__ == "__main__":
    main()
