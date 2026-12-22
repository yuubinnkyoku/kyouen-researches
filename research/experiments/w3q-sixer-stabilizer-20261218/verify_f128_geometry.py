"""Independent verification of the F_128 base-change geometry (K2964).

What is re-derived here, without using the round-15 code or its field:

  * an own GF(2^7) from x^7 + x^3 + 1 (0x89), different from the census
    modulus x^7 + x + 1 (0x83); the field is certified by checking that x has
    multiplicative order 127 (a ring whose unit group has 127 elements must
    be the field) and every product is cross-checked against raw polynomial
    arithmetic;
  * an own enumeration of PG(3, q) (first nonzero coordinate = 1) and an own
    C++ evaluator (embedded below, compiled in a temporary directory outside
    the repo) that evaluates the 36 F_2 cubic forms at all 2,113,665 points
    of PG(3,128).  The same engine is run on q = 2, 4, 8, 16 and compared
    with a separate pure-Python evaluator over separately built GF(4),
    GF(8), GF(16);
  * direct q = 2, 4, 8, 16 point counts test the Lefschetz formula
        #X(F_q) = q^2 + 1 + q * tr(g | Pic),   q = 2^k,
    for k = 1..4 (t_k = trace of g^k from class_power_map), i.e. the
    formula on which t_7 = (#X(F_128) - 16385)/128 rests;
  * independent W(E6) computation (51840-element enumeration, trace oracle,
    permutation cycle types): trace and cycle type of g^7 for all 25 classes,
    class sizes, order preservation, and the (trace, cycle type) key;
  * recomputation of the F_128-Frobenius partition, point/line histograms,
    line formula c1 + 7 c7, identity label map and the lower bound.

Writes output/verify_f128_geometry.json.  No other repo file is modified.
Run:  uv run --locked python verify_f128_geometry.py
"""
import json
import math
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import time
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
R131 = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")

CENSUS_MODULUS = 0x83   # x^7 + x + 1: what census.field(128) uses
MY_MODULUS = 0x89       # x^7 + x^3 + 1: used only here
DEG = 7

# census.MONO == iso_classes_f2.MONO (verified against iso_classes_f2.MONO
# below; the 20 degree-3 monomials in ascending lexicographic order).
CENSUS_MONO = [(a, b, c, d) for a in range(4) for b in range(4)
               for c in range(4) for d in range(4) if a + b + c + d == 3]
# own ordering: descending lexicographic (reversed), so the coefficient
# vectors fed to the engine are not the census bit order.
MY_MONO = list(reversed(CENSUS_MONO))


# --------------------------------------------------------------------------
# own GF(2^m)
# --------------------------------------------------------------------------
def _raw_mul(a, b, poly, deg):
    """Multiply a, b in F_2[x]/(poly), poly monic of degree deg."""
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a >> deg:
            a ^= poly
    return r


class GF2m:
    """GF(2^m) from an irreducible modulus; elements are the bit patterns."""

    def __init__(self, deg, poly):
        self.deg, self.poly, self.q = deg, poly, 1 << deg
        q = self.q
        if deg == 1:
            self.exp = [1]
            self.log = [0, 0]
            self.mul = [[0, 0], [0, 1]]
            return
        # powers of x = 2; exp must list all q-1 nonzero field elements,
        # which certifies both primitivity of x and irreducibility of poly.
        exp = [0] * (q - 1)
        log = [0] * q
        v = 1
        for i in range(q - 1):
            exp[i] = v
            log[v] = i
            v = _raw_mul(v, 2, poly, deg)
        if v != 1 or len(set(exp)) != q - 1 or 0 in exp:
            raise AssertionError("x is not primitive mod %#x" % poly)
        self.exp, self.log = exp, log
        mul = [[0] * q for _ in range(q)]
        for a in range(1, q):
            la = log[a]
            row = mul[a]
            for b in range(1, q):
                row[b] = exp[(la + log[b]) % (q - 1)]
        # every entry checked against raw polynomial arithmetic
        for a in range(q):
            for b in range(q):
                if mul[a][b] != _raw_mul(a, b, poly, deg):
                    raise AssertionError("mul table mismatch")
        self.mul = mul

    def frob(self, x, d):
        for _ in range(d):
            x = self.mul[x][x]
        return x


def flat_mul(gf):
    return bytes(x for row in gf.mul for x in row)


# --------------------------------------------------------------------------
# an own C++ point-count engine (reads the field/table/monomials from Python)
# --------------------------------------------------------------------------
ENGINE_SRC = r"""
#include <cstdio>
#include <cstdint>
#include <vector>
using namespace std;

int main(int argc, char **argv) {
    if (argc < 2) return 2;
    FILE *fp = fopen(argv[1], "rb");
    if (!fp) return 3;
    int32_t q = 0, n = 0;
    if (fread(&q, 4, 1, fp) != 1) return 4;
    if (fread(&n, 4, 1, fp) != 1) return 4;
    uint8_t mono[20][4];
    if (fread(mono, 1, 80, fp) != 80) return 4;
    vector<uint8_t> MUL((size_t)q * q);
    if (fread(MUL.data(), 1, MUL.size(), fp) != MUL.size()) return 4;
    int32_t nreps = 0;
    if (fread(&nreps, 4, 1, fp) != 1) return 4;
    vector<uint8_t> coef((size_t)nreps * 20);
    if (fread(coef.data(), 1, coef.size(), fp) != coef.size()) return 4;
    vector<uint32_t> reps(nreps);
    if (fread(reps.data(), 4, nreps, fp) != (size_t)nreps) return 4;
    fclose(fp);

    vector<vector<int> > terms(nreps);
    for (int r = 0; r < nreps; r++)
        for (int j = 0; j < 20; j++)
            if (coef[(size_t)r * 20 + j]) terms[r].push_back(j);

    long long total = 0;
    for (int d = 0; d <= 3; d++) { long long p = 1; for (int t = 0; t < d; t++) p *= q; total += p; }
    if (total != n) return 5;

    // enumerate the n projective points, first nonzero coordinate = 1
    vector<uint8_t> mv((size_t)n * 20);
    long long idx = 0;
    for (int pos = 0; pos < 4; pos++) {
        long long cnt = 1;
        for (int t = 0; t < 3 - pos; t++) cnt *= q;
        for (long long u = 0; u < cnt; u++) {
            uint8_t x[4] = {0, 0, 0, 0};
            x[pos] = 1;
            long long w = u;
            for (int k = 3; k > pos; k--) { x[k] = (uint8_t)(w % q); w /= q; }
            uint8_t *dst = &mv[(size_t)idx * 20];
            for (int j = 0; j < 20; j++) {
                uint8_t v = 1;
                for (int k = 0; k < 4; k++)
                    for (int e = 0; e < mono[j][k]; e++)
                        v = MUL[(size_t)v * q + x[k]];
                dst[j] = v;
            }
            idx++;
        }
    }
    if (idx != n) return 6;

    vector<long long> counts(nreps, 0);
    for (long long i = 0; i < n; i++) {
        const uint8_t *m = &mv[(size_t)i * 20];
        for (int r = 0; r < nreps; r++) {
            uint8_t s = 0;
            for (size_t t = 0; t < terms[r].size(); t++) s ^= m[terms[r][t]];
            if (s == 0) counts[r]++;
        }
    }
    for (int r = 0; r < nreps; r++)
        printf("REP %u %lld\n", (unsigned)reps[r], counts[r]);
    return 0;
}
"""


def write_engine_data(path, q, mul_flat, coefs, reps):
    n = q ** 3 + q ** 2 + q + 1
    with open(path, "wb") as fh:
        fh.write(struct.pack("<ii", q, n))
        for e in MY_MONO:
            fh.write(bytes(e))
        fh.write(mul_flat)
        fh.write(struct.pack("<i", len(reps)))
        for cv in coefs:
            fh.write(bytes(cv))
        fh.write(struct.pack("<%dI" % len(reps), *reps))
    return n


def run_engine(exe, data_path):
    proc = subprocess.run([exe, data_path], check=True, stdout=subprocess.PIPE)
    counts = {}
    for line in proc.stdout.decode().splitlines():
        p = line.split()
        if p and p[0] == "REP":
            counts[int(p[1])] = int(p[2])
    return counts


# --------------------------------------------------------------------------
# pure-Python evaluation for small q (independent of the C++ engine)
# --------------------------------------------------------------------------
def pg_points(q):
    pts = []
    for pos in range(4):
        cnt = q ** (3 - pos)
        for u in range(cnt):
            x = [0, 0, 0, 0]
            x[pos] = 1
            w = u
            for k in range(3, pos, -1):
                x[k] = w % q
                w //= q
            pts.append(tuple(x))
    return pts


def py_counts(q, mul, coefs, terms):
    counts = [0] * len(coefs)
    pts = pg_points(q)
    for x in pts:
        vals = []
        for e in MY_MONO:
            v = 1
            for k in range(4):
                for _ in range(e[k]):
                    v = mul[v][x[k]]
            vals.append(v)
        for ri, ts in enumerate(terms):
            s = 0
            for j in ts:
                s ^= vals[j]
            if s == 0:
                counts[ri] += 1
    return counts, len(pts)


def cycle_type(perm):
    seen = [False] * len(perm)
    out = []
    for i in range(len(perm)):
        if not seen[i]:
            l = 0
            j = i
            while not seen[j]:
                seen[j] = True
                j = perm[j]
                l += 1
            out.append(l)
    return tuple(sorted(out))


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(q)))


def main():
    t_start = time.time()
    with open(os.path.join(OUT, "f128_base_change_geometry.json"), encoding="utf-8") as fh:
        claim = json.load(fh)
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
        iso = json.load(fh)
    with open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8") as fh:
        fs = json.load(fh)
    with open(os.path.join(OUT, "class_power_map.json"), encoding="utf-8") as fh:
        pm = json.load(fh)

    pc = {r["short_label"]: r for r in fs["per_class"]}
    iso_pc = {r["class"]: r for r in iso["per_class"]}
    assert len(pc) == 25 and len(iso_pc) == 25
    claim_rows = {r["rep"]: r for r in claim["rows"]}
    orbits = sorted(iso["orbits"], key=lambda o: o["rep"])
    reps = [o["rep"] for o in orbits]
    assert len(reps) == 36 and set(reps) == set(claim_rows)

    # ---- input audit: class labels, rep masks, MONO order -----------------
    import iso_classes_f2  # noqa: E402
    assert list(iso_classes_f2.MONO) == CENSUS_MONO, "MONO order mismatch"
    coefs, terms = [], []
    for o in orbits:
        cs = o["rep_coefficients"]
        assert len(cs) == 20
        assert sum(c << j for j, c in enumerate(cs)) == o["rep"], o["rep"]
        by_exp = {e: c for e, c in zip(CENSUS_MONO, cs)}
        vec = [by_exp[e] for e in MY_MONO]
        coefs.append(vec)
        terms.append([j for j, c in enumerate(vec) if c])
        assert set(terms[-1]) == {MY_MONO.index(e) for e, c in by_exp.items() if c}

    # ---- own GF(128): modulus 0x89 (census uses 0x83) ---------------------
    t0 = time.time()
    F128 = GF2m(DEG, MY_MODULUS)
    assert MY_MODULUS != CENSUS_MODULUS
    subfield_fixed = {str(d): sum(1 for x in range(128) if F128.frob(x, d) == x)
                      for d in range(1, 8)}
    field_block = {
        "modulus_int": MY_MODULUS,
        "modulus_poly": "x^7 + x^3 + 1",
        "census_modulus_int": CENSUS_MODULUS,
        "census_modulus_poly": "x^7 + x + 1",
        "different_from_census": MY_MODULUS != CENSUS_MODULUS,
        "generator": 2,
        "generator_order": 127,
        "field_verified_by_full_order_generator": True,
        "subfield_fixed_counts_d_1_to_7": subfield_fixed,
        "only_proper_subfield_is_F2": subfield_fixed["1"] == 2
        and all(subfield_fixed[str(d)] == 2 for d in range(1, 7)),
        "divisors_of_7": [1, 7],
        "seconds": round(time.time() - t0, 2),
    }
    assert field_block["only_proper_subfield_is_F2"]

    # ---- direct point counts: own C++ engine for q = 2,4,8,16,128 ---------
    tmp = tempfile.mkdtemp(prefix="verify_f128_")
    try:
        cpp = os.path.join(tmp, "engine.cpp")
        exe = os.path.join(tmp, "engine.exe")
        with open(cpp, "w", encoding="utf-8") as fh:
            fh.write(ENGINE_SRC)
        gxx = shutil.which("g++")
        if not gxx:
            raise RuntimeError("g++ not found")
        subprocess.run([gxx, "-O2", "-std=c++17", "-o", exe, cpp], check=True)
        engine_seconds = {}
        cpp_counts = {}
        for q, deg, poly in [(2, 1, 0), (4, 2, 0x7), (8, 3, 0xB),
                             (16, 4, 0x13), (128, 7, MY_MODULUS)]:
            gf = F128 if q == 128 else GF2m(deg, poly)
            data = os.path.join(tmp, "data_%d.bin" % q)
            write_engine_data(data, q, flat_mul(gf), coefs, reps)
            t0 = time.time()
            cc = run_engine(exe, data)
            engine_seconds[str(q)] = round(time.time() - t0, 2)
            assert len(cc) == 36
            cpp_counts[q] = cc

        # pure-Python evaluator over separately built GF(2), GF(4), GF(8), GF(16)
        py_block = {}
        formula_block = {}
        for q, deg, poly in [(2, 1, 0), (4, 2, 0x7), (8, 3, 0xB), (16, 4, 0x13)]:
            gf = GF2m(deg, poly)
            t0 = time.time()
            pcnts, npts = py_counts(q, gf.mul, coefs, terms)
            py_block[str(q)] = {
                "n_points_pg3": npts,
                "python_time_s": round(time.time() - t0, 2),
                "equals_cpp_engine": all(pcnts[i] == cpp_counts[q][reps[i]]
                                         for i in range(36)),
            }
            k = int(round(math.log2(q)))
            bad = []
            tvals = set()
            for i, rep in enumerate(reps):
                row = claim_rows[rep]
                c = row["class_f2"]
                tv = pc[c]["t_prefix"][k - 1]
                tvals.add(tv)
                if (pcnts[i] - (q * q + 1)) % q != 0:
                    bad.append(rep)
                    continue
                tk = (pcnts[i] - (q * q + 1)) // q
                # t_k must equal trace of g^k (class_power_map), and the
                # stored t_prefix entry
                exp_cls = pm["power"][str(k)][c]
                if not (tk == pc[exp_cls]["trace"] == tv):
                    bad.append(rep)
            formula_block[str(q)] = {
                "k": k,
                "all_integral": not bad,
                "n_rows_matching_q2_plus_1_plus_q_tk": 36 - len(bad),
                "bad_reps": bad,
                "t_k_values": sorted(tvals),
            }
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    # ---- q=128 counts -> t7, compare claim -------------------------------
    c128 = cpp_counts[128]
    point_rows = []
    hist_re = Counter()
    t7s = set()
    for i, rep in enumerate(reps):
        cl = claim_rows[rep]["class_f2"]
        cnt = c128[rep]
        assert (cnt - 16385) % 128 == 0, (rep, cnt)
        t7 = (cnt - 16385) // 128
        t7s.add(t7)
        hist_re[cnt] += 1
        point_rows.append({
            "rep": rep, "class_f2": cl,
            "n_points_f128_claimed": claim_rows[rep]["n_points_f128"],
            "n_points_f128_recomputed": cnt,
            "match": cnt == claim_rows[rep]["n_points_f128"],
            "t7_claimed": claim_rows[rep]["t7"],
            "t7_recomputed": t7,
            "t7_match": t7 == claim_rows[rep]["t7"],
        })
    hist_claim = {int(k): v for k, v in claim["point_count_histogram"].items()}
    point_block = {
        "per_rep": point_rows,
        "all_36_point_counts_match": all(r["match"] for r in point_rows),
        "all_36_t7_match": all(r["t7_match"] for r in point_rows),
        "engine_seconds_by_q": engine_seconds,
        "histogram_recomputed": {str(k): v for k, v in sorted(hist_re.items())},
        "histogram_claimed": {str(k): v for k, v in sorted(hist_claim.items())},
        "histogram_match": dict(hist_re) == hist_claim,
        "t7_values_recomputed": sorted(t7s),
        "t7_values_claimed": claim["summary"]["t7_values"],
        "t7_values_match": sorted(t7s) == claim["summary"]["t7_values"],
        "max_abs_t7": max(abs(t) for t in t7s),
        "min_points": min(c128.values()),
        "max_points": max(c128.values()),
    }

    # ---- small-q formula evidence ----------------------------------------
    formula_block["summary"] = {
        "lefketch_formula": "#X(F_{2^k}) = (2^k)^2 + 1 + 2^k * tr(g^k | Pic)",
        "k_tested": [1, 2, 3, 4],
        "all_36_rows_agree_each_k": all(
            v["n_rows_matching_q2_plus_1_plus_q_tk"] == 36 and v["all_integral"]
            for k, v in formula_block.items() if k != "summary"),
        "note": "t_k read from class_power_map power[k] and field_spectrum.t_prefix; "
                "direct counts are from the own Python evaluator (q<=16) and "
                "agree with the own C++ engine",
    }

    # ---- class identification from (t7, cycle type) ----------------------
    lookup = {}
    for r in fs["per_class"]:
        key = (r["trace"], tuple(sorted(r["cycle_type_27"])))
        assert key not in lookup
        lookup[key] = r["short_label"]
    assert len(lookup) == 25

    per_class_rows = {}
    for rep in reps:
        row = claim_rows[rep]
        cl = row["class_f2"]
        cnt = c128[rep]
        t7 = (cnt - 16385) // 128
        ct = tuple(sorted(pc[cl]["cycle_type_27"]))
        cls128 = lookup.get((t7, ct))
        order_g = math.lcm(*ct) if ct else 1
        per_class_rows[rep] = {
            "rep": rep, "class_f2": cl,
            "t7": t7, "cycle_type_f2": list(ct),
            "class_from_t7_and_cycle_type": cls128,
            "class_f128_claimed": row["class_f128"],
            "match": cls128 == row["class_f128"],
            "order_f2": pc[cl]["order"],
            "order_from_lcm_cycle_type": order_g,
            "order_lcm_ok": order_g == pc[cl]["order"],
            "order_f128": pc[cls128]["order"] if cls128 else None,
            "order_preserved": (cls128 is not None
                                and pc[cls128]["order"] == pc[cl]["order"]),
            "cycle_type_f128": list(sorted(pc[cls128]["cycle_type_27"]))
            if cls128 else None,
            "cycle_type_preserved": (cls128 is not None
                                     and tuple(sorted(pc[cls128]["cycle_type_27"])) == ct),
        }
    class_block = {
        "lookup_size": len(lookup),
        "lookup_unique_25": len(lookup) == 25,
        "per_rep": [per_class_rows[r] for r in reps],
        "all_36_lookup_match": all(v["match"] for v in per_class_rows.values()),
        "all_orders_equal_lcm_cycle_type": all(v["order_lcm_ok"] for v in per_class_rows.values()),
        "all_orders_preserved": all(v["order_preserved"] for v in per_class_rows.values()),
        "all_cycle_types_preserved": all(v["cycle_type_preserved"] for v in per_class_rows.values()),
        "orders_all_25": sorted(set(r["order"] for r in pc.values())),
        "no_order_divisible_by_7": all(r["order"] % 7 != 0 for r in pc.values()),
    }

    # ---- stored power-map crosscheck for order <= 6 (n=7) -----------------
    pm_ok = pm_bad = pm_skip = 0
    pm_agree_group = pm_bad_group = 0
    for rep in reps:
        cl = claim_rows[rep]["class_f2"]
        dord = pc[cl]["order"]
        if dord <= 6:
            if dord == 1:
                exp = cl
            else:
                exp = pm["power"][str(7 % dord)][cl]
            if exp == claim_rows[rep]["class_f128"] == per_class_rows[rep]["class_from_t7_and_cycle_type"]:
                pm_ok += 1
            else:
                pm_bad += 1
        else:
            pm_skip += 1
    power_map_block = {
        "rows_order_le_6": pm_ok + pm_bad,
        "rows_skipped_order_gt_6": pm_skip,
        "agree": pm_ok, "bad": pm_bad,
        "claim_stored": claim.get("power_map_crosscheck"),
        "matches_claim_20_of_20": (pm_ok, pm_skip, pm_bad) == (20, 16, 0),
    }

    # ---- independent W(E6) group computation -----------------------------
    t0 = time.time()
    if R131 not in sys.path:
        sys.path.insert(0, R131)
    import e6  # noqa: E402
    group = e6.enumerate_group(e6.generators())
    oracle = e6.TraceOracle()
    tt, den = oracle.t, oracle.denom
    assert len(group) == 51840

    def trace(p):
        num = sum(tt[j][p[j]] for j in range(27))
        assert num % den == 0
        return num // den

    key_to_label = {tuple(r["t_prefix"]): r["short_label"] for r in fs["per_class"]}
    assert len(key_to_label) == 25
    group_reps = {}
    group_counts = defaultdict(int)
    for p in group:
        cur = p
        ts = []
        for _ in range(4):
            ts.append(trace(cur))
            cur = compose(cur, p)
        key = tuple(ts)
        group_counts[key] += 1
        if key in key_to_label and key not in group_reps:
            group_reps[key] = p
    assert len(group_reps) == 25
    size_ok = all(group_counts[key] == pc[lab]["size"]
                  for key, lab in key_to_label.items())
    assert size_ok, "group class sizes disagree with field_spectrum sizes"

    group_ct_ok = True
    group_order_ok = True
    ct7_equal = True
    order7_ok = True
    p7_label = {}
    p7_trace = {}
    for key, lab in key_to_label.items():
        p = group_reps[key]
        ct = cycle_type(p)
        if ct != tuple(sorted(pc[lab]["cycle_type_27"])):
            group_ct_ok = False
        ordv = math.lcm(*ct)
        if ordv != pc[lab]["order"]:
            group_order_ok = False
        p7 = e6.identity(27)
        for _ in range(7):
            p7 = compose(p7, p)
        ct7 = cycle_type(p7)
        if ct7 != ct:
            ct7_equal = False
        if math.lcm(*ct7) != ordv or pc[lab]["order"] % 7 == 0:
            order7_ok = False
        t7g = trace(p7)
        lab7 = lookup.get((t7g, tuple(ct7)))
        assert lab7 is not None
        p7_label[lab] = lab7
        p7_trace[lab] = t7g

    present_classes = sorted({claim_rows[r]["class_f2"] for r in reps},
                             key=lambda s: int(s[1:]))
    rows_t7_group_ok = all(per_class_rows[r]["t7"] == p7_trace[claim_rows[r]["class_f2"]]
                           for r in reps)
    rows_p7_label_ok = all(p7_label[claim_rows[r]["class_f2"]] == claim_rows[r]["class_f128"]
                           for r in reps)
    rows_p7_identity = all(p7_label[claim_rows[r]["class_f2"]] == claim_rows[r]["class_f2"]
                           for r in reps)
    group_block = {
        "group_order": 51840,
        "n_classes": 25,
        "class_sizes_match_field_spectrum": size_ok,
        "rep_cycle_types_match_field_spectrum": group_ct_ok,
        "rep_orders_match_field_spectrum": group_order_ok,
        "orders_all_25": sorted(set(pc[l]["order"] for l in pc)),
        "no_order_divisible_by_7": all(pc[l]["order"] % 7 != 0 for l in pc),
        "gcd_7_order_is_1_for_all": all(math.gcd(7, pc[l]["order"]) == 1 for l in pc),
        "cycle_type_g7_equals_g_all_25": ct7_equal,
        "order_g7_equals_g_all_25": order7_ok,
        "present_class_trace7_from_group": {c: p7_trace[c] for c in present_classes},
        "present_class_power7_class_from_group": {c: p7_label[c] for c in present_classes},
        "all_36_rows_t7_equal_group_trace_g7": rows_t7_group_ok,
        "all_36_rows_group_power7_class_matches_claim": rows_p7_label_ok,
        "all_36_rows_group_power7_class_equals_source_label": rows_p7_identity,
        "seconds": round(time.time() - t0, 2),
    }
    # rows_t7_group_ok / rows_p7_label_ok are the independent confirmation
    # that the lookup class really is the class of g^7, also for order > 6.

    # ---- F_128-Frobenius partition and label map -------------------------
    bycls_claim = defaultdict(list)
    for r in claim["rows"]:
        bycls_claim[r["class_f128"]].append(r["rep"])
    bycls_re = defaultdict(list)
    for rep in reps:
        bycls_re[per_class_rows[rep]["class_from_t7_and_cycle_type"]].append(rep)
    sizes_claim = claim["f128_frobenius_classes"]["sizes"]
    sizes_re = {k: len(v) for k, v in sorted(bycls_re.items(),
                                             key=lambda kv: int(kv[0][1:]))}
    pairs = {(claim_rows[r]["class_f2"], claim_rows[r]["class_f128"]) for r in reps}
    mapping_ok = all(r["class_f2"] == r["class_f128"] for r in claim["rows"])
    map_claim = claim["class_f2_to_class_f128"]
    map_re = {}
    for r in claim["rows"]:
        map_re.setdefault(r["class_f2"], set()).add(r["class_f128"])
    map_re = {k: sorted(v) for k, v in
              sorted(map_re.items(), key=lambda kv: int(kv[0][1:]))}
    identity_claim = all(v == [k] for k, v in map_claim.items())
    n_iso_match = all(sizes_claim[k] == iso_pc[k]["n_iso"] for k in sizes_claim)
    partition_block = {
        "n_f128_frobenius_classes_recomputed": len(bycls_re),
        "n_f128_frobenius_classes_claimed": claim["f128_frobenius_classes"]["n"],
        "sizes_recomputed": sizes_re,
        "sizes_claimed": sizes_claim,
        "sizes_match": sizes_re == sizes_claim,
        "sum_sizes": sum(sizes_re.values()),
        "all_36_rows_labels_identical": mapping_ok,
        "class_f2_to_f128_pairs": sorted([list(p) for p in pairs]),
        "class_f2_to_f128_is_identity": mapping_ok and identity_claim,
        "map_recomputed": map_re,
        "map_claimed": map_claim,
        "map_matches": map_re == map_claim,
        "sizes_equal_field_spectrum_n_iso": n_iso_match,
        "n_iso_sum_present_classes": sum(iso_pc[k]["n_iso"] for k in present_classes),
    }

    # ---- F_128-rational lines = c1 + 7*c7 --------------------------------
    line_rows = []
    hist_line_re = Counter()
    c7_nonzero = []
    for rep in reps:
        cl = claim_rows[rep]["class_f2"]
        cc = Counter(pc[cl]["cycle_type_27"])
        c1, c7 = cc.get(1, 0), cc.get(7, 0)
        nl = c1 + 7 * c7
        hist_line_re[nl] += 1
        if c7:
            c7_nonzero.append((cl, c7))
        line_rows.append({
            "rep": rep, "class_f2": cl, "c1": c1, "c7": c7,
            "n_lines_formula": nl,
            "n_lines_claimed": claim_rows[rep]["n_lines_f128"],
            "match": nl == claim_rows[rep]["n_lines_f128"],
        })
    hist_line_claim = {int(k): v for k, v in claim["line_count_histogram"].items()}
    no_cycle_len_div_7 = sum(1 for l in pc for x in pc[l]["cycle_type_27"] if x % 7 == 0) == 0
    line_block = {
        "formula": "fixed lines of g^7 = cycles of g of length dividing 7 = c1 + 7*c7",
        "c7_nonzero_classes": c7_nonzero,
        "no_cycle_length_divisible_by_7_among_all_25": no_cycle_len_div_7,
        "C1_P_at_2": pc["C1"]["P_at_2"],
        "C1_P_at_2_zero": pc["C1"]["P_at_2"] == 0,
        "per_rep": line_rows,
        "all_36_match": all(r["match"] for r in line_rows),
        "histogram_recomputed": {str(k): v for k, v in sorted(hist_line_re.items())},
        "histogram_claimed": {str(k): v for k, v in sorted(hist_line_claim.items())},
        "histogram_match": dict(hist_line_re) == hist_line_claim,
        "n_rows_with_27_lines": sum(1 for v in hist_line_re if v == 27 and hist_line_re[v]),
        "has_27_in_histogram": 27 in hist_line_re,
        "C1_present_in_A2": "C1" in present_classes,
        "claim_n_orbits_with_27_f128_lines_0": claim["summary"]["n_orbits_with_27_f128_lines"] == 0,
        "reason_no_27_lines": "g^7 fixing all 27 lines forces g^7=1, so ord(g)|7; "
                              "all orders are 1..6,8,9,10,12 so ord(g)=1 (C1); "
                              "C1 is absent from A_2 (P_C1(2)=0, and no C1 among the 36 reps)",
    }

    # ---- lower bound ------------------------------------------------------
    lower_block = {
        "n_f2_orbits": 36,
        "n_distinct_f128_frobenius_classes": len(bycls_re),
        "lower_bound_recomputed": len(bycls_re),
        "lower_bound_claimed": claim["summary"]["lower_bound_f128_classes"],
        "lower_bound_holds": len(bycls_re) == 18
        and claim["summary"]["lower_bound_f128_classes"] == 18,
        "upper_bound_claimed_in_json": "upper_bound" in claim
        or "upper_bound_f128_classes" in claim["summary"],
        "upper_bound_reason": "distinct F_128-Frobenius classes give non-isomorphic "
                              "surfaces, but 36 F_2 classes map to 18 classes with "
                              "multiplicities 1..6 (n_iso); whether F_2 classes in "
                              "one class remain non-isomorphic over F_128 is not "
                              "decided by this data, so only >=18 is claimed",
        "within_36_reps_upper_bound": 36,
    }

    # ---- collect compatibility checks / discrepancies ---------------------
    discrepancies = []
    if not point_block["all_36_point_counts_match"]:
        discrepancies.append("q=128 point counts disagree with claim")
    if not point_block["all_36_t7_match"]:
        discrepancies.append("t7 disagrees with claim")
    if not point_block["histogram_match"]:
        discrepancies.append("point histogram disagrees")
    if not point_block["t7_values_match"]:
        discrepancies.append("t7 values disagree")
    if not class_block["all_36_lookup_match"]:
        discrepancies.append("(t7, cycle type) lookup disagrees with class_f128")
    if not class_block["all_orders_preserved"]:
        discrepancies.append("order not preserved")
    if not class_block["all_cycle_types_preserved"]:
        discrepancies.append("cycle type not preserved")
    if not class_block["all_orders_equal_lcm_cycle_type"]:
        discrepancies.append("order != lcm(cycle type)")
    if not power_map_block["matches_claim_20_of_20"]:
        discrepancies.append("order<=6 power-map crosscheck differs from 20/20")
    if not rows_t7_group_ok:
        discrepancies.append("recomputed t7 differs from trace(g^7) from group rep")
    if not rows_p7_label_ok:
        discrepancies.append("group power7 class differs from claim")
    if not rows_p7_identity:
        discrepancies.append("group power7 class is not the identity label")
    if not group_block["cycle_type_g7_equals_g_all_25"]:
        discrepancies.append("cycle type(g^7) != cycle type(g) for some class")
    if not group_block["order_g7_equals_g_all_25"]:
        discrepancies.append("order(g^7) != order(g) for some class")
    if not group_block["class_sizes_match_field_spectrum"]:
        discrepancies.append("group class sizes disagree")
    if not partition_block["sizes_match"]:
        discrepancies.append("F128 partition sizes disagree")
    if not partition_block["class_f2_to_f128_is_identity"]:
        discrepancies.append("label map is not identity")
    if not partition_block["map_matches"]:
        discrepancies.append("label map disagrees with claim JSON")
    if not line_block["all_36_match"]:
        discrepancies.append("line counts disagree")
    if not line_block["histogram_match"]:
        discrepancies.append("line histogram disagrees")
    if line_block["has_27_in_histogram"]:
        discrepancies.append("a 27-line orbit appears")
    if not line_block["no_cycle_length_divisible_by_7_among_all_25"] or line_block["c7_nonzero_classes"]:
        discrepancies.append("unexpected 7-cycle or c7 > 0")
    if not line_block["C1_P_at_2_zero"]:
        discrepancies.append("C1 is in A_2 (P_at_2 != 0)")
    if not lower_block["lower_bound_holds"]:
        discrepancies.append("lower bound mismatch")

    out = {
        "meta": {
            "what": "independent verification of output/f128_base_change_geometry.json (K2964)",
            "generated_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            "script": "verify_f128_geometry.py",
            "own_modulus": "x^7 + x^3 + 1 (0x89); census used x^7 + x + 1 (0x83)",
            "own_engine": "embedded C++ (compiled in temp dir), all 2113665 points "
                          "of PG(3,128) for all 36 reps; also q=2,4,8,16",
            "group_check": "e6.enumerate_group (51840 elements) + TraceOracle + cycle types",
            "seconds_total": None,
        },
        "field_and_subfield": field_block,
        "point_counts": point_block,
        "lefketch_formula_checks": formula_block,
        "python_small_q_evaluator": py_block,
        "class_identification": class_block,
        "power_map_crosscheck_order_le_6": power_map_block,
        "group_power7_check": group_block,
        "f128_frobenius_partition": partition_block,
        "line_formula_and_histogram": line_block,
        "lower_bound": lower_block,
        "discrepancies": discrepancies,
        "all_checks_pass": not discrepancies,
        "concerns": [
            "The cycle-type argument is sound: gcd(7, ord(g))=1 for all 25 "
            "classes (orders 1..6,8,9,10,12), so g^7 has the same cycle type "
            "on the 27 lines; this was also checked directly on group reps "
            "for all 25 classes. The 25 classes are uniquely keyed by "
            "(trace, cycle type) (25 distinct keys).",
            "The (trace, cycle type) lookup uses the input field_spectrum "
            "table, but the group computation independently confirms, for "
            "all 36 reps, trace(g^7) = recomputed t7 and class(g^7) = "
            "claim class_f128 (including the order 8,9,10,12 classes not "
            "covered by the stored order<=6 power-map crosscheck).",
            "Only a lower bound is justified: 18 distinct F128-Frobenius "
            "classes give >=18 F128-isomorphism classes; 36 F2 classes "
            "collapse into 18 Frobenius classes (n_iso 1..6), and the data "
            "do not decide whether those remain distinct over F128 or give "
            "more than 18 total F128 classes. No upper bound is claimed.",
            "No 27-line orbit among the 36 base changes: C1 (split) is not "
            "in A_2; a 27-line orbit would force g^7=1 and ord(g)=1. This "
            "is not a claim about all F128-forms (split cubics exist over "
            "F128), only about these base changes.",
            "t7 is not stored in field_spectrum; it is obtained from direct "
            "counting. The Lefschetz formula #X(F_q)=q^2+1+q*tr(g|Pic) was "
            "checked directly for k=1..4 (q=2,4,8,16) on all 36 reps; for "
            "q=128 the resulting t7 agrees with trace(g^7) computed from "
            "the W(E6) group representative for every rep.",
        ],
    }
    out["meta"]["seconds_total"] = round(time.time() - t_start, 2)

    with open(os.path.join(OUT, "verify_f128_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("all checks pass:", out["all_checks_pass"])
    print("discrepancies:", discrepancies)
    print("q=128 counts match claim:", point_block["all_36_point_counts_match"],
          "| histogram match:", point_block["histogram_match"])
    print("t7 values:", point_block["t7_values_recomputed"])
    print("lookup match:", class_block["all_36_lookup_match"],
          "| order preserved:", class_block["all_orders_preserved"],
          "| cycle type preserved:", class_block["all_cycle_types_preserved"])
    print("group trace(g^7)=t7 all rows:", rows_t7_group_ok,
          "| group power7 class matches:", rows_p7_label_ok,
          "| identity:", rows_p7_identity)
    print("power map order<=6:", (pm_ok, pm_skip, pm_bad))
    print("partition:", len(bycls_re), sizes_re)
    print("line hist:", dict(sorted(hist_line_re.items())))
    print("small-q formula:", formula_block["summary"]["all_36_rows_agree_each_k"])
    print("total %.1fs" % (time.time() - t_start))
    return out


if __name__ == "__main__":
    main()
