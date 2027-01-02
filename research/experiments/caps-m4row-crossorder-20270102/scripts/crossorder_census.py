#!/usr/bin/env python3
"""crossorder_census.py - threshold CROSS-ORDER dichotomy census +
dip block structure (2027-01-02, 0900z fast lane, second deliverable).

Observation package around the K8490 threshold model at the canonical
base BASE = a0(k) - 2:

(1) census mode (k = 9..60, exact rational arithmetic): for every row
    i of the en-scan family, sort the thresholds t_j = ncS[i][j] /
    ncP[i][j] ascending and record the j-crossing ORDER.  Census
    finding (finite observation, machine-verified):
      - k = 9, 10: INVERTED regime (head rows j-ascending, last 1-2
        rows j-descending).
      - k = 11..60: head rows 0..desc_end cross in EXACTLY j-descending
        order, tail rows asc_start..k-1 in EXACTLY j-ascending order,
        with a mixed transition band of width 2..4 in between.
      - closed-form boundaries desc_end = ceil(k/2)+1 and
        asc_start = floor((k+12)/2) are EXACT for k = 35..60 (26/26);
        below k=35 the band is shifted by at most 1 at a few k.
      - the first jmax-violation row lo (K8496 lo series) lies INSIDE
        the transition band for every k = 20..60 (41/41); for
        k = 12..60 it lies in band or at band_top+1 (k=16, 19 only
        exceptions inside that range).
(2) dipblocks mode (args = 15 report paths k = 46..60, byte-verified
    published outputs of the four earlier prelim kits + this session's
    k58-60 kit): for every count anomaly (N, i, c, staircase) in the
    published tables, rebuild the family, REQUIRE the rebuilt model
    table to equal the published table exactly (independent model
    re-verification, 15 tables), then compute the crossed j-set
    F(N-1) - F(N) and record its j-range, size, contiguity, row
    region kind, and location relative to the row exit.  Structural
    reading: every dip is a contiguous j-block crash; the two-step
    exit dips (k=56 row 9; k=59 rows 7, 8; k=60 rows 7, 10) are
    small-block-then-big-block pairs, all in the j-descending region.

Everything runs against the PUBLISHED T35-EXACT kit engine, pinned by
git blob SHA (fail-closed provenance gate P0).  All arithmetic is
exact (Fraction / integer).  Structural readings are recorded as
MEASUREMENTS/OBSERVATIONS, not required gates, except the rebuilt-
table-equals-published-table gate in dipblocks (fail-closed) and the
P0 provenance gate.

    python3 crossorder_census.py <repo_root> census
    python3 crossorder_census.py <repo_root> dipblocks <r46> ... <r60>
"""
import hashlib
import importlib
import json
import sys
from fractions import Fraction
from pathlib import Path

BLOB_SHA_T35 = "3f36104fef5db16957c966242804072d8c0546fe"
PUB_SCRIPT = "research/experiments/caps-m4row-t35exact-20270102/scripts/verify_t35exact.py"
PUB_OUTPUT = "research/experiments/caps-m4row-t35exact-20270102/output/t35_verification.json"

CHECKS = {"n": 0}
FAILED = []


def require(cond, msg):
    CHECKS["n"] += 1
    if not cond:
        FAILED.append(msg)
        raise AssertionError(msg)


def load_published(repo):
    sp = Path(repo) / PUB_SCRIPT
    src = sp.read_text()
    b = src.encode()
    blob = hashlib.sha1(b"blob %d\x00" % len(b) + b).hexdigest()
    require(blob == BLOB_SHA_T35,
            "P0: published t35 script blob sha %s != pin" % blob)
    sys.path.insert(0, str(sp.parent))
    try:
        mod = importlib.import_module("verify_t35exact")
    finally:
        sys.path.pop(0)
    pub_out = json.loads((Path(repo) / PUB_OUTPUT).read_text())
    require(pub_out.get("status") == "ALL PASS",
            "P0: published t35 output not ALL PASS")
    return mod


def a0_of(k, lo, hi):
    """THRESH-FLIP characterization (exact integer arithmetic)."""
    def ok(A):
        return (k ** (A - 2) <= (k - 1) ** (A - 1)
                and (k - 1) ** A < k ** (A - 1))
    first = None
    for A in range(lo, hi + 1):
        if ok(A):
            first = A
            break
    require(first is not None, "P1: no a0 in window for k=%d" % k)
    for A in range(lo, first):
        require(not ok(A), "P1: a0(%d) minimality broken at A=%d" % (k, A))
    return first


# --------------------------------------------------------- family helpers
# (copied VERBATIM from the published k46-48 kit script, commit
#  891f124a, via the k49-57 / k58-60 prelim kit lineage)

def make_builders(M, k):
    div = k - 1

    def P_fn(a):
        q, r = M.Q_of(a, k)
        require(all(x == 0 for x in r),
                "P%d: T-FACTOR division failed at a=%d" % (k, a))
        cs = M.subst_lin(q, a - div, div, div)
        for x in cs:
            require(x.denominator == 1,
                    "P%d: non-integer s-coefficient at a=%d" % (k, a))
        return [int(x) for x in cs]

    def Sp_fn(a):
        q, r = M.Q_of(a, k - 1)
        require(all(x == 0 for x in r),
                "R%dp: T-FACTOR division failed at a=%d" % (k - 1, a))
        cs = M.subst_lin(q, a - div, div, div)
        out = [Fraction(0)] * k
        for i, c in enumerate(cs):
            out[i] += c
            out[i + 1] += c
        for x in out:
            require(x.denominator == 1,
                    "R%dp: non-integer (s+1)-coefficient at a=%d" % (k - 1, a))
        return [int(x) for x in out]

    return P_fn, Sp_fn


def build_family(M, k):
    P_fn, Sp_fn = make_builders(M, k)
    apts = list(range(k + 12, 2 * k + 13))
    spts = list(range(k + 12, 2 * k + 12))
    require(len(apts) == k + 1 and len(spts) == k,
            "family grid shape k=%d" % k)
    Pv = {a: P_fn(a) for a in apts}
    Sv = {a: Sp_fn(a) for a in spts}
    famP = [M.newton_from_values([Pv[a][i] for a in apts]) for i in range(k)]
    famS = [M.newton_from_values([Sv[a][i] for a in spts]) for i in range(k)]
    return {"P": P_fn, "Sp": Sp_fn, "apts": apts, "spts": spts,
            "famP": famP, "famS": famS}


def nc_forms(M, obj, base):
    k = len(obj["famP"])
    EVAL = list(range(base, base + k))
    ncP = [M.newton_from_values(
        [M.newton_eval(obj["famP"][i], obj["apts"][0], a) for a in EVAL])
        for i in range(k)]
    ncS = [M.newton_from_values(
        [M.newton_eval(obj["famS"][i], obj["spts"][0], a) for a in EVAL])
        for i in range(k)]
    return EVAL, ncP, ncS


def thresholds_of(k, ncP, ncS, i):
    return {j: Fraction(ncS[i][j], ncP[i][j])
            for j in range(len(ncP[i])) if ncP[i][j] > 0}


def jmax_census(k, ncP, ncS):
    cens = {}
    for i in range(k):
        ths = {j: Fraction(ncS[i][j], ncP[i][j])
               for j in range(len(ncP[i])) if ncP[i][j] > 0}
        cens[i] = max(ths, key=lambda j: ths[j])
    return cens


def r_of(k, N):
    return Fraction(k ** (N - 1), (k - 1) ** N)


def nbad_model(k, ncP, ncS, i, N):
    r = r_of(k, N)
    s = [r * ncP[i][j] - ncS[i][j] for j in range(len(ncP[i]))]
    return sum(1 for c in s if c < 0) + (1 if s[0] <= 0 else 0)


def model_table(k, ncP, ncS, nwin):
    return {N: {i: nb for i in range(k)
                if (nb := nbad_model(k, ncP, ncS, i, N))}
            for N in range(nwin[0], nwin[1])}


def failing_set(k, ncP, ncS, i, N):
    """Exact failing j-set of row i at N (model route, sign convention
    identical to nbad_model: s_j < 0, plus s_0 <= 0)."""
    r = r_of(k, N)
    return ({j for j in range(len(ncP[i]))
             if r * ncP[i][j] - ncS[i][j] < 0}
            | ({0} if r * ncP[i][0] - ncS[i][0] <= 0 else set()))


# ------------------------------------------------------------------- modes
def row_kind(k, ncP, ncS, i):
    ths = thresholds_of(k, ncP, ncS, i)
    items = sorted(ths.items(), key=lambda kv: kv[1])
    order = [j for j, t in items]
    desc = all(order[n] > order[n + 1] for n in range(len(order) - 1))
    asc = all(order[n] < order[n + 1] for n in range(len(order) - 1))
    if desc:
        return "desc", order
    if asc:
        return "asc", order
    return "other", order


def mode_census(M, rep):
    per_k = {}
    lo_in_band_20_60 = 0
    closed_form_ok_35_60 = 0
    for k in range(9, 61):
        a0k = a0_of(k, 2, 3000)
        require(a0k - 2 >= 0, "C: negative canonical base k=%d" % k)
        obj = build_family(M, k)
        EVAL, ncP, ncS = nc_forms(M, obj, a0k - 2)
        kinds = []
        for i in range(k):
            kind, _ = row_kind(k, ncP, ncS, i)
            kinds.append(kind)
        desc_rows = [i for i, x in enumerate(kinds) if x == "desc"]
        asc_rows = [i for i, x in enumerate(kinds) if x == "asc"]
        other_rows = [i for i, x in enumerate(kinds) if x == "other"]
        cens = jmax_census(k, ncP, ncS)
        viol = [i for i in range(k) if cens[i] != 0]
        lo = viol[0] if viol else None
        band = other_rows
        # contiguous-block shape check: each of desc/asc/other forms a
        # single contiguous interval of rows; for k >= 11 (modern
        # regime) desc sits at the head, asc at the tail.  k = 9, 10
        # are the recorded INVERTED regime (head asc, tail desc).
        desc_contig = (not desc_rows
                      or desc_rows == list(range(desc_rows[0],
                                                 desc_rows[-1] + 1)))
        asc_contig = (not asc_rows
                      or asc_rows == list(range(asc_rows[0],
                                                asc_rows[-1] + 1)))
        band_contig = (not band
                       or band == list(range(band[0], band[-1] + 1)))
        modern_shape = (k >= 11 and desc_contig and asc_contig and band_contig
                        and (not desc_rows or desc_rows[0] == 0)
                        and (not asc_rows or asc_rows[-1] == k - 1))
        lo_in_band = lo is not None and lo in band
        pred_desc_end = -(-k // 2) + 1
        pred_asc_start = (k + 12) // 2
        closed_form_ok = bool(
            desc_rows == list(range(0, pred_desc_end + 1))
            and asc_rows == list(range(pred_asc_start, k))
            and band == list(range(pred_desc_end + 1, pred_asc_start)))
        if 35 <= k <= 60 and closed_form_ok:
            closed_form_ok_35_60 += 1
        if 20 <= k <= 60 and lo_in_band:
            lo_in_band_20_60 += 1
        per_k[str(k)] = {
            "a0": a0k,
            "kinds": "".join("D" if x == "desc" else
                             ("A" if x == "asc" else "o") for x in kinds),
            "desc_rows": [desc_rows[0], desc_rows[-1]] if desc_rows else None,
            "asc_rows": [asc_rows[0], asc_rows[-1]] if asc_rows else None,
            "band_rows": band, "band_width": len(band),
            "desc_block_contiguous": desc_contig,
            "asc_block_contiguous": asc_contig,
            "band_contiguous": band_contig,
            "modern_shape_k_ge_11": modern_shape,
            "regime": ("inverted" if k <= 10 else "modern"),
            "lo": lo,
            "lo_in_band": lo_in_band,
            "pred_desc_end_ceil_half_plus_1": pred_desc_end,
            "pred_asc_start_floor_k12_half": pred_asc_start,
            "closed_form_boundaries_match": closed_form_ok,
        }
    require(all(v["modern_shape_k_ge_11"]
                for kk, v in per_k.items() if int(kk) >= 11),
            "C: modern regime shape broken at some k>=11")
    require(closed_form_ok_35_60 == 26,
            "C: closed-form boundaries not exact on k=35..60 (%d/26)"
            % closed_form_ok_35_60)
    require(lo_in_band_20_60 == 41,
            "C: lo in transition band not 41/41 on k=20..60 (%d/41)"
            % lo_in_band_20_60)
    rep["crossorder_census_9_60"] = {
        "checks": CHECKS["n"],
        "per_k": per_k,
        "closed_form_exact_on_35_60": closed_form_ok_35_60,
        "lo_in_band_on_20_60": lo_in_band_20_60,
        "status": "PASS",
    }


def parse_report(path):
    r = json.loads(Path(path).read_text())
    mode = r.get("mode", "")
    require(mode[:1] in ("k", "p"), "D: bad mode %r in %s" % (mode, path))
    if mode[0] == "k":
        k = int(mode[1:])
        key = "k%d_results" % k
    else:
        k = int(mode.replace("prelim", ""))
        key = "k%d_prelim" % k
    require(r.get("status") == "PASS", "D: report %s not PASS" % path)
    res = r[key]
    return k, res


def mode_dipblocks(M, rep, paths):
    rows = []
    two_step = []
    n_anom = 0
    n_contig = 0
    n_tables_equal = 0
    ks = []
    for path in paths:
        k, res = parse_report(path)
        ks.append(k)
        a0k = res["a0"]
        require(res["canonical_base"] == a0k - 2,
                "D: k=%d canonical base mismatch" % k)
        obj = build_family(M, k)
        EVAL, ncP, ncS = nc_forms(M, obj, a0k - 2)
        nexp = res["nexp"]
        nwin = (55, nexp + 7)
        mt = model_table(k, ncP, ncS, nwin)
        pub_t = res["table"]
        rebuilt = {str(N): {str(i): c for i, c in t.items()}
                   for N, t in sorted(mt.items())}
        require(rebuilt == pub_t,
                "D: k=%d rebuilt model table != published table" % k)
        n_tables_equal += 1
        kinds = {i: row_kind(k, ncP, ncS, i)[0] for i in range(k)}
        exits = res["anatomy"]["exits"]
        for (N, i, c, stair) in res["anatomy"]["count_anomalies"]:
            n_anom += 1
            f_prev = failing_set(k, ncP, ncS, i, N - 1)
            f_now = failing_set(k, ncP, ncS, i, N)
            crossed = sorted(f_prev - f_now)
            # contiguity in j
            contiguous = (len(crossed) <= 1
                          or all(b - a == 1
                                 for a, b in zip(crossed, crossed[1:])))
            if contiguous:
                n_contig += 1
            exit_i = exits[str(i)]
            loc = "exit-1" if N == exit_i - 1 else (
                "exit-2" if N == exit_i - 2 else "other")
            entry = {
                "k": k, "N": N, "row": i, "count": c, "staircase": stair,
                "crossed_j_range": ([crossed[0], crossed[-1]]
                                    if crossed else None),
                "crossed_size": len(crossed),
                "crossed_contiguous": contiguous,
                "row_region_kind": kinds[i],
                "location_vs_exit": loc,
            }
            rows.append(entry)
            if loc == "exit-2":
                two_step.append({"k": k, "row": i, "N": N})
    require(ks == list(range(46, 46 + len(ks))),
            "D: expected consecutive k from 46, got %s" % ks)
    require(n_tables_equal == len(paths),
            "D: table equality count mismatch")
    summary = {
        "checks": CHECKS["n"],
        "n_reports": len(paths),
        "n_anomalies": n_anom,
        "n_crossed_contiguous": n_contig,
        "all_crossed_sets_contiguous": n_contig == n_anom,
        "two_step_instances": two_step,
        "rows": rows,
        "status": "PASS",
    }
    rep["dipblocks_46_60"] = summary


def main():
    if len(sys.argv) < 3:
        print("usage: crossorder_census.py <repo_root> census")
        print("       crossorder_census.py <repo_root> dipblocks "
              "<r46> ... <r60>")
        return 2
    repo = sys.argv[1]
    mode = sys.argv[2]
    rep = {"kit": "caps-m4row-crossorder-20270102",
           "mode": mode, "status": None, "checks": 0}
    try:
        M = load_published(repo)
        rep["p0_provenance"] = {"checks": CHECKS["n"],
                                "blob_sha_t35_script": BLOB_SHA_T35,
                                "published_output_all_pass": True,
                                "status": "PASS"}
        if mode == "census":
            mode_census(M, rep)
        elif mode == "dipblocks":
            mode_dipblocks(M, rep, sys.argv[3:])
        else:
            print("unknown mode %s" % mode)
            return 2
    except AssertionError as e:
        rep["status"] = "FAIL"
        rep["error"] = str(e)
        rep["checks"] = CHECKS["n"]
        print(json.dumps(rep, indent=1, sort_keys=True))
        print("STATUS: FAIL (%d checks)" % CHECKS["n"], file=sys.stderr)
        return 1
    rep["status"] = "PASS"
    rep["checks"] = CHECKS["n"]
    print(json.dumps(rep, indent=1, sort_keys=True))
    print("STATUS: PASS (%d checks)" % CHECKS["n"], file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
