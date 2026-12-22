"""Search for an explicit smooth cubic surface over F_4 in Frobenius class C3.

C3 = (order 2, trace -1, size 45, 27-line cycle type 2^12 1^3) has trace sequence
(t_1, t_2, t_3, t_4) = (-1, 7, -1, 7), where t_k = tr(Frob^k | NS) and
    #X(F_{q^k}) = 1 + q^{2k} + q^k t_k,   q = 4.
By census.class_table() C3 is the unique class with (t_1, t_2) = (-1, 7): the other
t_1 = -1 classes are C19 (order 4, (-1, 3)) and the two order-6 classes ((-1, 1)).

A uniformly random *smooth* cubic form over F_4 is C3 with probability
    Pr = |C3| P_C3(4) / (51840 * 4^4) = 45 * 2 / (51840 * 256) = 6.781684e-6
(Das, Table 1: P_C3(4) = 2).  With Pr[smooth] = (4-1)|PGL_4(4)| / 4^16 = 0.68945 a
uniformly random form (singular allowed) is C3 with probability 4.675e-6, so about
214k random forms are expected per hit.

Pipeline, for each uniformly random coefficient vector (20 labels in 0..3 in
census.MONO order):
  1. n4 = fast_count.count_points_fast(4, form)                 (~0.08 ms)
     t1 = (n4 - 17)//4; keep t1 == -1 (about 4% of all forms).
  2. n16 = fast_count.count_points_fast(16, E16(form))           (~2 ms)
     t2 = (n16 - 257)//16; keep t2 == 7.
     E16 = census_f4._f4_into_f16() = {0:0, 1:1, 2:6, 3:7}: the F_4 subfield of F_16
     is {0,1,6,7}; passing the F_4 labels 0..3 unchanged would count a different form.
     (The other root of x^2+x+1, 7, works too; 6 is what census_f4 uses.)
  3. gf4_smooth.is_smooth(form)                                  (~15 ms)
     keep smooth.  Singular forms may also have (t1,t2)=(-1,7); they are rejected here.
The order t1 -> t2 -> smoothness is only a speed choice: t1 removes ~96% of forms at
0.08 ms, t2 (2 ms) removes essentially all remaining non-C3 forms, and the rigorous
smoothness judge (15 ms) is run only on (t1,t2)=(-1,7) candidates.

Determinism / reproducibility
-----------------------------
The stream of uniform random forms is partitioned into fixed blocks of `block_size`
consecutive draws.  Block b uses
    rng = random.Random(int(sha256("c3-f4:<seed>:<b>").digest()[:8]))
so its contents depend only on (seed, b, block_size).  Blocks are processed in
increasing order (Pool.imap returns results in order) and the first block containing a
smooth (t1,t2)=(-1,7) form is the earliest hit block, whose first hit is returned.
The witness and the aggregate statistics are therefore independent of --workers.
Re-running with the same --seed and --block-size (and enough --max-samples) reproduces
the same coefficients; by default the whole search takes only seconds.

After a hit the script verifies it: slow cubic.count_points over F_4 and F_16, an
explicit F_4 -> F_64 embedding + slow cubic.count_points over F_64 (unless
--no-slow-f64), fast_count over F_64 and F_256 (unless --no-f256) to measure
t3 = -1 and t4 = 7, explicit unit-ideal certificates for smoothness over F_4, a
direct scan for singular F_4- and F_16-points, and a direct count of the F_4- and
F_16-rational lines (3 and 27), which confirms the 2^12 1^3 cycle type
(#Fix(Frob) = 3, Frobenius^2 = 1 on all 27 lines).

Outputs (on success):
    output/c3_f4_witness.json   the witness + verification + search statistics
    output/c3_f4_search.log     human-readable run record (--log "" disables)
"""

import argparse
import hashlib
import json
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import census  # noqa: E402
import census_f4  # noqa: E402
import cubic  # noqa: E402
import fast_count  # noqa: E402
import gf4_smooth  # noqa: E402

MONO = [tuple(e) for e in census.MONO]
NMONO = len(MONO)
TOTAL = 51840
DEFAULT_SEED = 20261222
DEFAULT_BLOCK_SIZE = 2048
DEFAULT_MAX_SAMPLES = 2_000_000
DEFAULT_WORKERS = min(8, os.cpu_count() or 1)
WITNESS_PATH = os.path.join(HERE, "output", "c3_f4_witness.json")
LOG_PATH = os.path.join(HERE, "output", "c3_f4_search.log")

C3 = {"order": 2, "trace": -1, "size": 45, "cycle_type": "2^12 1^3"}

_WORKER = {}


# --------------------------------------------------------------------------- search

def _block_rng(seed, block):
    """Deterministic RNG for block `block` of the stream belonging to `seed`."""
    digest = hashlib.sha256(("c3-f4:%d:%d" % (seed, block)).encode("ascii")).digest()
    return random.Random(int.from_bytes(digest[:8], "big"))


def _scan_block(task):
    """Scan one deterministic block of forms; return stats and the first C3 candidate."""
    seed, block, block_size = task
    rng = _block_rng(seed, block)
    E16 = _WORKER.get("E16")
    if E16 is None:
        E16 = census_f4._f4_into_f16()
        _WORKER["E16"] = E16

    tried = 0
    t1_neg1 = 0
    t2_7 = 0
    smooth_checked = 0
    smooth_ok = 0
    t1_hist = {}
    t2_hist = {}
    hit = None

    for offset in range(block_size):
        cs = [rng.randrange(4) for _ in range(NMONO)]
        if not any(cs):
            continue
        tried += 1
        form = {MONO[i]: cs[i] for i in range(NMONO) if cs[i]}

        n4 = fast_count.count_points_fast(4, form)
        t1 = (n4 - 17) // 4
        t1_hist[t1] = t1_hist.get(t1, 0) + 1
        if t1 != -1:
            continue

        t1_neg1 += 1
        n16 = fast_count.count_points_fast(16, {e: E16[c] for e, c in form.items()})
        t2 = (n16 - 257) // 16
        t2_hist[t2] = t2_hist.get(t2, 0) + 1
        if t2 != 7:
            continue

        t2_7 += 1
        smooth_checked += 1
        if not gf4_smooth.is_smooth(form):
            continue

        smooth_ok += 1
        hit = {"block": block, "offset": offset,
               "global_index": block * block_size + offset,
               "coefficients": cs, "n4": int(n4), "n16": int(n16),
               "t1": t1, "t2": t2, "smooth": True}
        break

    return {"block": block, "tried": tried, "t1_neg1": t1_neg1, "t2_7": t2_7,
            "smooth_checked": smooth_checked, "smooth_ok": smooth_ok,
            "t1_hist": t1_hist, "t2_hist": t2_hist, "hit": hit}


def run_search(seed=DEFAULT_SEED, block_size=DEFAULT_BLOCK_SIZE,
               max_samples=DEFAULT_MAX_SAMPLES, workers=DEFAULT_WORKERS,
               verbose=True):
    """Run the deterministic block search.  Returns aggregate statistics and the hit."""
    nblocks = max(1, (max_samples + block_size - 1) // block_size)
    tasks = [(seed, b, block_size) for b in range(nblocks)]
    agg = {"tried": 0, "t1_neg1": 0, "t2_7": 0, "smooth_checked": 0, "smooth_ok": 0}
    t1_hist = {}
    t2_hist = {}
    hit = None
    blocks_scanned = 0
    t0 = time.perf_counter()

    pool = None
    try:
        if workers <= 1:
            iterator = map(_scan_block, tasks)
        else:
            import multiprocessing as mp
            pool = mp.get_context("spawn").Pool(processes=workers)
            iterator = pool.imap(_scan_block, tasks, chunksize=1)

        for res in iterator:
            blocks_scanned += 1
            for key in agg:
                agg[key] += res[key]
            for key, val in res["t1_hist"].items():
                t1_hist[key] = t1_hist.get(key, 0) + val
            for key, val in res["t2_hist"].items():
                t2_hist[key] = t2_hist.get(key, 0) + val
            if res["hit"] is not None:
                hit = res["hit"]
                break
            if verbose and blocks_scanned % 20 == 0:
                print("  ... block %d/%d  tried=%d  t1=-1: %d  (t1,t2)=(-1,7): %d  "
                      "smooth: %d  %.1fs"
                      % (blocks_scanned, nblocks, agg["tried"], agg["t1_neg1"],
                         agg["t2_7"], agg["smooth_ok"], time.perf_counter() - t0),
                      flush=True)
    finally:
        if pool is not None:
            pool.terminate()
            pool.join()

    seconds = time.perf_counter() - t0
    return {"seed": seed, "block_size": block_size,
            "max_samples_budget": max_samples, "blocks_available": nblocks,
            "workers": workers, "blocks_scanned": blocks_scanned,
            "tried": agg["tried"], "t1_neg1": agg["t1_neg1"], "t2_7": agg["t2_7"],
            "smooth_checked": agg["smooth_checked"], "smooth_ok": agg["smooth_ok"],
            "t1_hist": t1_hist, "t2_hist": t2_hist,
            "seconds": seconds, "hit": hit}


# ----------------------------------------------------------------------- embeddings

def f4_embedding(q):
    """Explicit ring embedding F_4 -> F_q for q = 2^{2m}: {0:0, 1:1, 2:w, 3:w+1}."""
    if q == 16:
        return dict(census_f4._f4_into_f16())
    if q == 4:
        return {0: 0, 1: 1, 2: 2, 3: 3}
    F = census.field(q)
    for x in range(2, q):
        if F.mul(x, x) == F.add(x, F.one):
            return {0: 0, 1: 1, 2: x, 3: F.add(x, F.one)}
    raise RuntimeError("no root of x^2+x+1 found in F_%d" % q)


def embedding_is_homomorphism(q, emb):
    """Check the map commutes with + and * on all 16 pairs (and is injective)."""
    F = census.field(q)
    F4 = census.field(4)
    if len(set(emb.values())) != 4:
        return False
    for a in range(4):
        for b in range(4):
            if emb[F4.add(a, b)] != F.add(emb[a], emb[b]):
                return False
            if emb[F4.mul(a, b)] != F.mul(emb[a], emb[b]):
                return False
    return True


# --------------------------------------------------------------------- verification

def _cycle_type_string(ct):
    counts = {}
    for x in ct:
        counts[x] = counts.get(x, 0) + 1
    parts = []
    for val in sorted(counts, reverse=True):
        parts.append("%d^%d" % (val, counts[val]) if counts[val] > 1 else str(val))
    return " ".join(parts)


def coefficients_sha256(cs):
    """sha256 of the UTF-8 bytes of json.dumps(cs, separators=(',', ':'))."""
    payload = json.dumps([int(c) for c in cs], separators=(",", ":")).encode("ascii")
    return hashlib.sha256(payload).hexdigest()


def smoothness_certificates(form):
    """Reconstruct and verify an explicit unit-ideal certificate for each chart."""
    import gf4_certificate
    out = []
    for i, gens in enumerate(gf4_smooth.chart_systems(form)):
        rec = {"chart": i, "deg": None, "rows": 0, "verified": False}
        for deg in range(2, gf4_smooth.MAX_DEGREE + 1):
            combo, rows = gf4_certificate.certificate(gens, deg)
            if combo is not None:
                ok, _acc = gf4_certificate.check_certificate(gens, rows, combo, deg)
                rec = {"chart": i, "deg": deg, "rows": len(rows), "verified": bool(ok)}
                break
        out.append(rec)
    return out


def direct_singular_scan(q, emb, form):
    """Count PG(3,F_q) points at which all four partial derivatives vanish."""
    F = census.field(q)
    parts = [{e: F.mul(F.one, emb[c]) for e, c in p.items()}
             for p in gf4_smooth.partial_forms(form)]
    total = 0
    bad = 0
    for pt in cubic.points(F, 4):
        total += 1
        if all(cubic.cubic_eval(F, p, pt) == F.zero for p in parts):
            bad += 1
    return {"points_PG3": total, "common_zeros_of_partials": bad}


def verify_coefficients(cs, slow_f64=True, count_f256=True):
    """Verify a coefficient list; return a verification record (raises on mismatch)."""
    cs = [int(c) for c in cs]
    if len(cs) != NMONO or any(c not in (0, 1, 2, 3) for c in cs):
        raise ValueError("coefficient list must have 20 entries in 0..3")
    if not any(cs):
        raise ValueError("zero form is not a cubic surface")
    form = {MONO[i]: cs[i] for i in range(NMONO) if cs[i]}

    # --- smoothness over F_4: unit-ideal judge and explicit certificates ----------
    smooth = gf4_smooth.is_smooth(form)
    certs = smoothness_certificates(form)
    certs_all = len(certs) == 4 and all(c["verified"] for c in certs)
    if not smooth or not certs_all:
        raise AssertionError("form is not certified smooth over F_4")

    # --- subfield embeddings (F_4 = {0,1,w,w+1}, w^2 = w+1) ----------------------
    E16 = f4_embedding(16)
    E64 = f4_embedding(64)
    E256 = f4_embedding(256)
    emb_ok = {"16": embedding_is_homomorphism(16, E16),
              "64": embedding_is_homomorphism(64, E64),
              "256": embedding_is_homomorphism(256, E256)}
    if not all(emb_ok.values()):
        raise AssertionError("F_4 embedding is not a ring homomorphism")

    # --- point counts: slow cubic.count_points (search-independent) --------------
    F4 = census.field(4)
    F16 = census.field(16)
    n4 = cubic.count_points(F4, {e: F4.mul(F4.one, c) for e, c in form.items()})
    n16 = cubic.count_points(F16, {e: F16.mul(F16.one, E16[c]) for e, c in form.items()})

    # --- point counts: fast counters + explicit embeddings ------------------------
    f4 = fast_count.count_points_fast(4, form)
    f16 = fast_count.count_points_fast(16, {e: E16[c] for e, c in form.items()})
    f64 = fast_count.count_points_fast(64, {e: E64[c] for e, c in form.items()})
    f256 = None
    if count_f256:
        t_f256 = time.perf_counter()
        f256 = fast_count.count_points_fast(256, {e: E256[c] for e, c in form.items()})
        f256_seconds = time.perf_counter() - t_f256

    n64 = None
    n64_seconds = None
    if slow_f64:
        F64 = census.field(64)
        t_slow64 = time.perf_counter()
        n64 = cubic.count_points(F64, {e: F64.mul(F64.one, E64[c]) for e, c in form.items()})
        n64_seconds = time.perf_counter() - t_slow64

    counts = {"4": int(n4), "16": int(n16), "64": int(n64 if n64 is not None else f64)}
    if counts != {"4": 13, "16": 369, "64": 4033}:
        raise AssertionError("unexpected counts: %r" % (counts,))
    if n4 != f4 or n16 != f16 or (n64 is not None and n64 != f64):
        raise AssertionError("fast_count disagrees with cubic.count_points")

    t1 = (n4 - 17) // 4
    t2 = (n16 - 257) // 16
    t3 = (counts["64"] - 4097) // 64
    t4 = (f256 - 65537) // 256 if f256 is not None else None

    # --- class table: (t1,t2)=(-1,7) must single out C3 ---------------------------
    table = census.class_table()
    prefix = sorted(k for k in table if k[0] == t1 and k[1] == t2)
    if len(prefix) != 1:
        raise AssertionError("(t1,t2)=(%d,%d) does not single out a class: %r"
                             % (t1, t2, prefix))
    key = prefix[0]
    desc = table[key]
    got_class = {"order": int(desc["order"]), "trace": int(desc["trace"]),
                 "size": int(desc["size"]),
                 "cycle_type": _cycle_type_string(desc["cycle_type"])}
    if got_class != C3:
        raise AssertionError("class descriptor is not C3: %r" % (got_class,))
    if list(key) != [-1, 7, -1, 7]:
        raise AssertionError("unexpected class key: %r" % (list(key),))
    if t3 != key[2] or (t4 is not None and t4 != key[3]):
        raise AssertionError("measured traces do not match the class key: %r" % (list(key),))

    trace_sequence = [t1, t2, t3, (t4 if t4 is not None else key[3])]
    if trace_sequence != [-1, 7, -1, 7]:
        raise AssertionError("unexpected trace sequence: %r" % (trace_sequence,))
    if f256 is not None and f256 != 67329:
        raise AssertionError("unexpected #X(F_256): %r" % (f256,))

    # --- direct geometric confirmation of the 27-line cycle type 2^12 1^3 -------
    # #F_q-rational lines = #Fix(Frob) = number of 1-cycles.  C3 has 3 fixed lines
    # and Frobenius^2 = 1 on all 27 lines, so 3 lines over F_4 and 27 over F_16.
    import lines_on_surface
    form16 = {e: E16[c] for e, c in form.items()}
    lines4 = lines_on_surface.count_lines(form, 4)
    lines16 = lines_on_surface.count_lines(form16, 16)
    if lines4 != 3 or lines16 != 27:
        raise AssertionError("unexpected rational line counts: %r, %r"
                             % (lines4, lines16))

    # --- direct scan: no F_q-point of PG(3,q) is singular (q=4,16) --------------
    singular4 = direct_singular_scan(4, {0: 0, 1: 1, 2: 2, 3: 3}, form)
    singular16 = direct_singular_scan(16, E16, form)
    if (singular4["common_zeros_of_partials"]
            or singular16["common_zeros_of_partials"]):
        raise AssertionError("found a singular rational point")

    verification = {
        "counts_verified": {
            "4": {"cubic_count_points": int(n4), "fast_count": int(f4), "agree": n4 == f4},
            "16": {"cubic_count_points": int(n16), "fast_count": int(f16),
                   "agree": n16 == f16},
            "64": {"cubic_count_points": (None if n64 is None else int(n64)),
                   "fast_count": int(f64),
                   "agree": (None if n64 is None else n64 == f64),
                   "cubic_seconds": (None if n64_seconds is None
                                     else round(n64_seconds, 2))},
        },
        "F256_fast_count": (None if f256 is None else int(f256)),
        "F256_seconds": (None if f256 is None else round(f256_seconds, 2)),
        "traces": {"t1": t1, "t2": t2, "t3": t3, "t4": t4},
        "smooth": {"gf4_smooth_is_smooth": bool(smooth),
                   "unit_ideal_certificates": certs,
                   "all_certificates_verified": bool(certs_all),
                   "direct_singular_scan_F4": singular4,
                   "direct_singular_scan_F16": singular16},
        "rational_lines": {"F4": int(lines4), "F16": int(lines16),
                           "cycle_type_2^12_1^3_confirmed": lines4 == 3 and lines16 == 27},
        "class_table": {"classes_with_t1_t2_(-1,7)": [list(k) for k in prefix],
                        "key": list(key),
                        "descriptor": {"order": int(desc["order"]),
                                       "trace": int(desc["trace"]),
                                       "size": int(desc["size"]),
                                       "cycle_type": _cycle_type_string(desc["cycle_type"])}},
        "embeddings": {"16": {str(k): int(v) for k, v in E16.items()},
                       "64": {str(k): int(v) for k, v in E64.items()},
                       "256": {str(k): int(v) for k, v in E256.items()}},
        "embedding_homomorphism_ok": emb_ok,
        "sha256": coefficients_sha256(cs),
    }
    return {"counts": counts, "trace_sequence": trace_sequence, "class": got_class,
            "verification": verification}


# ------------------------------------------------------------------------------ CLI

def _write_text(path, text):
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def _log_text(args, res, witness, ver):
    lines = []
    lines.append("search_c3_f4.py search log")
    lines.append("time: %s" % time.strftime("%Y-%m-%d %H:%M:%S %z"))
    lines.append("coefficients in census.MONO order; F_4 labels 0,1,2,3 = 0,1,w,w+1, w^2=w+1")
    lines.append("")
    lines.append("class target: C3, order 2, trace -1, size 45, cycle type 2^12 1^3")
    lines.append("trace sequence (t1,t2,t3,t4) = (-1,7,-1,7); #X(F_4^k)=1+4^(2k)+4^k t_k")
    lines.append("Pr[C3 | smooth] = 45*2/(51840*4^4) = 6.781684e-6;")
    lines.append("Pr[smooth] = 3*|PGL_4(4)|/4^16 = 0.689449 -> Pr[C3] = 4.675e-6 per form;")
    lines.append("expected random forms per hit ~ 213,900 (1M forms: 99.1%, 2M: 99.99%).")
    lines.append("")
    lines.append("run: seed=%d block_size=%d max_samples_budget=%d blocks_available=%d "
                 "workers=%d blocks_scanned=%d"
                 % (res["seed"], res["block_size"], res["max_samples_budget"],
                    res["blocks_available"], res["workers"], res["blocks_scanned"]))
    lines.append("seconds (search, incl. pool startup): %.3f" % res["seconds"])
    lines.append("samples tried (nonzero forms counted at q=4): %d" % res["tried"])
    lines.append("forms with t1 = -1: %d" % res["t1_neg1"])
    lines.append("forms with (t1,t2) = (-1,7) [smoothness tests]: %d" % res["t2_7"])
    lines.append("smoothness tests passed (smooth): %d" % res["smooth_ok"])
    lines.append("t1 histogram: %s" % json.dumps({str(k): res["t1_hist"][k]
                                                  for k in sorted(res["t1_hist"])}))
    lines.append("t2 histogram given t1=-1: %s"
                 % json.dumps({str(k): res["t2_hist"][k] for k in sorted(res["t2_hist"])}))
    lines.append("")
    if res["hit"] is None:
        lines.append("RESULT: no C3 witness in the scanned blocks")
        return "\n".join(lines) + "\n"

    hit = res["hit"]
    lines.append("HIT: block=%d offset=%d global_index=%d"
                 % (hit["block"], hit["offset"], hit["global_index"]))
    lines.append("coefficients: %s" % json.dumps(hit["coefficients"]))
    lines.append("sha256(coefficients): %s" % coefficients_sha256(hit["coefficients"]))
    lines.append("n4=%d (t1=%d)  n16=%d (t2=%d)  gf4_smooth=%s"
                 % (hit["n4"], hit["t1"], hit["n16"], hit["t2"], hit["smooth"]))
    lines.append("")
    lines.append("verification (slow cubic.count_points is independent of the fast counter):")
    lines.append(json.dumps(ver, indent=1, sort_keys=True))
    return "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Search for an F_4 cubic surface in Frobenius class C3 (order 2, "
                    "trace -1, size 45).")
    ap.add_argument("--seed", type=int, default=DEFAULT_SEED)
    ap.add_argument("--block-size", type=int, default=DEFAULT_BLOCK_SIZE)
    ap.add_argument("--max-samples", type=int, default=DEFAULT_MAX_SAMPLES)
    ap.add_argument("--workers", type=int, default=DEFAULT_WORKERS)
    ap.add_argument("--witness", default=WITNESS_PATH)
    ap.add_argument("--log", default=LOG_PATH, help='log path; "" disables the log')
    ap.add_argument("--slow-f64", action=argparse.BooleanOptionalAction, default=True,
                    help="also run cubic.count_points over F_64 (~70 s)")
    ap.add_argument("--f256", action=argparse.BooleanOptionalAction, default=True,
                    help="also run fast_count over F_256 (~10 s) to measure t4")
    ap.add_argument("--verify-witness", default=None, metavar="PATH",
                    help="skip the search and verify the coefficients in a witness JSON")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args(argv)

    if args.verify_witness:
        with open(args.verify_witness, encoding="utf-8") as fh:
            data = json.load(fh)
        cs = [int(c) for c in data["coefficients"]]
        ver = verify_coefficients(cs, slow_f64=args.slow_f64, count_f256=args.f256)
        out = dict(ver)
        out["sha256_matches_stored"] = (
            data.get("sha256") == coefficients_sha256(cs))
        print(json.dumps(out, indent=1, sort_keys=True))
        return 0

    if not args.quiet:
        print("searching C3 over F_4: seed=%d block_size=%d max_samples=%d workers=%d"
              % (args.seed, args.block_size, args.max_samples, args.workers), flush=True)
    res = run_search(args.seed, args.block_size, args.max_samples, args.workers,
                     verbose=not args.quiet)
    if res["hit"] is None:
        print("no C3 witness found in %d tried forms (%.1fs)"
              % (res["tried"], res["seconds"]), flush=True)
        if args.log:
            _write_text(args.log, _log_text(args, res, None, None))
        return 1

    hit = res["hit"]
    if not args.quiet:
        print("HIT at block %d offset %d (global index %d) after %d tried forms, %.2fs"
              % (hit["block"], hit["offset"], hit["global_index"], res["tried"],
                 res["seconds"]), flush=True)
        print("coefficients:", hit["coefficients"], flush=True)

    ver = verify_coefficients(hit["coefficients"], slow_f64=args.slow_f64,
                              count_f256=args.f256)
    witness = {
        "coefficients": [int(c) for c in hit["coefficients"]],
        "field": 4,
        "counts": ver["counts"],
        "trace_sequence": ver["trace_sequence"],
        "class": ver["class"],
        "samples_tried": res["tried"],
        "seconds": round(res["seconds"], 2),
        "sha256": coefficients_sha256(hit["coefficients"]),
        "sha256_of": "sha256 of utf-8 bytes of "
                     "json.dumps(coefficients, separators=(',', ':'))",
        "seed": args.seed,
        "hit": {"block": hit["block"], "offset": hit["offset"],
                "global_index": hit["global_index"]},
        "search": {
            "seed": args.seed,
            "block_size": args.block_size,
            "max_samples_budget": args.max_samples,
            "blocks_available": res["blocks_available"],
            "blocks_scanned": res["blocks_scanned"],
            "workers": args.workers,
            "samples_tried": res["tried"],
            "t1_neg1": res["t1_neg1"],
            "t2_7_candidates": res["t2_7"],
            "smoothness_tests": res["smooth_checked"],
            "smooth_passed": res["smooth_ok"],
            "t1_histogram": {str(k): res["t1_hist"][k]
                             for k in sorted(res["t1_hist"])},
            "t2_histogram_given_t1_neg1": {str(k): res["t2_hist"][k]
                                           for k in sorted(res["t2_hist"])},
            "seconds": round(res["seconds"], 2),
            "stopping_rule": "blocks in increasing order, first block with a smooth "
                             "(t1,t2)=(-1,7) form, first such form inside it",
        },
        "verification": ver["verification"],
        "source": "research/experiments/w3q-sixer-stabilizer-20261218/search_c3_f4.py",
        "notes": [
            "Uniformly random F_4 cubic forms: 20 coefficients in census.MONO order, "
            "each uniform in {0,1,2,3} (labels 0,1,w,w+1 with w^2=w+1).",
            "t_k = (#X(F_{4^k}) - 1 - 4^{2k}) / 4^k; measured t1=-1, t2=7, t3=-1 from "
            "counts over F_4, F_16, F_64; t4=7 from #X(F_256)=67329 (fast_count) and "
            "the class key (-1,7,-1,7).",
            "F_4 -> F_16 embedding is census_f4._f4_into_f16() = {0:0,1:1,2:6,3:7}; "
            "F_4 -> F_64 / F_256 embed 2 as a root of x^2+x+1 in the target field; "
            "each embedding is checked to be a ring homomorphism on all 16 pairs.",
            "census.class_table() has exactly one class with (t1,t2)=(-1,7): its key "
            "is (-1,7,-1,7) and it is order 2, trace -1, size 45, cycle type 2^12 1^3 "
            "(C3).",
            "Smoothness: gf4_smooth.is_smooth(form) plus explicit unit-ideal "
            "certificates (gf4_certificate) verified on all four charts; a direct "
            "scan also finds no common zero of the four partials among the 85 "
            "PG(3,4)-points or the 4369 PG(3,16)-points.",
            "Direct 27-line check: 3 F_4-rational lines and 27 F_16-rational lines "
            "(#Fix(Frob)=3 and Frob^2=1 on all 27 lines), confirming cycle type "
            "2^12 1^3 independently of the trace computation.",
            "Checks ordered t1 -> t2 -> smoothness purely for speed; every hit is "
            "smooth, and a smooth form with (t1,t2)=(-1,7) is necessarily C3.",
            "Reproducible: block b is generated by random.Random("
            "int(sha256('c3-f4:<seed>:<b>').digest()[:8], 'big')); results do not "
            "depend on --workers. Re-run: uv run --locked python search_c3_f4.py "
            "(add --no-slow-f64 --no-f256 for a quick run).",
        ],
    }

    with open(args.witness, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(witness, fh, indent=1, sort_keys=True)
        fh.write("\n")
    if args.log:
        _write_text(args.log, _log_text(args, res, witness, ver))

    if not args.quiet:
        print("wrote", args.witness, flush=True)
        print("counts:", json.dumps(ver["counts"], sort_keys=True),
              "trace_sequence:", ver["trace_sequence"], flush=True)
        print("class:", json.dumps(ver["class"], sort_keys=True), flush=True)
        print("sha256:", witness["sha256"], flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
