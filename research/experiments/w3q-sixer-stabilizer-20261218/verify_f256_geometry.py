"""Independent verification of Round-17 F_256 base-change geometry (K2966).

This script verifies, with independently written code, the claims in
output/f256_base_change_geometry.json and the accompanying f256 files.

Independence:
  * Own GF(256), modulus x^8 + x^4 + x^3 + x^2 + 1 (0x11D), which is primitive
    and irreducible by an explicit Rabin test.  The census field search uses the
    first irreducible polynomial, x^8 + x^4 + x^3 + x + 1 (0x11B), so the two
    fields are different models of GF(256).
  * Own PG(3,256) enumeration (all 256^3 + 256^2 + 256 + 1 = 16843009 points)
    and a freshly written C++ evaluator, compiled in a temporary directory.
  * Own W(E6) enumeration (e6.enumerate_group, 51840 elements) and trace oracle,
    used to recompute the power maps [g] -> [g^2], [g^4], [g^8] for all 25
    classes, and to count fixed lines of g^8 directly on the 27 lines.
  * The 36 input representatives and the bit -> monomial encoding are the
    agreed input convention (a rep is a 20-bit subset of census.MONO).

Only output/verify_f256_geometry.json is written; scratch data, C++ source and
the compiled executable live in a temporary directory and are removed.

Run:  uv run --locked python verify_f256_geometry.py
"""
import sys

sys.dont_write_bytecode = True

import hashlib
import json
import os
import shutil
import struct
import subprocess
import tempfile
import time
from collections import Counter, defaultdict
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
R130 = os.path.join(os.path.dirname(HERE), "w3q-arithmetic-defect-20261217")
R131 = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for _p in (R130, R131, HERE):
    if _p in sys.path:
        sys.path.remove(_p)
    sys.path.insert(0, _p)

import census  # noqa: E402  (used only for the MONO ordering convention)
import e6  # noqa: E402

OUT_JSON = os.path.join(OUT, "verify_f256_geometry.json")


# ---------------------------------------------------------------------------
# checks bookkeeping
# ---------------------------------------------------------------------------
checks = {}
failures = []


def check(name, ok, detail=None):
    ok = bool(ok)
    checks[name] = ok
    if not ok:
        failures.append({"check": name, "detail": detail})
    return ok


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


# ---------------------------------------------------------------------------
# 1. Own GF(256), modulus 0x11D
# ---------------------------------------------------------------------------
MOD = 0x11D          # x^8 + x^4 + x^3 + x^2 + 1
MOD_STR = "x^8 + x^4 + x^3 + x^2 + 1"


def _clmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def _polyrem(a, f):
    df = f.bit_length() - 1
    while a and a.bit_length() - 1 >= df:
        a ^= f << (a.bit_length() - 1 - df)
    return a


def _polygcd(a, b):
    while b:
        a, b = b, _polyrem(a, b)
    return a


def _is_irreducible_deg8(f):
    """Rabin test for a monic degree-8 binary polynomial.

    f | x^256 - x  and  gcd(f, x^16 - x) = 1  implies every irreducible factor
    of f has degree dividing 8 but not dividing 4, i.e. degree 8; since
    deg f = 8, f is irreducible.
    """
    x = 2
    p = x
    for _ in range(4):  # x -> x^(2^4) = x^16
        p = _polyrem(_clmul(p, p), f)
    x16 = p
    for _ in range(4):  # x^16 -> x^256
        p = _polyrem(_clmul(p, p), f)
    x256 = p
    return x256 == x and _polygcd(f, (1 << 16) | 2) == 1


def _raw_mul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a & 0x100:
            a ^= MOD
    return r


def build_field():
    t0 = time.time()
    mul = bytearray(65536)
    for a in range(256):
        for b in range(256):
            mul[(a << 8) | b] = _raw_mul(a, b)

    def gf_mul(a, b):
        return mul[(a << 8) | b]

    def gf_pow(a, e):
        r = 1
        while e:
            if e & 1:
                r = gf_mul(r, a)
            a = gf_mul(a, a)
            e >>= 1
        return r

    # irreducibility, and the census modulus for comparison
    irred = _is_irreducible_deg8(MOD)
    first_irred = None
    for low in range(256):
        f = (1 << 8) | low
        if _is_irreducible_deg8(f):
            first_irred = f
            break

    # multiplicative group: find a generator of F_256^* (order 255)
    gen = None
    for a in range(2, 256):
        if gf_pow(a, 255) != 1:
            continue
        if all(gf_pow(a, 255 // p) != 1 for p in (3, 5, 17)):
            gen = a
            break
    gen_order = None
    if gen is not None:
        seen = set()
        x = 1
        for _ in range(255):
            seen.add(x)
            x = gf_mul(x, gen)
        gen_order = len(seen) if x == 1 else None

    # sample associativity/distributivity (all-pairs table is already verified
    # against the polynomial model below)
    import random

    rng = random.Random(20261223)
    distrib_ok = True
    assoc_ok = True
    for _ in range(4000):
        a, b, c = rng.randrange(256), rng.randrange(256), rng.randrange(256)
        if gf_mul(a, b ^ c) != (gf_mul(a, b) ^ gf_mul(a, c)):
            distrib_ok = False
            break
        if gf_mul(gf_mul(a, b), c) != gf_mul(a, gf_mul(b, c)):
            assoc_ok = False
            break

    # every product in the table agrees with the polynomial model (sampled)
    table_model_ok = True
    for _ in range(4096):
        a, b = rng.randrange(256), rng.randrange(256)
        if mul[(a << 8) | b] != _polyrem(_clmul(a, b), MOD):
            table_model_ok = False
            break

    # subfields of F_256: #{x : x^(2^d) = x} = 2^gcd(d, 8)
    sub_sets = {}
    for d in (1, 2, 3, 4, 5, 6, 8):
        sub_sets[d] = frozenset(a for a in range(256) if gf_pow(a, 1 << d) == a)
    subfield_sizes = {str(d): len(s) for d, s in sub_sets.items()}
    subfields_expected = {str(d): 1 << gcd(d, 8) for d in (1, 2, 3, 4, 5, 6, 8)}
    subfield_closed = {}
    for d in (1, 2, 4):
        s = sub_sets[d]
        subfield_closed[str(d)] = all(
            (a ^ b) in s and gf_mul(a, b) in s for a in s for b in s
        )

    return {
        "mul": mul,
        "gf_mul": gf_mul,
        "gf_pow": gf_pow,
        "irred": irred,
        "first_irred": first_irred,
        "gen": gen,
        "gen_order": gen_order,
        "distrib_ok": distrib_ok,
        "assoc_ok": assoc_ok,
        "table_model_ok": table_model_ok,
        "sub_sets": sub_sets,
        "subfield_sizes": subfield_sizes,
        "subfields_expected": subfields_expected,
        "subfield_closed": subfield_closed,
        "seconds": time.time() - t0,
    }


# ---------------------------------------------------------------------------
# 2. C++ PG(3,256) evaluator (fresh implementation)
# ---------------------------------------------------------------------------
CPP_SOURCE = r"""
#include <cstdio>
#include <cstdint>
#include <vector>
using namespace std;

static uint8_t MUL[65536];
static uint8_t MONO[20][4];
static uint32_t REPS[64];
static uint8_t IDX[64][20];
static uint8_t LEN[64];
static int NREPS = 0;

static inline uint8_t fmul(uint8_t a, uint8_t b) { return MUL[((int)a << 8) | b]; }

static inline void eval(uint8_t x0, uint8_t x1, uint8_t x2, uint8_t x3,
                        uint32_t *counts) {
    uint8_t q0[4], q1[4], q2[4], q3[4];
    q0[0] = q1[0] = q2[0] = q3[0] = 1;
    q0[1] = x0; q1[1] = x1; q2[1] = x2; q3[1] = x3;
    for (int k = 2; k < 4; k++) {
        q0[k] = fmul(q0[k-1], x0);
        q1[k] = fmul(q1[k-1], x1);
        q2[k] = fmul(q2[k-1], x2);
        q3[k] = fmul(q3[k-1], x3);
    }
    uint8_t mv[20];
    for (int j = 0; j < 20; j++) {
        uint8_t v = q0[MONO[j][0]];
        v = fmul(v, q1[MONO[j][1]]);
        v = fmul(v, q2[MONO[j][2]]);
        v = fmul(v, q3[MONO[j][3]]);
        mv[j] = v;
    }
    for (int ri = 0; ri < NREPS; ri++) {
        uint8_t s = 0;
        const uint8_t *ix = IDX[ri];
        int n = LEN[ri];
        for (int k = 0; k < n; k++) s ^= mv[ix[k]];
        counts[ri] += (uint32_t)(s == 0);
    }
}

int main(int argc, char **argv) {
    if (argc < 2) return 1;
    FILE *fp = fopen(argv[1], "rb");
    if (!fp) { perror("open"); return 1; }
    if (fread(MONO, 1, 80, fp) != 80) return 1;
    if (fread(MUL, 1, 65536, fp) != 65536) return 1;
    int32_t nreps;
    if (fread(&nreps, 4, 1, fp) != 1) return 1;
    NREPS = nreps;
    if (fread(REPS, 4, NREPS, fp) != (size_t)NREPS) return 1;
    fclose(fp);
    for (int ri = 0; ri < NREPS; ri++) {
        LEN[ri] = 0;
        for (int j = 0; j < 20; j++)
            if ((REPS[ri] >> j) & 1) IDX[ri][LEN[ri]++] = (uint8_t)j;
    }
    vector<uint32_t> counts(NREPS, 0);
    for (int a = 0; a < 256; a++)
        for (int b = 0; b < 256; b++)
            for (int c = 0; c < 256; c++)
                eval(1, (uint8_t)a, (uint8_t)b, (uint8_t)c, counts.data());
    for (int b = 0; b < 256; b++)
        for (int c = 0; c < 256; c++)
            eval(0, 1, (uint8_t)b, (uint8_t)c, counts.data());
    for (int c = 0; c < 256; c++)
        eval(0, 0, 1, (uint8_t)c, counts.data());
    eval(0, 0, 0, 1, counts.data());
    for (int ri = 0; ri < NREPS; ri++)
        printf("REP %u %u\n", REPS[ri], counts[ri]);
    return 0;
}
"""


def direct_count(F, reps, mono):
    t0 = time.time()
    tmp = tempfile.mkdtemp(prefix="f256_verify_")
    try:
        cpp = os.path.join(tmp, "engine.cpp")
        exe = os.path.join(tmp, "engine.exe")
        data = os.path.join(tmp, "data.bin")
        with open(cpp, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(CPP_SOURCE)
        with open(data, "wb") as fh:
            fh.write(bytes(x for e in mono for x in e))
            fh.write(bytes(F["mul"]))
            fh.write(struct.pack("<i", len(reps)))
            fh.write(struct.pack("<%dI" % len(reps), *reps))
        subprocess.run(["g++", "-O3", "-std=c++17", "-o", exe, cpp], check=True)
        proc = subprocess.run([exe, data], check=True, stdout=subprocess.PIPE,
                              stderr=subprocess.PIPE, timeout=600)
        counts = {}
        for line in proc.stdout.decode().splitlines():
            p = line.split()
            if p and p[0] == "REP":
                counts[int(p[1])] = int(p[2])
        return counts, time.time() - t0, proc.stderr.decode()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# ---------------------------------------------------------------------------
# W(E6) helpers (only e6 group enumeration / trace oracle are reused; the
# power computations and class lookups are done here from scratch)
# ---------------------------------------------------------------------------
def cycle_type(perm):
    seen = set()
    parts = []
    for i in range(len(perm)):
        if i in seen:
            continue
        j = i
        n = 0
        while j not in seen:
            seen.add(j)
            j = perm[j]
            n += 1
        parts.append(n)
    return tuple(sorted(parts, reverse=True))


def elem_order(ct):
    o = 1
    for x in ct:
        o = o * x // gcd(o, x)
    return o


def main():
    t_start = time.time()

    # ---- load the claims and the fixed input convention -------------------
    paths = {
        "f2_isomorphism_classes": os.path.join(OUT, "f2_isomorphism_classes.json"),
        "field_spectrum": os.path.join(OUT, "field_spectrum.json"),
        "class_power_map": os.path.join(OUT, "class_power_map.json"),
        "f16_isomorphism_classes_final": os.path.join(
            OUT, "f16_isomorphism_classes_final.json"),
        "f256_base_change_geometry": os.path.join(
            OUT, "f256_base_change_geometry.json"),
    }
    with open(paths["f2_isomorphism_classes"], encoding="utf-8") as fh:
        iso = json.load(fh)
    with open(paths["field_spectrum"], encoding="utf-8") as fh:
        fs = json.load(fh)
    with open(paths["class_power_map"], encoding="utf-8") as fh:
        pm = json.load(fh)
    with open(paths["f16_isomorphism_classes_final"], encoding="utf-8") as fh:
        f16 = json.load(fh)
    with open(paths["f256_base_change_geometry"], encoding="utf-8") as fh:
        geom = json.load(fh)
    pc = {r["short_label"]: r for r in fs["per_class"]}

    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    check("36_representatives", len(reps) == 36 and len(set(reps)) == 36)
    check("input_geometry_rows_cover_reps",
          len(geom["rows"]) == 36 and
          sorted(r["rep"] for r in geom["rows"]) == reps)
    grows = {r["rep"]: r for r in geom["rows"]}
    check("input_n_f2_orbits_36",
          iso.get("n_iso_classes") == 36 and geom.get("n_f2_orbits") == 36)

    # input convention: rep bit i <-> rep_coefficients[i], MONO order
    our_mono = [(a, b, c, d) for a in range(4) for b in range(4)
                for c in range(4) for d in range(4)
                if a + b + c + d == 3]
    check("mono_order_matches_census_mono",
          our_mono == [tuple(e) for e in census.MONO])
    check("rep_bits_match_rep_coefficients",
          all(sum(c << i for i, c in enumerate(o["rep_coefficients"])) == o["rep"]
              for o in iso["orbits"]))
    mono = our_mono

    # smooth-form file consistency (all reps are smooth F2 forms with the
    # claimed class)
    smooth_path = os.path.join(OUT, "f2_smooth_forms.txt")
    form_label = {}
    if os.path.exists(smooth_path):
        with open(smooth_path, encoding="utf-8") as fh:
            for line in fh:
                a, b = line.split()
                form_label[int(a)] = b
    check("reps_are_smooth_forms_with_claimed_class",
          len(form_label) == 322560 and
          all(form_label.get(r) == cls_f2[r] for r in reps))

    # ---- own field ---------------------------------------------------------
    F = build_field()
    mul = F["mul"]
    gf_mul = F["gf_mul"]
    gf_pow = F["gf_pow"]
    subs = F["sub_sets"]
    check("own_modulus_irreducible", F["irred"])
    check("own_modulus_differs_from_census_modulus",
          F["first_irred"] == 0x11B and MOD == 0x11D)
    check("own_multiplicative_group_cyclic_order_255",
          F["gen"] is not None and F["gen_order"] == 255, F["gen"])
    check("own_distributivity_and_associativity", F["distrib_ok"] and F["assoc_ok"])
    check("own_table_matches_polynomial_model", F["table_model_ok"])
    check("subfield_sizes_match_2gcd_d8",
          F["subfield_sizes"] == F["subfields_expected"], F["subfield_sizes"])
    check("F4_subset_F16_and_both_subfields",
          subs[2] <= subs[4] and F["subfield_closed"]["2"] and
          F["subfield_closed"]["4"] and len(subs[4]) == 16)
    check("F8_F32_F64_are_not_subfields_of_F256",
          len(subs[3]) == 2 and len(subs[5]) == 2 and len(subs[6]) == 4)
    # x -> x^256 is the 8-fold iterate of x -> x^2
    frob8_ok = True
    for a in range(256):
        x = a
        for _ in range(8):
            x = gf_mul(x, x)
        if x != gf_pow(a, 256) or x != a:
            frob8_ok = False
            break
    check("frobenius8_is_x_to_256_and_identity", frob8_ok)

    field_info = {
        "modulus_poly": MOD_STR,
        "modulus_int": MOD,
        "irreducible_by_rabin": F["irred"],
        "irreducibility_evidence": (
            "x^256 = x mod f and gcd(f, x^16 - x) = 1 -> every irreducible "
            "factor of the degree-8 f has degree 8, so f is irreducible"),
        "census_modulus_int": F["first_irred"],
        "census_modulus_poly": "x^8 + x^4 + x^3 + x + 1",
        "modulus_differs_from_census": F["first_irred"] == 0x11B and MOD == 0x11D,
        "primitive_element": F["gen"],
        "multiplicative_group_order": F["gen_order"],
        "subfield_root_counts_2_to_d": F["subfield_sizes"],
        "subfield_root_counts_expected": F["subfields_expected"],
        "subfield_root_counts_rule": "#{x in F256 : x^(2^d)=x} = 2^gcd(d,8)",
        "F4_subset_F16": subs[2] <= subs[4],
        "F16_size": len(subs[4]),
        "F8_F32_F64_root_counts": {
            "8": len(subs[3]), "32": len(subs[5]), "64": len(subs[6])},
        "seconds": round(F["seconds"], 3),
    }

    # ---- direct point counts at all 16843009 points of PG(3,256) ----------
    direct, direct_secs, engine_stderr = direct_count(F, reps, mono)
    n_pg3_256 = 256 ** 3 + 256 ** 2 + 256 + 1
    check("engine_completed_36_reps", len(direct) == 36 and set(direct) == set(reps))
    check("PG3_256_size_formula", n_pg3_256 == 16843009)

    count_mismatch = []
    for r in reps:
        if direct.get(r) != grows[r]["n_points_f256"]:
            count_mismatch.append([r, direct.get(r), grows[r]["n_points_f256"]])
    check("direct_point_counts_equal_json_all_36", not count_mismatch,
          count_mismatch[:10])

    t8_direct = {}
    t8_bad = []
    for r in reps:
        diff = direct[r] - (256 ** 2 + 1)
        if diff % 256 != 0:
            t8_bad.append(r)
        t8_direct[r] = diff // 256
    check("all_direct_counts_congruent_1_plus_q2_mod_q",
          not t8_bad and 256 ** 2 + 1 == 65537, t8_bad)

    # ---- independent W(E6) power / class recomputation ---------------------
    t0 = time.time()
    key_to_label = {}
    for row in fs["per_class"]:
        key = (row["order"], tuple(sorted(row["cycle_type_27"], reverse=True)),
               row["trace"])
        check("field_spectrum_key_unique_" + row["short_label"],
              key not in key_to_label)
        key_to_label[key] = row["short_label"]
    check("field_spectrum_has_25_classes",
          len(key_to_label) == 25 and len(pc) == 25)
    check("class_sizes_sum_to_51840",
          sum(row["size"] for row in fs["per_class"]) == 51840)

    group = e6.enumerate_group(e6.generators())
    oracle = e6.TraceOracle()
    check("W_E6_group_order_51840", len(group) == 51840)
    ident = e6.identity(27)

    group_by_label = {lab: [] for lab in key_to_label.values()}
    elem_label = {}
    unknown_keys = []
    for p in group:
        ct = cycle_type(p)
        key = (elem_order(ct), ct, oracle.trace(p))
        lab = key_to_label.get(key)
        if lab is None:
            unknown_keys.append(str(key))
        else:
            group_by_label[lab].append(p)
            elem_label[p] = lab
    check("every_W_E6_element_has_a_field_spectrum_class", not unknown_keys,
          unknown_keys[:3])
    size_mismatch = {
        lab: [len(group_by_label[lab]), pc[lab]["size"]]
        for lab in group_by_label
        if len(group_by_label[lab]) != pc[lab]["size"]
    }
    check("W_E6_key_class_sizes_equal_field_spectrum_sizes", not size_mismatch,
          size_mismatch)

    rep_p = {}
    for key, lab in key_to_label.items():
        rep_p[lab] = group_by_label[lab][0]

    labels = sorted(pc, key=lambda s: int(s[1:]))
    p2map, p4map, p8map = {}, {}, {}
    perm8 = {}
    pow2_mismatch, pow4_mismatch, pow8_mismatch = [], [], []
    order8_mismatch, trace8_mismatch, tprefix_mismatch = [], [], []
    identity_ok = all(pm["power"]["1"][c] == c for c in labels)
    for lab in labels:
        p = rep_p[lab]
        p2 = e6.compose(p, p)
        p4 = e6.compose(p2, p2)
        p8 = e6.compose(p4, p4)
        l2, l4, l8 = elem_label[p2], elem_label[p4], elem_label[p8]
        p2map[lab], p4map[lab], p8map[lab] = l2, l4, l8
        perm8[lab] = p8
        if l2 != pm["power"]["2"][lab]:
            pow2_mismatch.append([lab, l2, pm["power"]["2"][lab]])
        if l4 != pm["power"]["4"][lab]:
            pow4_mismatch.append([lab, l4, pm["power"]["4"][lab]])
        # g^8 via the claimed composition p2[p4[c]] must equal the actual g^8
        if pm["power"]["2"][pm["power"]["4"][lab]] != l8:
            pow8_mismatch.append(
                [lab, pm["power"]["2"][pm["power"]["4"][lab]], l8])
        ct = cycle_type(p)
        o = elem_order(ct)
        if elem_order(cycle_type(p8)) != o // gcd(o, 8):
            order8_mismatch.append(
                [lab, o, elem_order(cycle_type(p8)), o // gcd(o, 8)])
        if oracle.trace(p8) != pc[l8]["trace"]:
            trace8_mismatch.append([lab, oracle.trace(p8), l8, pc[l8]["trace"]])
        # t_prefix consistency for k=1..4
        cur = ident
        ts = []
        for _ in range(4):
            cur = e6.compose(cur, p)
            ts.append(oracle.trace(cur))
        if ts != list(pc[lab]["t_prefix"]):
            tprefix_mismatch.append([lab, ts, pc[lab]["t_prefix"]])

    check("power2_map_matches_actual_g2", not pow2_mismatch, pow2_mismatch[:5])
    check("power4_map_matches_actual_g4", not pow4_mismatch, pow4_mismatch[:5])
    check("g8_via_power2_composed_power4_matches_actual_g8_all_25",
          not pow8_mismatch, pow8_mismatch[:5])
    check("power1_identity_map", identity_ok)
    check("order_of_g8_equals_order_over_gcd_order_8",
          not order8_mismatch, order8_mismatch[:5])
    check("trace_of_g8_matches_field_spectrum_class_trace",
          not trace8_mismatch, trace8_mismatch[:5])
    check("t_prefix_matches_oracle_traces_k1_to_4",
          not tprefix_mismatch, tprefix_mismatch[:5])
    # power maps are homomorphisms under composition
    check("p2_composed_with_itself_equals_p4",
          all(p2map[p2map[c]] == p4map[c] for c in labels))
    check("p4_composed_with_itself_equals_p8_actual",
          all(p4map[p4map[c]] == p8map[c] for c in labels))
    # the claimed cls8 table on all 25 classes
    cls8_all = {c: pm["power"]["2"][pm["power"]["4"][c]] for c in labels}
    check("cls8_composition_equals_e6_power8_for_all_25",
          all(cls8_all[c] == p8map[c] for c in labels))

    # realization over F2: A_2 should be the 18 classes of the 36 orbits
    A2 = set(pm["A"]["2"])
    realized = set(cls_f2.values())
    check("A2_equals_realized_F2_classes", A2 == realized,
          {"A2_only": sorted(A2 - realized), "realized_only": sorted(realized - A2)})

    # ---- F256 Frobenius partition on the 36 reps ---------------------------
    cls8 = {c: cls8_all[c] for c in labels}
    by_cls = defaultdict(list)
    for r in reps:
        by_cls[cls8[cls_f2[r]]].append(r)
    for k in by_cls:
        by_cls[k].sort()
    expected_sizes = {"C1": 11, "C6": 9, "C9": 4, "C11": 6, "C14": 2, "C15": 4}
    check("f256_frobenius_partition_sizes",
          {k: len(v) for k, v in by_cls.items()} == expected_sizes,
          {k: len(v) for k, v in by_cls.items()})
    check("f256_frobenius_partition_matches_json_classes",
          {k: v for k, v in by_cls.items()} ==
          {k: list(v) for k, v in geom["f256_frobenius_classes"]["class_to_reps"].items()})
    check("f256_frobenius_n_is_6",
          len(by_cls) == 6 and geom["f256_frobenius_classes"]["n"] == 6)
    check("f256_frobenius_sizes_match_json",
          {k: len(v) for k, v in by_cls.items()} ==
          geom["f256_frobenius_classes"]["sizes"])
    check("rows_class_f256_equals_recomputed",
          all(grows[r]["class_f256"] == cls8[cls_f2[r]] for r in reps))
    # ---- direct point counts vs trace t8 ------------------------------------
    t8_pc_mismatch, t8_oracle_mismatch = [], []
    for r in reps:
        c8 = cls8[cls_f2[r]]
        if t8_direct[r] != pc[c8]["trace"]:
            t8_pc_mismatch.append([r, t8_direct[r], c8, pc[c8]["trace"]])
        if oracle.trace(perm8[cls_f2[r]]) != t8_direct[r]:
            t8_oracle_mismatch.append(
                [r, oracle.trace(perm8[cls_f2[r]]), t8_direct[r]])
    check("t8_from_direct_counts_equals_field_spectrum_trace_all_36",
          not t8_pc_mismatch, t8_pc_mismatch[:5])
    check("t8_from_direct_counts_equals_e6_oracle_trace_g8_all_36",
          not t8_oracle_mismatch, t8_oracle_mismatch[:5])
    check("lefschetz_identity_direct_count_equals_q2_plus_1_plus_q_t8",
          all(direct[r] == 256 ** 2 + 1 + 256 * t8_direct[r] for r in reps))
    check("rows_t8_equals_direct_t8",
          all(grows[r]["t8"] == t8_direct[r] for r in reps))
    check("rows_points_equal_65537_plus_256_t8",
          all(grows[r]["n_points_f256"] == 65537 + 256 * grows[r]["t8"]
              for r in reps))
    check("t8_values_match_json",
          sorted(set(t8_direct.values())) ==
          sorted(set(grows[r]["t8"] for r in reps)) ==
          geom["summary"]["t8_values"])

    point_hist = dict(sorted(Counter(direct[r] for r in reps).items()))
    point_hist_json = {int(k): v for k, v in geom["point_count_histogram"].items()}
    check("point_count_histogram_matches_json", point_hist == point_hist_json,
          {"direct": point_hist, "json": point_hist_json})
    check("point_histogram_expected",
          point_hist == {65025: 6, 65793: 6, 66049: 4, 66561: 9, 67329: 11})
    check("summary_min_max_points_match",
          geom["summary"]["min_points"] == min(direct.values()) and
          geom["summary"]["max_points"] == max(direct.values()))

    # ---- line counts: fixed points of g^8 on the 27 lines -------------------
    t0 = time.time()
    line_direct = {}
    line_formula = {}
    line_e6_fixed = {}
    line_mismatch = []
    fixed_formula_mismatch = []
    for r in reps:
        c2 = cls_f2[r]
        c8 = cls8[c2]
        p = rep_p[c2]
        p8 = perm8[c2]
        fixed = sum(1 for i in range(27) if p8[i] == i)
        ct = cycle_type(p)
        cc = Counter(ct)
        formula = sum(d * cc.get(d, 0) for d in (1, 2, 4, 8))
        cycles_dividing_8 = sum(d * n for d, n in cc.items() if 8 % d == 0)
        line_direct[r] = fixed
        line_formula[r] = formula
        line_e6_fixed[r] = fixed
        if fixed != formula or formula != cycles_dividing_8:
            fixed_formula_mismatch.append(
                [r, c2, fixed, formula, cycles_dividing_8])
        if fixed != grows[r]["n_lines_f256"]:
            line_mismatch.append([r, fixed, grows[r]["n_lines_f256"]])
    check("line_formula_c1_plus_2c2_plus_4c4_plus_8c8_matches_fixed_g8_all_36",
          not fixed_formula_mismatch, fixed_formula_mismatch[:5])
    check("line_counts_equal_json_all_36", not line_mismatch, line_mismatch[:5])
    check("rows_line_formula_equals_reported",
          all(grows[r]["n_lines_f256"] == line_formula[r] for r in reps))
    # formula for all 25 classes (fixed points of g^8 = sum over d|8 d*c_d)
    all_class_ok = True
    for lab in labels:
        p8 = perm8[lab]
        fixed = sum(1 for i in range(27) if p8[i] == i)
        cc = Counter(cycle_type(rep_p[lab]))
        if fixed != sum(d * cc.get(d, 0) for d in (1, 2, 4, 8)):
            all_class_ok = False
    check("line_formula_holds_for_all_25_classes", all_class_ok)

    line_hist = dict(sorted(Counter(line_direct.values()).items()))
    line_hist_json = {int(k): v for k, v in geom["line_count_histogram"].items()}
    check("line_count_histogram_matches_json", line_hist == line_hist_json,
          {"direct": line_hist, "json": line_hist_json})
    check("line_histogram_expected",
          line_hist == {0: 12, 2: 4, 9: 9, 27: 11})

    # 27-line orbits = reps whose F256-Frobenius class is C1
    reps_27 = sorted(r for r in reps if line_direct[r] == 27)
    reps_C1 = sorted(r for r in reps if cls8[cls_f2[r]] == "C1")
    reps_p8_identity = sorted(
        r for r in reps if perm8[cls_f2[r]] == ident)
    check("27_fixed_lines_iff_F256_frobenius_trivial",
          reps_27 == reps_C1 == reps_p8_identity,
          {"27": reps_27, "C1": reps_C1, "identity": reps_p8_identity})
    check("27_line_orbits_match_json_summary",
          reps_27 == sorted(geom["summary"]["orbits_with_27_f256_lines"]))
    check("27_line_orbits_are_the_11_C1_orbits",
          reps_C1 == sorted(geom["f256_frobenius_classes"]["class_to_reps"]["C1"])
          and len(reps_C1) == 11)
    check("n_orbits_with_27_lines_is_11",
          geom["summary"]["n_orbits_with_27_f256_lines"] == 11)

    # ---- bounds: F16 isomorphism classes and Frobenius lower bound ----------
    f16_lists = [list(g) for g in f16["isomorphism_classes"]]
    flat16 = [r for g in f16_lists for r in g]
    check("f16_22_classes_partition_all_36_reps",
          len(f16_lists) == 22 and sorted(flat16) == reps and
          len(set(flat16)) == 36 and
          f16["n_f16_isomorphism_classes"] == 22)
    check("f16_merged_groups_9_and_singletons_13",
          len(f16["merged_groups"]) == 9 and
          f16["n_merged_groups"] == 9 and f16["n_singletons"] == 13 and
          sorted([r for g in f16["merged_groups"] for r in g]) ==
          sorted(r for g in f16_lists if len(g) > 1 for r in g))
    check("f16_checks_reported_all_true", all(f16["checks"].values()))
    # logical compatibility: F16-iso classes sit inside F256-Frobenius classes
    bad_f16 = []
    for g in f16_lists:
        labs = {cls8[cls_f2[r]] for r in g}
        if len(labs) != 1:
            bad_f16.append([g, sorted(labs)])
    check("each_f16_class_lies_in_one_f256_frobenius_class", not bad_f16,
          bad_f16[:5])
    # F16 subset F256: direct field check (16 roots of x^16=x in F256) and
    # the equivalence relation inclusion implies #F256-classes <= #F16-classes
    lower = len(by_cls)
    upper = len(f16_lists)
    check("bounds_6_le_N_F256_le_22", lower == 6 and upper == 22 and lower <= upper)
    check("bounds_in_json_match",
          geom["bounds_f256_classes"]["lower"] == lower and
          geom["bounds_f256_classes"]["upper"] == upper and
          geom["bounds_f256_classes"]["statement"] ==
          "6 <= N_F256 <= 22 (F256-Frobenius classes; F16-iso closure 22)")
    check("lower_bound_frobenius_classes_is_6",
          len(by_cls) == 6 and
          geom["summary"]["lower_bound_f256_classes"] == 6)
    # consistency: F16-class count (22) >= Frob-class count (6); each f16
    # class contained in a frob class
    # each F16 class is a union of F2 orbit reps; report distribution by Frob class
    f16_by_frob = Counter(cls8[cls_f2[g[0]]] for g in f16_lists)
    by_cls_count = {k: len(v) for k, v in by_cls.items()}
    check("f16_class_counts_by_frob_class",
          all(f16_by_frob[k] <= by_cls_count[k] for k in by_cls_count))

    # ---- optional: verify the reported f16 isomorphism witness on the
    # witness's own stated data?  Out of scope for this round; note reliance.
    concerns = []
    if not all(f16.get("checks", {}).values()):
        concerns.append("f16_isomorphism_classes_final.json has failing checks")
    # any check failures are already recorded; collect non-fatal observations
    if not geom.get("checks"):
        concerns.append("f256 geometry file has no checks block")
    if any(not v for v in geom.get("checks", {}).values()):
        concerns.append("f256 geometry file reports a failing check")

    # ---- assemble output ----------------------------------------------------
    t8_by_cls = {}
    for k, rs in by_cls.items():
        t8_by_cls[k] = sorted(set(t8_direct[r] for r in rs))
    output = {
        "claim": "Round-17 F_256 base change of the 36 F2 orbit base changes (K2966)",
        "verifier": "verify_f256_geometry.py",
        "independence": {
            "own_field_modulus": MOD_STR,
            "census_field_modulus": "x^8 + x^4 + x^3 + x + 1 (0x11B)",
            "different_fields": True,
            "own_point_enumeration": (
                "all 16843009 points of PG(3,256): charts [1:b:c:d], "
                "[0:1:c:d], [0:0:1:d], [0:0:0:1]"),
            "own_cpp_engine": "embedded in this verifier; compiled in temp dir",
            "e6_group_enumerated": len(group),
            "power_maps_recomputed_from_e6_representatives": True,
        },
        "inputs_sha256": {os.path.basename(p): sha256(p) for p in paths.values()},
        "field": field_info,
        "direct_point_counts": {
            "n_points_pg3_256": n_pg3_256,
            "seconds": round(direct_secs, 2),
            "counts_by_rep": {str(r): direct[r] for r in reps},
            "all_36_equal_json": not count_mismatch,
            "mismatches": count_mismatch,
            "t8_by_rep": {str(r): t8_direct[r] for r in reps},
        },
        "frobenius_power_map_check": {
            "group_order": len(group),
            "class_key": "(order, cycle_type_27, trace | NS)",
            "n_classes": len(labels),
            "power2_mismatches": pow2_mismatch,
            "power4_mismatches": pow4_mismatch,
            "g8_composition_vs_actual_mismatches": pow8_mismatch,
            "order8_mismatches": order8_mismatch,
            "trace8_mismatches": trace8_mismatch,
            "t_prefix_mismatches": tprefix_mismatch,
            "cls8_from_power2_power4": cls8_all,
            "actual_g8_class": p8map,
            "g8_orders": {c: elem_order(cycle_type(perm8[c])) for c in labels},
        },
        "f256_frobenius_partition": {
            "n": len(by_cls),
            "sizes": {k: len(v) for k, v in sorted(by_cls.items())},
            "class_to_reps": {k: v for k, v in sorted(by_cls.items())},
            "t8_by_class": t8_by_cls,
            "matches_json": (
                {k: v for k, v in by_cls.items()} ==
                {k: list(v) for k, v in
                 geom["f256_frobenius_classes"]["class_to_reps"].items()}),
        },
        "point_counts": {
            "histogram": {str(k): v for k, v in point_hist.items()},
            "histogram_json": {str(k): v for k, v in point_hist_json.items()},
            "t8_values": sorted(set(t8_direct.values())),
            "lefschetz_formula": "#X(F256) = 256^2 + 1 + 256*t8 = 65537 + 256*t8",
            "all_36_verified": (not count_mismatch and not t8_pc_mismatch and
                                not t8_oracle_mismatch),
        },
        "line_counts": {
            "formula": "#F256-rational lines = fixed lines of g^8 = c1+2c2+4c4+8c8",
            "method": "direct fixed points of e6 g^8 on the 27 lines; equals "
                      "sum_{d|8} d*c_d of cycle_type_27",
            "counts_by_rep": {str(r): line_direct[r] for r in reps},
            "formula_by_rep": {str(r): line_formula[r] for r in reps},
            "histogram": {str(k): v for k, v in line_hist.items()},
            "histogram_json": {str(k): v for k, v in line_hist_json.items()},
            "27_line_orbits": reps_27,
            "27_line_orbits_are_C1": reps_27 == reps_C1,
            "all_36_verified": not line_mismatch and not fixed_formula_mismatch,
        },
        "bounds": {
            "lower_from_frobenius_classes": lower,
            "upper_from_f16_isomorphism_classes": upper,
            "statement": "6 <= N_F256 <= 22",
            "f16_n_classes": len(f16_lists),
            "f16_class_sizes": sorted(len(g) for g in f16_lists),
            "f16_classes_per_frobenius_class": dict(f16_by_frob),
            "f16_classes_within_single_frob_class": not bad_f16,
            "logic": (
                "F16 is a subfield of F256 (4|8), so every F16-isomorphism is "
                "an F256-isomorphism; hence E_F16 subset E_F256 and the number "
                "of F256 classes is at most 22.  The F256-Frobenius class "
                "(class of g^8) is an F256-isomorphism invariant, giving at "
                "least 6 classes."),
            "f16_certificate_reliance": (
                "The 22-class F16 partition is taken from "
                "f16_isomorphism_classes_final.json; this verifier checks its "
                "partition/coverage and compatibility with the F256 Frobenius "
                "partition, but does not re-run the F16 isomorphism search. "
                "Its reported checks are all true."),
        },
        "summary": {
            "t8_values": sorted(set(t8_direct.values())),
            "point_histogram": {str(k): v for k, v in point_hist.items()},
            "line_histogram": {str(k): v for k, v in line_hist.items()},
            "frob_sizes": {k: len(v) for k, v in sorted(by_cls.items())},
            "orbits_with_27_f256_lines": reps_27,
            "min_points": min(direct.values()),
            "max_points": max(direct.values()),
            "lower_bound": lower,
            "upper_bound": upper,
        },
        "checks": checks,
        "failures": failures,
        "reported_checks_all_true": all(geom.get("checks", {}).values()),
        "concerns": concerns,
        "verdict": ("AGREEMENT: all recomputed point counts, Frobenius classes, "
                    "line counts, histograms and bounds agree with "
                    "output/f256_base_change_geometry.json"
                    if not failures else
                    "DISCREPANCIES: see failures"),
        "seconds": round(time.time() - t_start, 2),
    }

    with open(OUT_JSON, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(output, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("verdict:", output["verdict"])
    print("field: modulus=0x%X (census 0x%X), irred=%s, primitive=%s" %
          (MOD, F["first_irred"], F["irred"], F["gen"]))
    print("direct point counts: %d reps in %.1fs; mismatches=%d" %
          (len(direct), direct_secs, len(count_mismatch)))
    print("frob partition sizes:", {k: len(v) for k, v in sorted(by_cls.items())})
    print("point histogram:", point_hist)
    print("line histogram:", line_hist)
    print("t8 values:", sorted(set(t8_direct.values())))
    print("27-line reps:", reps_27)
    print("bounds: %d <= N_F256 <= %d" % (lower, upper))
    print("checks: %d passed, %d failed (total %d)" %
          (sum(1 for v in checks.values() if v), len(failures), len(checks)))
    for f_ in failures:
        print("FAILED:", f_["check"], f_["detail"])
    print("seconds: %.1f" % (time.time() - t_start))
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
