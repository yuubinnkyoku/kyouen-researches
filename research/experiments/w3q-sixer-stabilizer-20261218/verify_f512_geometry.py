"""Independent verification of Round-18 F_512 base-change geometry (K2967).

Verifies, with independently written code, the claims in
output/f512_base_change_geometry.json.

Independence:
  * Own GF(512), modulus x^9 + x^4 + 1 (0x211), the *second* irreducible
    degree-9 binary polynomial (the census field search takes the first,
    x^9 + x + 1 = 0x203), irreducible by an explicit Rabin test.  Own
    GF(2^k) models for k = 1..8 too (second irreducible where it exists).
  * Own PG(3,512) enumeration and a freshly written C++ evaluator.
    It evaluates the homogeneous cubic in the last coordinate by Horner's
    rule and is self-tested against direct monomial evaluation; for
    q = 2,4,8,16 it is also checked against a pure-Python point count.
  * Own W(E6) enumeration (e6.enumerate_group, 51840 elements) and trace
    oracle; the power maps g^k for k = 1..9 are recomputed literally from
    representatives (compose g k times), not taken from class_power_map.
    Only their agreement with class_power_map is checked.
  * The 36 representatives, the bit -> monomial encoding and the F8
    isomorphism certificate are inputs (agreed conventions / prior round).
    The F8 certificate itself is not re-searched here; its partition,
    coverage, recorded isomorphisms and graph closure are checked.

Direct counts: every point of PG(3,q) is evaluated for all 36 reps for
q = 2,4,8,16,32,64,128,256 (formula machinery at smaller fields) and for
all 36 reps at q = 512 (134480385 points; see direct_point_counts).  No
enumeration at q = 512 is assumed in the formula checks.

Only output/verify_f512_geometry.json is written; scratch lives in a
temporary directory and is removed.

Run:  uv run --locked python verify_f512_geometry.py
"""
import sys

sys.dont_write_bytecode = True

import hashlib
import json
import os
import random
import shutil
import struct
import subprocess
import tempfile
import time
from array import array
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

import census  # noqa: E402  (MONO ordering convention only)
import e6  # noqa: E402

OUT_JSON = os.path.join(OUT, "verify_f512_geometry.json")

# reps to count directly at q=512.  Default: all 36 (measured ~22s, so the
# full point histogram is verified directly).  F512_DIRECT_REPS=a,b,c restricts
# the set for a quick run.
_DIRECT_ENV = os.environ.get("F512_DIRECT_REPS", "")
if _DIRECT_ENV.strip().lower() == "all" or not _DIRECT_ENV.strip():
    DIRECT_REPS_REQUEST = None            # resolved to all 36 after input load
else:
    DIRECT_REPS_REQUEST = [int(x) for x in _DIRECT_ENV.split(",") if x.strip()]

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
# 1. Own GF(2^k), k = 1..9
# ---------------------------------------------------------------------------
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


def _prime_factors(n):
    out = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def _is_irreducible(f, k):
    """Rabin test for a monic degree-k binary polynomial f."""
    x = 2
    xmod = _polyrem(x, f)
    p = x
    for _ in range(k):          # x -> x^(2^k)
        p = _polyrem(_clmul(p, p), f)
    if p != xmod:
        return False
    for l in _prime_factors(k):
        p = x
        for _ in range(k // l):  # x -> x^(2^(k/l))
            p = _polyrem(_clmul(p, p), f)
        if _polygcd(f, p ^ xmod) != 1:
            return False
    return True


def _raw_mul(a, b, k, mod):
    r = 0
    hi = 1 << k
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a & hi:
            a ^= mod
    return r


def build_gf(k):
    """Own GF(2^k): second irreducible (first for k=1,2 where it is unique)."""
    t0 = time.time()
    q = 1 << k
    first = second = None
    for low in range(1, q):
        f = (1 << k) | low
        if _is_irreducible(f, k):
            if first is None:
                first = f
            elif second is None:
                second = f
                break
    mod = second if second is not None else first

    if q == 2:
        gen = 1
        exp = [1]
    else:
        pf = _prime_factors(q - 1)
        gen = None
        for a in range(2, q):
            # order divides q-1; test divisibility via raw multiplication
            x = 1
            e = q - 1
            base = a
            while e:
                if e & 1:
                    x = _raw_mul(x, base, k, mod)
                base = _raw_mul(base, base, k, mod)
                e >>= 1
            if x != 1:
                continue
            ok = True
            for p in pf:
                e = (q - 1) // p
                x = 1
                base = a
                while e:
                    if e & 1:
                        x = _raw_mul(x, base, k, mod)
                    base = _raw_mul(base, base, k, mod)
                    e >>= 1
                if x == 1:
                    ok = False
                    break
            if ok:
                gen = a
                break
        exp = []
        x = 1
        for _ in range(q - 1):
            exp.append(x)
            x = _raw_mul(x, gen, k, mod)

    log = [-1] * q
    for i, x in enumerate(exp):
        log[x] = i
    mul = [0] * (q * q)
    for a in range(1, q):
        base = a * q
        la = log[a]
        for b in range(1, q):
            mul[base + b] = exp[(la + log[b]) % (q - 1)]

    # full check of the log/exp table against the polynomial model
    bad = 0
    for a in range(q):
        for b in range(q):
            if mul[a * q + b] != _raw_mul(a, b, k, mod):
                bad += 1
    # axioms on random samples; inverses for all nonzero; Frobenius identity
    rng = random.Random(20261223 + k)
    assoc = distrib = comm = True
    for _ in range(1500):
        a = rng.randrange(q)
        b = rng.randrange(q)
        c = rng.randrange(q)
        ab = mul[a * q + b]
        if ab != mul[b * q + a]:
            comm = False
        if mul[ab * q + c] != mul[a * q + mul[b * q + c]]:
            assoc = False
        if mul[a * q + (b ^ c)] != (ab ^ mul[a * q + c]):
            distrib = False
        if not (comm and assoc and distrib):
            break
    inv_ok = True
    if q > 2:
        for a in range(1, q):
            b = exp[(q - 1 - log[a]) % (q - 1)]
            if mul[a * q + b] != 1:
                inv_ok = False
                break
    frob_ok = True
    for a in range(q):
        x = a
        for _ in range(k):
            x = mul[x * q + x]
        if x != a:
            frob_ok = False
            break
    gen_order = None
    if q > 2:
        seen = set()
        x = 1
        for _ in range(q - 1):
            seen.add(x)
            x = _raw_mul(x, gen, k, mod)
        gen_order = len(seen) if x == 1 else None
    return {
        "k": k, "q": q, "mod": mod, "mod_poly": _poly_str(mod, k),
        "first_irred": first, "second_irred": second,
        "mod_is_second": second is not None,
        "gen": gen, "gen_order": gen_order,
        "exp": exp, "log": log, "mul": mul,
        "raw_table_mismatches": bad,
        "commutative": comm, "associative": assoc, "distributive": distrib,
        "inverses_ok": inv_ok, "frobenius_q_identity": frob_ok,
        "seconds": round(time.time() - t0, 3),
    }


def _poly_str(f, k):
    terms = []
    for i in range(k, -1, -1):
        if (f >> i) & 1:
            if i == 0:
                terms.append("1")
            elif i == 1:
                terms.append("x")
            else:
                terms.append("x^%d" % i)
    return " + ".join(terms)


def subfield_root_counts(F):
    """#{x : x^(2^d) = x} = 2^gcd(d, k); also closure of the F8 part."""
    k = F["k"]
    q = F["q"]
    mul = F["mul"]
    out = {}
    sets = {}
    for d in range(1, k + 1):
        s = set()
        for x in range(q):
            y = x
            for _ in range(d):
                y = mul[y * q + y]
            if y == x:
                s.add(x)
        sets[d] = s
        out[str(d)] = len(s)
    expected = {str(d): 1 << gcd(d, k) for d in range(1, k + 1)}
    closed = {}
    for d in range(1, k + 1):
        s = sets[d]
        closed[str(d)] = all(
            (a ^ b) in s and mul[a * q + b] in s for a in s for b in s
        )
    return out, expected, closed, sets


# ---------------------------------------------------------------------------
# 2. C++ PG(3,q) evaluator (fresh implementation)
# ---------------------------------------------------------------------------
CPP_SOURCE = r"""
#include <cstdio>
#include <cstdint>
#include <vector>
using namespace std;

static int Q;
static vector<uint16_t> MUL;
static int MONO[20][4];
static int NREPS;
static vector<uint32_t> REPS;
static vector<long long> CNT;

static inline uint16_t fmul(uint16_t a, uint16_t b) {
    return MUL[(size_t)a * Q + b];
}

// direct monomial evaluation (used only for the self-test)
static int eval_direct(uint16_t x0, uint16_t x1, uint16_t x2, uint16_t x3,
                       uint32_t rep) {
    uint16_t xs[4] = {x0, x1, x2, x3};
    uint16_t pw[4][4];
    for (int v = 0; v < 4; v++) {
        pw[v][0] = 1;
        for (int e = 1; e < 4; e++) pw[v][e] = fmul(pw[v][e - 1], xs[v]);
    }
    uint16_t s = 0;
    for (int j = 0; j < 20; j++) {
        if ((rep >> j) & 1u) {
            uint16_t v = pw[0][MONO[j][0]];
            v = fmul(v, pw[1][MONO[j][1]]);
            v = fmul(v, pw[2][MONO[j][2]]);
            v = fmul(v, pw[3][MONO[j][3]]);
            s ^= v;
        }
    }
    return s == 0;
}

int main(int argc, char **argv) {
    if (argc < 2) return 1;
    FILE *fp = fopen(argv[1], "rb");
    if (!fp) { perror("open"); return 1; }
    int32_t q32;
    if (fread(&q32, 4, 1, fp) != 1) return 1;
    Q = q32;
    for (int j = 0; j < 20; j++)
        for (int e = 0; e < 4; e++) {
            uint8_t b;
            if (fread(&b, 1, 1, fp) != 1) return 1;
            MONO[j][e] = b;
        }
    MUL.resize((size_t)Q * Q);
    if (fread(MUL.data(), 2, MUL.size(), fp) != MUL.size()) return 1;
    int32_t nr;
    if (fread(&nr, 4, 1, fp) != 1) return 1;
    NREPS = nr;
    REPS.resize(NREPS);
    if (fread(REPS.data(), 4, NREPS, fp) != (size_t)NREPS) return 1;
    fclose(fp);
    CNT.assign(NREPS, 0);

    // self-test: Horner values must equal direct monomial evaluation on
    // random points in all four charts
    uint32_t seed = 20261223u;
    for (int ri = 0; ri < NREPS; ri++) {
        uint32_t rep = REPS[ri];
        for (int t = 0; t < 500; t++) {
            seed = seed * 1664525u + 1013904223u;
            uint16_t u = (uint16_t)(seed % (uint32_t)Q);
            seed = seed * 1664525u + 1013904223u;
            uint16_t v = (uint16_t)(seed % (uint32_t)Q);
            seed = seed * 1664525u + 1013904223u;
            uint16_t w = (uint16_t)(seed % (uint32_t)Q);
            uint16_t pu[4], pv[4];
            pu[0] = pv[0] = 1;
            for (int e = 1; e < 4; e++) {
                pu[e] = fmul(pu[e - 1], u);
                pv[e] = fmul(pv[e - 1], v);
            }
            uint16_t B[4] = {0, 0, 0, 0};
            for (int j = 0; j < 20; j++) if ((rep >> j) & 1u)
                B[MONO[j][3]] ^= fmul(pu[MONO[j][1]], pv[MONO[j][2]]);
            uint16_t val = B[3];
            val = fmul(val, w) ^ B[2];
            val = fmul(val, w) ^ B[1];
            val = fmul(val, w) ^ B[0];
            if ((val == 0) != eval_direct(1, u, v, w, rep)) {
                fprintf(stderr, "SELFTEST chart1 fail\n");
                return 2;
            }
            uint16_t C[4] = {0, 0, 0, 0};
            for (int j = 0; j < 20; j++) if ((rep >> j) & 1u) {
                if (MONO[j][0] != 0) continue;
                C[MONO[j][3]] ^= pu[MONO[j][2]];
            }
            val = C[3];
            val = fmul(val, v) ^ C[2];
            val = fmul(val, v) ^ C[1];
            val = fmul(val, v) ^ C[0];
            if ((val == 0) != eval_direct(0, 1, u, v, rep)) {
                fprintf(stderr, "SELFTEST chart2 fail\n");
                return 2;
            }
            uint16_t D[4] = {0, 0, 0, 0};
            for (int j = 0; j < 20; j++) if ((rep >> j) & 1u)
                if (MONO[j][0] == 0 && MONO[j][1] == 0)
                    D[MONO[j][3]] ^= 1;
            val = D[3];
            val = fmul(val, u) ^ D[2];
            val = fmul(val, u) ^ D[1];
            val = fmul(val, u) ^ D[0];
            if ((val == 0) != eval_direct(0, 0, 1, u, rep)) {
                fprintf(stderr, "SELFTEST chart3 fail\n");
                return 2;
            }
            uint16_t c4 = 0;
            for (int j = 0; j < 20; j++) if ((rep >> j) & 1u)
                if (MONO[j][0] == 0 && MONO[j][1] == 0 && MONO[j][2] == 0)
                    c4 ^= 1;
            if ((c4 == 0) != eval_direct(0, 0, 0, 1, rep)) {
                fprintf(stderr, "SELFTEST chart4 fail\n");
                return 2;
            }
        }
    }
    fprintf(stderr, "selftest ok\n");

    long long total = 0;

    // Chart 1: (1, u, v, w):  B_k(u,v) w^k, Horner in w
    for (int u = 0; u < Q; u++) {
        uint16_t pu[4];
        pu[0] = 1;
        for (int e = 1; e < 4; e++) pu[e] = fmul(pu[e - 1], (uint16_t)u);
        for (int v = 0; v < Q; v++) {
            uint16_t pv[4];
            pv[0] = 1;
            for (int e = 1; e < 4; e++) pv[e] = fmul(pv[e - 1], (uint16_t)v);
            for (int ri = 0; ri < NREPS; ri++) {
                uint32_t rep = REPS[ri];
                uint16_t B[4] = {0, 0, 0, 0};
                for (int j = 0; j < 20; j++) if ((rep >> j) & 1u)
                    B[MONO[j][3]] ^= fmul(pu[MONO[j][1]], pv[MONO[j][2]]);
                uint16_t B0 = B[0], B1 = B[1], B2 = B[2], B3 = B[3];
                long long c = 0;
                for (int w = 0; w < Q; w++) {
                    uint16_t val = fmul(B3, (uint16_t)w) ^ B2;
                    val = fmul(val, (uint16_t)w) ^ B1;
                    val = fmul(val, (uint16_t)w) ^ B0;
                    c += (val == 0);
                }
                CNT[ri] += c;
            }
        }
        total += (long long)Q * Q;
    }

    // Chart 2: (0, 1, u, v)
    for (int u = 0; u < Q; u++) {
        uint16_t pu[4];
        pu[0] = 1;
        for (int e = 1; e < 4; e++) pu[e] = fmul(pu[e - 1], (uint16_t)u);
        for (int ri = 0; ri < NREPS; ri++) {
            uint32_t rep = REPS[ri];
            uint16_t C[4] = {0, 0, 0, 0};
            for (int j = 0; j < 20; j++) if ((rep >> j) & 1u) {
                if (MONO[j][0] != 0) continue;
                C[MONO[j][3]] ^= pu[MONO[j][2]];
            }
            long long c = 0;
            for (int v = 0; v < Q; v++) {
                uint16_t val = fmul(C[3], (uint16_t)v) ^ C[2];
                val = fmul(val, (uint16_t)v) ^ C[1];
                val = fmul(val, (uint16_t)v) ^ C[0];
                c += (val == 0);
            }
            CNT[ri] += c;
        }
        total += Q;
    }

    // Chart 3: (0, 0, 1, v)
    for (int ri = 0; ri < NREPS; ri++) {
        uint32_t rep = REPS[ri];
        uint16_t D[4] = {0, 0, 0, 0};
        for (int j = 0; j < 20; j++) if ((rep >> j) & 1u)
            if (MONO[j][0] == 0 && MONO[j][1] == 0)
                D[MONO[j][3]] ^= 1;
        long long c = 0;
        for (int v = 0; v < Q; v++) {
            uint16_t val = fmul(D[3], (uint16_t)v) ^ D[2];
            val = fmul(val, (uint16_t)v) ^ D[1];
            val = fmul(val, (uint16_t)v) ^ D[0];
            c += (val == 0);
        }
        CNT[ri] += c;
    }
    total += Q;

    // Chart 4: (0, 0, 0, 1)
    for (int ri = 0; ri < NREPS; ri++) {
        uint32_t rep = REPS[ri];
        uint16_t c4 = 0;
        for (int j = 0; j < 20; j++) if ((rep >> j) & 1u)
            if (MONO[j][0] == 0 && MONO[j][1] == 0 && MONO[j][2] == 0)
                c4 ^= 1;
        CNT[ri] += (c4 == 0);
    }
    total += 1;

    printf("TOTAL %lld\n", total);
    for (int ri = 0; ri < NREPS; ri++)
        printf("REP %u %lld\n", REPS[ri], CNT[ri]);
    return 0;
}
"""


def compile_engine(tmp):
    cpp = os.path.join(tmp, "engine.cpp")
    exe = os.path.join(tmp, "engine.exe")
    with open(cpp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(CPP_SOURCE)
    subprocess.run(["g++", "-O3", "-std=c++17", "-o", exe, cpp], check=True)
    return exe


def run_engine(exe, q, mul, reps, mono, tmp, tag, timeout=900):
    data = os.path.join(tmp, "data_%s.bin" % tag)
    arr = array("H", mul)
    if sys.byteorder != "little":
        arr.byteswap()
    with open(data, "wb") as fh:
        fh.write(struct.pack("<i", q))
        fh.write(bytes(v for e in mono for v in e))
        fh.write(arr.tobytes())
        fh.write(struct.pack("<i", len(reps)))
        fh.write(struct.pack("<%dI" % len(reps), *reps))
    t0 = time.time()
    proc = subprocess.run([exe, data], stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, timeout=timeout)
    secs = time.time() - t0
    if proc.returncode != 0:
        raise RuntimeError("engine failed (%s): %s" %
                           (proc.returncode, proc.stderr.decode()[-2000:]))
    counts = {}
    total = None
    for line in proc.stdout.decode().splitlines():
        p = line.split()
        if not p:
            continue
        if p[0] == "TOTAL":
            total = int(p[1])
        elif p[0] == "REP":
            counts[int(p[1])] = int(p[2])
    return counts, total, secs, proc.stderr.decode()


def py_direct_counts(k, F, reps, mono, pts):
    """Naive pure-Python point count, independent of the C++ Horner trick."""
    q = 1 << k
    mul = F["mul"]
    idx = [[j for j in range(20) if (rep >> j) & 1] for rep in reps]
    counts = [0] * len(reps)
    for (x0, x1, x2, x3) in pts:
        xs = (x0, x1, x2, x3)
        pw = []
        for x in xs:
            p = [1, 1, 1, 1]
            p[1] = x
            p[2] = mul[x * q + x]
            p[3] = mul[p[2] * q + x]
            pw.append(p)
        mv = [0] * 20
        for j, e in enumerate(mono):
            v = pw[0][e[0]]
            v = mul[v * q + pw[1][e[1]]]
            v = mul[v * q + pw[2][e[2]]]
            v = mul[v * q + pw[3][e[3]]]
            mv[j] = v
        for ri, ix in enumerate(idx):
            s = 0
            for j in ix:
                s ^= mv[j]
            if s == 0:
                counts[ri] += 1
    return counts


def pg3_points(q):
    pts = [(0, 0, 0, 1)]
    for c in range(q):
        pts.append((0, 0, 1, c))
    for b in range(q):
        for c in range(q):
            pts.append((0, 1, b, c))
    for a in range(q):
        for b in range(q):
            for c in range(q):
                pts.append((1, a, b, c))
    return pts


# ---------------------------------------------------------------------------
# 3. W(E6) helpers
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

    # ---- load inputs -------------------------------------------------------
    paths = {
        "f2_isomorphism_classes": os.path.join(OUT, "f2_isomorphism_classes.json"),
        "field_spectrum": os.path.join(OUT, "field_spectrum.json"),
        "class_power_map": os.path.join(OUT, "class_power_map.json"),
        "f8_isomorphism_classes": os.path.join(OUT, "f8_isomorphism_classes.json"),
        "f512_base_change_geometry": os.path.join(
            OUT, "f512_base_change_geometry.json"),
        "f2_smooth_forms": os.path.join(OUT, "f2_smooth_forms.txt"),
    }
    with open(paths["f2_isomorphism_classes"], encoding="utf-8") as fh:
        iso = json.load(fh)
    with open(paths["field_spectrum"], encoding="utf-8") as fh:
        fs = json.load(fh)
    with open(paths["class_power_map"], encoding="utf-8") as fh:
        pm = json.load(fh)
    with open(paths["f8_isomorphism_classes"], encoding="utf-8") as fh:
        f8 = json.load(fh)
    with open(paths["f512_base_change_geometry"], encoding="utf-8") as fh:
        geom = json.load(fh)
    pc = {r["short_label"]: r for r in fs["per_class"]}

    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    check("36_representatives", len(reps) == 36 and len(set(reps)) == 36)
    grows = {r["rep"]: r for r in geom["rows"]}
    check("input_geometry_rows_cover_reps",
          len(geom["rows"]) == 36 and sorted(grows) == reps)
    check("input_n_f2_orbits_36",
          iso.get("n_iso_classes") == 36 and geom.get("n_f2_orbits") == 36
          and geom.get("q_from") == 2 and geom.get("q_to") == 512)

    # agreed convention: bit i <-> rep_coefficients[i] <-> MONO[i]
    our_mono = [(a, b, c, d) for a in range(4) for b in range(4)
                for c in range(4) for d in range(4)
                if a + b + c + d == 3]
    check("mono_order_matches_census_mono",
          our_mono == [tuple(e) for e in census.MONO])
    check("rep_bits_match_rep_coefficients",
          all(sum(c << i for i, c in enumerate(o["rep_coefficients"])) == o["rep"]
              for o in iso["orbits"]))
    mono = our_mono

    smooth_path = paths["f2_smooth_forms"]
    form_label = {}
    if os.path.exists(smooth_path):
        with open(smooth_path, encoding="utf-8") as fh:
            for line in fh:
                a, b = line.split()
                form_label[int(a)] = b
    check("reps_are_smooth_forms_with_claimed_class",
          len(form_label) == 322560 and
          all(form_label.get(r) == cls_f2[r] for r in reps))

    # ---- own fields: GF(2^k), k=1..9; main field k=9 ------------------------
    tmp = tempfile.mkdtemp(prefix="f512_verify_")
    try:
        exe = compile_engine(tmp)
        compile_secs = time.time() - t_start  # rough; compile is early

        fields = {}
        for k in range(1, 10):
            fields[k] = build_gf(k)

        F512 = fields[9]
        check("own_GF512_modulus_irreducible",
              _is_irreducible(F512["mod"], 9) and F512["mod"] == 0x211
              and F512["mod_is_second"])
        check("own_GF512_modulus_differs_from_census_first_irreducible",
              F512["first_irred"] == 0x203 and F512["mod"] == 0x211 and
              F512["first_irred"] != F512["mod"])
        check("own_GF512_primitive_element_order_511",
              F512["gen"] is not None and F512["gen_order"] == 511,
              F512["gen"])
        check("own_GF512_mul_table_matches_polynomial_model",
              F512["raw_table_mismatches"] == 0,
              F512["raw_table_mismatches"])
        check("own_GF512_field_axioms",
              F512["commutative"] and F512["associative"] and
              F512["distributive"] and F512["inverses_ok"])
        check("own_GF512_x_to_512_is_identity",
              F512["frobenius_q_identity"])

        sub_counts, sub_expected, sub_closed, sub_sets = subfield_root_counts(F512)
        check("subfield_root_counts_2_to_gcd_d9",
              sub_counts == sub_expected, sub_counts)
        check("subfields_F2_F8_F512_only",
              [d for d in range(1, 10) if sub_counts[str(d)] == (1 << d)] ==
              [1, 3, 9])
        check("F8_and_F2_are_subfields_of_F512_closed",
              sub_closed["1"] and sub_closed["3"] and sub_closed["9"] and
              sub_sets[1] <= sub_sets[3] <= sub_sets[9])
        check("F4_F16_F32_F64_F128_F256_not_subfields_of_F512",
              all(sub_counts[str(d)] != (1 << d) for d in (2, 4, 5, 6, 7, 8))
              and len(sub_sets[6]) == 8)

        field_info = {
            "modulus_poly": F512["mod_poly"],
            "modulus_int": F512["mod"],
            "irreducible_by_rabin": True,
            "modulus_is_second_irreducible": True,
            "first_irreducible_degree9_int": F512["first_irred"],
            "first_irreducible_degree9_poly": _poly_str(F512["first_irred"], 9),
            "census_style_field_uses_first": True,
            "primitive_element": F512["gen"],
            "multiplicative_group_order": F512["gen_order"],
            "raw_polynomial_table_mismatches": F512["raw_table_mismatches"],
            "axioms": {"commutative": F512["commutative"],
                       "associative": F512["associative"],
                       "distributive": F512["distributive"],
                       "inverses_ok": F512["inverses_ok"]},
            "x_to_512_identity": F512["frobenius_q_identity"],
            "subfield_root_counts_2_to_d": sub_counts,
            "subfield_root_counts_expected": sub_expected,
            "subfield_root_counts_rule": "#{x in F512 : x^(2^d)=x} = 2^gcd(d,9)",
            "contained_prime_subfields": sorted(
                d for d in range(1, 10) if sub_counts[str(d)] == (1 << d)),
            "F8_subset_F512": len(sub_sets[3]) == 8 and
                              sub_sets[3] <= sub_sets[9] and sub_closed["3"],
            "F2_F8_F512_closed_under_add_mul": {
                d: sub_closed[str(d)] for d in (1, 3, 9)},
            "own_field_moduli": {
                str(k): {"q": 1 << k, "mod_int": fields[k]["mod"],
                         "mod_poly": fields[k]["mod_poly"],
                         "is_second_irreducible": fields[k]["mod_is_second"]}
                for k in range(1, 10)
            },
            "seconds": round(sum(fields[k]["seconds"] for k in fields), 2),
        }

        # ---- W(E6) enumeration and literal power recomputation ------------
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

        group_by_label = {lab: [] for lab in pc}
        elem_label = {}
        unknown = []
        for p in group:
            ct = cycle_type(p)
            key = (elem_order(ct), ct, oracle.trace(p))
            lab = key_to_label.get(key)
            if lab is None:
                unknown.append(str(key))
            else:
                group_by_label[lab].append(p)
                elem_label[p] = lab
        check("every_W_E6_element_has_a_field_spectrum_class", not unknown,
              unknown[:3])
        size_mismatch = {
            lab: [len(group_by_label[lab]), pc[lab]["size"]]
            for lab in pc
            if len(group_by_label[lab]) != pc[lab]["size"]
        }
        check("W_E6_key_class_sizes_equal_field_spectrum_sizes",
              not size_mismatch, size_mismatch)
        rep_p = {lab: group_by_label[lab][0] for lab in pc}
        labels = sorted(pc, key=lambda s: int(s[1:]))

        # g^k for every class, k = 1..9, literally by composing g k times
        actual = {lab: {} for lab in labels}
        trace_k = {lab: {} for lab in labels}
        perm9 = {}
        perm3 = {}
        for lab in labels:
            p = rep_p[lab]
            cur = ident
            for k in range(1, 10):
                cur = e6.compose(cur, p)
                actual[lab][k] = elem_label[cur]
                trace_k[lab][k] = oracle.trace(cur)
                if k == 3:
                    perm3[lab] = cur
                if k == 9:
                    perm9[lab] = cur

        # order of rep_p[lab] from field_spectrum vs cycle type
        check("class_orders_match_cycle_type_orders",
              all(pc[lab]["order"] == elem_order(cycle_type(rep_p[lab]))
                  for lab in labels))
        # actual g^k vs class_power_map for k = 1..6
        pow_mismatch = []
        for k in range(1, 7):
            for lab in labels:
                if actual[lab][k] != pm["power"][str(k)][lab]:
                    pow_mismatch.append([lab, k, actual[lab][k],
                                         pm["power"][str(k)][lab]])
        check("power_map_k1_to_6_matches_literal_gk_all_25",
              not pow_mismatch, pow_mismatch[:5])
        check("power1_identity_map",
              all(pm["power"]["1"][c] == c for c in labels))
        # g^3 and g^9 = (g^3)^3, as claimed
        g3_mismatch = [c for c in labels
                       if actual[c][3] != pm["power"]["3"][c]]
        check("g3_class_equals_power3_map_all_25", not g3_mismatch, g3_mismatch)
        cls9_from_power3 = {c: pm["power"]["3"][pm["power"]["3"][c]]
                            for c in labels}
        g9_mismatch = [c for c in labels
                       if actual[c][9] != cls9_from_power3[c]]
        check("g9_class_equals_power3_squared_all_25",
              not g9_mismatch,
              [[c, actual[c][9], cls9_from_power3[c]] for c in g9_mismatch])
        trace9_mismatch = [c for c in labels
                           if oracle.trace(perm9[c]) != pc[actual[c][9]]["trace"]]
        check("trace_of_literal_g9_equals_class_trace_all_25",
              not trace9_mismatch, trace9_mismatch)
        tracek_mismatch = [c for c in labels for k in range(1, 10)
                           if trace_k[c][k] != pc[actual[c][k]]["trace"]]
        check("trace_of_literal_gk_equals_class_trace_all_25_k1_to_9",
              not tracek_mismatch, tracek_mismatch[:5])
        order9_mismatch = [
            [c, elem_order(cycle_type(perm9[c])),
             pc[c]["order"] // gcd(pc[c]["order"], 9)]
            for c in labels
            if elem_order(cycle_type(perm9[c])) !=
            pc[c]["order"] // gcd(pc[c]["order"], 9)
        ]
        check("order_of_g9_equals_order_over_gcd_order_9",
              not order9_mismatch, order9_mismatch[:5])
        check("g9_is_identity_iff_order_divides_9",
              all((perm9[c] == ident) == (9 % pc[c]["order"] == 0)
                  for c in labels))
        check("identity_class_C1_is_unique_order1_class",
              pc["C1"]["order"] == 1 and
              [c for c in labels if pc[c]["order"] == 1] == ["C1"] and
              all(actual["C1"][k] == "C1" for k in range(1, 10)))
        # power maps are homomorphisms under composition
        check("p3_composed_with_itself_equals_actual_g9_map",
              all(pm["power"]["3"][pm["power"]["3"][c]] == actual[c][9]
                  for c in labels))

        # ---- F512 Frobenius partition on the 36 reps ----------------------
        t9map = {r: trace_k[cls_f2[r]][9] for r in reps}
        cls9map = {r: actual[cls_f2[r]][9] for r in reps}
        by_cls = defaultdict(list)
        for r in reps:
            by_cls[cls9map[r]].append(r)
        for k in by_cls:
            by_cls[k].sort()
        sizes = {k: len(v) for k, v in by_cls.items()}
        expected_sizes = {"C1": 4, "C2": 2, "C3": 4, "C4": 4, "C15": 2,
                          "C16": 4, "C17": 3, "C18": 2, "C19": 3, "C20": 6,
                          "C25": 2}
        check("f512_frobenius_partition_sizes", sizes == expected_sizes, sizes)
        check("f512_frobenius_n_is_11",
              len(by_cls) == 11 and
              geom["f512_frobenius_classes"]["n"] == 11)
        check("f512_frobenius_partition_matches_json_class_to_reps",
              {k: v for k, v in by_cls.items()} ==
              {k: list(v) for k, v in
               geom["f512_frobenius_classes"]["class_to_reps"].items()})
        check("f512_frobenius_sizes_match_json",
              sizes == geom["f512_frobenius_classes"]["sizes"])
        expected_reps = {"C1": [66912, 67195, 70193, 72226],
                         "C2": [66921, 68125],
                         "C3": [66913, 66920, 67194, 68121],
                         "C4": [67176, 68185, 68189, 70178],
                         "C15": [69936, 73248],
                         "C16": [66880, 67144, 68173, 69968],
                         "C17": [66881, 67145, 68169],
                         "C18": [66882, 67920],
                         "C19": [66891, 69969, 70179],
                         "C20": [66904, 67928, 68105, 68109, 70192, 78091],
                         "C25": [70162, 73250]}
        check("f512_frobenius_partition_equals_claimed_members",
              {k: v for k, v in by_cls.items()} == expected_reps)
        t9_by_class = {c: sorted(set(t9map[r] for r in rs))
                       for c, rs in by_cls.items()}
        check("t9_is_class_function_constant_in_each_f512_class",
              all(len(v) == 1 for v in t9_by_class.values()), t9_by_class)
        t9_by_class = {c: v[0] for c, v in t9_by_class.items()}
        check("rows_class_f512_equals_recomputed",
              all(grows[r]["class_f512"] == cls9map[r] for r in reps))
        check("rows_t9_equals_recomputed_trace_g9",
              all(grows[r]["t9"] == t9map[r] for r in reps))
        check("t9_values_match_json",
              sorted(set(t9map.values())) ==
              sorted(geom["summary"]["t9_values"]) ==
              [-1, 0, 1, 2, 3, 5, 7])

        # ---- point formula and histogram ----------------------------------
        point_mismatch = []
        for r in reps:
            exp_n = 512 * 512 + 1 + 512 * t9map[r]
            if grows[r]["n_points_f512"] != exp_n:
                point_mismatch.append(
                    [r, grows[r]["n_points_f512"], exp_n])
        check("rows_points_equal_512sq_plus_1_plus_512_t9",
              not point_mismatch, point_mismatch[:5])
        point_hist = dict(sorted(Counter(
            512 * 512 + 1 + 512 * t9map[r] for r in reps).items()))
        point_hist_json = {int(k): v for k, v in
                           geom["point_count_histogram"].items()}
        check("point_count_histogram_matches_json",
              point_hist == point_hist_json,
              {"recomputed": point_hist, "json": point_hist_json})
        check("point_histogram_expected",
              point_hist == {261633: 7, 262145: 2, 262657: 9, 263169: 2,
                             263681: 8, 264705: 4, 265729: 4})
        check("summary_min_max_points_match",
              geom["summary"]["min_points"] == min(point_hist) and
              geom["summary"]["max_points"] == max(point_hist))

        # ---- line counts: fixed points of g^9 on the 27 lines -------------
        line_direct = {}
        line_formula = {}
        line_hist = {}
        for r in reps:
            lab = cls_f2[r]
            fixed = sum(1 for i in range(27) if perm9[lab][i] == i)
            cc = Counter(cycle_type(rep_p[lab]))
            formula = cc.get(1, 0) + 3 * cc.get(3, 0) + 9 * cc.get(9, 0)
            line_direct[r] = fixed
            line_formula[r] = formula
        check("line_formula_c1_plus_3c3_plus_9c9_matches_fixed_g9_all_36",
              all(line_direct[r] == line_formula[r] for r in reps),
              [[r, line_direct[r], line_formula[r]] for r in reps
               if line_direct[r] != line_formula[r]][:5])
        check("line_counts_equal_json_all_36",
              all(grows[r]["n_lines_f512"] == line_direct[r] for r in reps),
              [[r, line_direct[r], grows[r]["n_lines_f512"]] for r in reps
               if grows[r]["n_lines_f512"] != line_direct[r]][:5])
        check("rows_line_formula_equals_reported",
              all(grows[r]["n_lines_f512"] == line_formula[r] for r in reps))
        all_class_ok = True
        for lab in labels:
            fixed = sum(1 for i in range(27) if perm9[lab][i] == i)
            cc = Counter(cycle_type(rep_p[lab]))
            if fixed != cc.get(1, 0) + 3 * cc.get(3, 0) + 9 * cc.get(9, 0):
                all_class_ok = False
        check("line_formula_holds_for_all_25_classes", all_class_ok)
        line_hist = dict(sorted(Counter(line_direct.values()).items()))
        line_hist_json = {int(k): v for k, v in
                          geom["line_count_histogram"].items()}
        check("line_count_histogram_matches_json",
              line_hist == line_hist_json,
              {"recomputed": line_hist, "json": line_hist_json})
        check("line_histogram_expected",
              line_hist == {0: 2, 1: 9, 2: 2, 3: 11, 5: 2, 7: 2, 15: 4,
                            27: 4})
        reps_27 = sorted(r for r in reps if line_direct[r] == 27)
        reps_C1 = sorted(r for r in reps if cls9map[r] == "C1")
        reps_id = sorted(r for r in reps if perm9[cls_f2[r]] == ident)
        check("27_fixed_lines_iff_F512_frobenius_trivial",
              reps_27 == reps_C1 == reps_id,
              {"27": reps_27, "C1": reps_C1, "identity": reps_id})
        check("27_line_orbits_match_json_summary",
              reps_27 == sorted(geom["summary"]["orbits_with_27_f512_lines"]))
        check("27_line_orbits_are_the_4_C1_orbits",
              reps_27 == [66912, 67195, 70193, 72226] and len(reps_27) == 4 and
              geom["summary"]["n_orbits_with_27_f512_lines"] == 4)
        check("27_line_orbits_are_C1_class_to_reps",
              reps_27 == sorted(geom["f512_frobenius_classes"]
                                ["class_to_reps"]["C1"]))

        # ---- direct counts at small q: formula machinery -------------------
        # t_k rep-level = trace(g^k); compare direct #X(F_{2^k}) to
        # (2^k)^2 + 1 + 2^k * trace(g^k) for all 36 reps, k=1..8.
        small_q = {}
        small_all_ok = True
        naive_reps_ok = True
        for k in range(1, 9):
            q = 1 << k
            F = fields[k]
            counts, total, secs, stderr = run_engine(
                exe, q, F["mul"], reps, mono, tmp, "q%d" % q)
            n_pg = q ** 3 + q ** 2 + q + 1
            mism = []
            tvals = {}
            for r in reps:
                t = trace_k[cls_f2[r]][k]
                tvals[r] = t
                exp_n = q * q + 1 + q * t
                if counts.get(r) != exp_n:
                    mism.append([r, counts.get(r), exp_n])
            small_all_ok = small_all_ok and not mism
            entry = {
                "q": q,
                "n_points_pg3": n_pg,
                "engine_total_points": total,
                "engine_seconds": round(secs, 2),
                "selftest_passed": "selftest ok" in stderr,
                "trace_values": sorted(set(tvals.values())),
                "mismatches": mism,
                "all_36_match_q2_plus_1_plus_q_trace_gk": not mism,
            }
            if k <= 4:
                pts = pg3_points(q)
                naive = py_direct_counts(k, F, reps, mono, pts)
                nm = [[r, naive[i], counts.get(r)] for i, r in enumerate(reps)
                      if naive[i] != counts.get(r)]
                entry["python_naive_equals_cpp_engine_all_36"] = not nm
                entry["python_naive_mismatches"] = nm[:5]
                naive_reps_ok = naive_reps_ok and not nm
            small_q[str(k)] = entry
            check("smallq_%d_engine_total_points" % k, total == n_pg,
                  [total, n_pg])
            check("smallq_%d_all_36_direct_equal_formula" % k, not mism,
                  mism[:5])
        check("small_q_direct_formula_machinery_all_k1_to_8", small_all_ok)
        check("python_naive_equals_cpp_engine_q2_4_8_16", naive_reps_ok)

        # ---- direct counts at q = 512 --------------------------------------
        if DIRECT_REPS_REQUEST is None:
            direct_reps = list(reps)
        else:
            direct_reps = [r for r in DIRECT_REPS_REQUEST if r in set(reps)]
        check("direct_512_reps_are_input_reps",
              len(direct_reps) == len(DIRECT_REPS_REQUEST or reps) and
              len(set(direct_reps)) == len(direct_reps))
        counts512, total512, secs512, stderr512 = run_engine(
            exe, 512, F512["mul"], direct_reps, mono, tmp, "q512", timeout=1200)
        n_pg512 = 512 ** 3 + 512 ** 2 + 512 + 1
        check("direct_512_engine_total_points", total512 == n_pg512,
              [total512, n_pg512])
        check("direct_512_engine_selftest_passed",
              "selftest ok" in stderr512)
        dir_mismatch = []
        for r in direct_reps:
            exp_n = 512 * 512 + 1 + 512 * t9map[r]
            if counts512.get(r) != exp_n:
                dir_mismatch.append([r, counts512.get(r), exp_n])
        check("direct_512_counts_equal_262145_plus_512_t9",
              not dir_mismatch, dir_mismatch[:5])
        check("direct_512_counts_equal_json_rows",
              all(counts512.get(r) == grows[r]["n_points_f512"]
                  for r in direct_reps))
        direct_covers_all_t9 = sorted(set(t9map[r] for r in direct_reps)) == \
            sorted(set(t9map.values()))
        direct_is_all = sorted(direct_reps) == reps
        direct_hist = None
        if direct_is_all:
            direct_hist = dict(sorted(Counter(counts512.values()).items()))
            check("direct_512_point_histogram_matches_json",
                  direct_hist == point_hist_json)
        direct_info = {
            "n_points_pg3_512": n_pg512,
            "formula": "#X(F512) = 512^2 + 1 + 512*t9 = 262145 + 512*t9",
            "engine_seconds": round(secs512, 2),
            "engine_total_points": total512,
            "engine_selftest_passed": "selftest ok" in stderr512,
            "n_reps_counted": len(direct_reps),
            "all_36_counted": direct_is_all,
            "reps": direct_reps,
            "counts_by_rep": {str(r): counts512[r] for r in direct_reps},
            "expected_by_formula": {str(r): 262145 + 512 * t9map[r]
                                    for r in direct_reps},
            "t9_by_direct_rep": {str(r): t9map[r] for r in direct_reps},
            "mismatches": dir_mismatch,
            "covers_all_distinct_t9_values": direct_covers_all_t9,
            "direct_point_histogram": (
                {str(k): v for k, v in direct_hist.items()}
                if direct_hist is not None else None),
        }

        # ---- bounds: F8 closure (30) and F512-Frobenius lower bound --------
        f8_classes = [sorted(c["members"]) for c in f8["f8_isomorphism_classes"]]
        flat8 = [r for g in f8_classes for r in g]
        check("f8_30_classes_partition_all_36_reps",
              len(f8_classes) == 30 and sorted(flat8) == reps and
              len(set(flat8)) == 36 and
              f8["n_f8_isomorphism_classes"] == 30 and
              f8["n_f2_orbits"] == 36)
        check("f8_class_sizes_3_2_2_2_2_and_25_singletons",
              sorted(len(g) for g in f8_classes) == [1] * 25 + [2, 2, 2, 2, 3],
              sorted(len(g) for g in f8_classes))
        isoms = f8["isomorphisms"]
        check("f8_isomorphisms_all_found_verified_homogeneous",
              len(isoms) == 6 and all(
                  e.get("found") is True and e.get("verified") is True and
                  e.get("homogeneous_bad") == 0 for e in isoms))
        check("f8_isomorphism_endpoints_are_reps",
              all(e["from"] in set(reps) and e["to"] in set(reps) and
                  e["from"] != e["to"] for e in isoms))

        parent = {r: r for r in reps}

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for e in isoms:
            a, b = find(e["from"]), find(e["to"])
            if a != b:
                parent[a] = b
        comps = defaultdict(list)
        for r in reps:
            comps[find(r)].append(r)
        comp_sets = sorted(sorted(v) for v in comps.values())
        check("f8_isomorphism_graph_closure_equals_reported_30_classes",
              comp_sets == sorted(f8_classes),
              {"components": comp_sets, "reported": sorted(f8_classes)})
        check("f8_isomorphism_graph_has_30_components",
              len(comp_sets) == 30)
        merged_check = sorted(sorted(g["members"]) for g in f8["merged_groups"])
        check("f8_merged_groups_equal_nontrivial_components",
              merged_check == sorted(g for g in f8_classes if len(g) > 1) and
              len(f8["merged_groups"]) == 5 and f8["n_singletons"] == 25 and
              f8["n_merged_groups"] == 5 and
              f8.get("missing_search_results") == [])
        check("f8_reported_checks_all_true",
              all(f8.get("checks", {}).values()))
        # consistency: F8-iso => same F8-Frobenius class (g^3), and
        # F512-iso => same F512-Frobenius class (g^9)
        f8_frob = {}
        for g in f8_classes:
            labs = {actual[cls_f2[r]][3] for r in g}
            if len(labs) != 1:
                f8_frob[str(g)] = sorted(labs)
        check("each_f8_class_lies_in_one_f8_frobenius_class",
              not f8_frob, f8_frob)
        f8_frob9 = {}
        for g in f8_classes:
            labs = {cls9map[r] for r in g}
            if len(labs) != 1:
                f8_frob9[str(g)] = sorted(labs)
        check("each_f8_class_lies_in_one_f512_frobenius_class",
              not f8_frob9, f8_frob9)
        f8_classes_per_frob9 = Counter(cls9map[g[0]] for g in f8_classes)
        check("f8_classes_split_each_frob9_class",
              all(f8_classes_per_frob9[c] <= sizes[c] for c in sizes))
        lower = len(by_cls)
        upper = len(f8_classes)
        check("bounds_11_le_N_F512_le_30",
              lower == 11 and upper == 30 and lower <= upper)
        check("bounds_in_json_match",
              geom["bounds_f512_classes"]["lower"] == lower and
              geom["bounds_f512_classes"]["upper"] == upper and
              geom["bounds_f512_classes"]["statement"] ==
              "11 <= N_F512 <= 30 (F512-Frobenius classes; F8-iso closure 30)")
        check("lower_bound_json_11",
              geom["summary"]["lower_bound_f512_classes"] == 11 and
              geom["summary"]["upper_bound_f512_classes"] == 30)

        bounds_info = {
            "lower_from_f512_frobenius_classes": lower,
            "upper_from_f8_isomorphism_classes": upper,
            "statement": "11 <= N_F512 <= 30",
            "logic": (
                "F8 = F_{2^3} is a subfield of F512 = F_{2^9} (3|9, checked "
                "in our own GF(512): roots of x^8=x number 8 and form a "
                "closed subfield).  Hence every F8-isomorphism is an "
                "F512-isomorphism, so F512-isomorphism classes are unions of "
                "F8-classes and their number is at most 30.  Conversely, two "
                "F512-isomorphic surfaces have conjugate F512-Frobenius "
                "elements in W(E6) (an F512-isomorphism intertwines "
                "Frobenius), so distinct W(E6) classes of g^9 force distinct "
                "F512-isomorphism classes: at least 11."),
            "f8_n_classes": len(f8_classes),
            "f8_class_sizes": sorted(len(g) for g in f8_classes),
            "f8_classes_per_f512_frob_class": dict(f8_classes_per_frob9),
            "f8_classes_are_refinements": (
                "Each F8-isomorphism class lies in one F8-Frobenius (g^3) "
                "class and in one F512-Frobenius (g^9) class (both checked), "
                "as F8-isomorphic surfaces must."),
            "f8_certificate_reliance": (
                "The 30-class F8 partition and its 6 isomorphisms are taken "
                "from output/f8_isomorphism_classes.json.  This verifier "
                "checks coverage/partition, that every recorded isomorphism "
                "is marked found & verified with homogeneous_bad=0, that its "
                "edges close to exactly the reported 30 components, and that "
                "the partition is compatible with both Frobenius partitions. "
                "It does not re-run the F8 isomorphism search or re-check "
                "the isomorphism matrices."),
        }

        # ---- assemble output ------------------------------------------------
        concerns = []
        if not all(geom.get("checks", {}).values()):
            concerns.append("f512 geometry file reports a failing check")
        concerns.append(
            "The 'checks' block of f512_base_change_geometry.py sets "
            "f512_points_equal_262145_plus_512_t9, eleven_f512_frobenius_classes "
            "and f8_closure_30_upper_bound to literal True (not computed), "
            "and it has no histogram checks; this verifier recomputed them.")
        concerns.append(
            "Upper bound 30 relies on the Round-16 F8 isomorphism certificate "
            "(not re-searched here); it is a valid but possibly loose bound.")
        concerns.append(
            "Lower bound 11 comes only from F512-Frobenius classes; "
            "N_F512 could be anywhere in [11,30].")

        output = {
            "claim": "Round-18 F_512 base change of the 36 F2 orbit base "
                     "changes (K2967)",
            "verifier": "verify_f512_geometry.py",
            "independence": {
                "own_field_modulus": field_info["modulus_poly"] + " (0x211)",
                "census_style_field_modulus": "x^9 + x + 1 (0x203, first "
                                              "irreducible)",
                "different_fields": True,
                "own_point_enumeration": (
                    "all points of PG(3,q) via charts [1:a:b:c], [0:1:b:c], "
                    "[0:0:1:c], [0:0:0:1], for q=2..256 and q=512, all 36 reps "
                    "at every q"),
                "own_cpp_engine": "embedded in this verifier; compiled in "
                                  "temp dir; Horner-in-last-variable, "
                                  "self-tested against direct monomial eval",
                "own_python_naive_counts_q2_4_8_16": True,
                "e6_group_enumerated": len(group),
                "literal_power_recomputation": (
                    "g^k for k=1..9 for all 25 classes composed elementwise "
                    "from e6 representatives; class_power_map only compared"),
                "mono_convention": "census.MONO (20 cubic monomials), "
                                   "rep bit i <-> MONO[i]",
                "f8_certificate": "input (not re-searched)",
            },
            "inputs_sha256": {os.path.basename(p): sha256(p)
                              for p in paths.values()},
            "field": field_info,
            "group_power_check": {
                "group_order": len(group),
                "class_key": "(order, cycle_type_27, trace | NS)",
                "n_classes": len(labels),
                "class_sizes_sum": sum(pc[l]["size"] for l in labels),
                "power1_to_6_vs_power_map_mismatches": pow_mismatch,
                "g3_vs_power3_mismatches": g3_mismatch,
                "g9_vs_power3_squared_mismatches": g9_mismatch,
                "trace_g9_mismatches": trace9_mismatch,
                "trace_gk_mismatches_k1_to_9": tracek_mismatch[:10],
                "order_g9_mismatches": order9_mismatch,
                "cls9_from_power3": cls9_from_power3,
                "actual_g9_class": {c: actual[c][9] for c in labels},
                "trace_g9_by_class": {c: trace_k[c][9] for c in labels},
                "g9_order_by_class": {
                    c: elem_order(cycle_type(perm9[c])) for c in labels},
                "identity_g9_classes": [c for c in labels if perm9[c] == ident],
            },
            "f512_frobenius_partition": {
                "n": len(by_cls),
                "sizes": {k: len(v) for k, v in
                          sorted(by_cls.items(), key=lambda kv: int(kv[0][1:]))},
                "class_to_reps": {
                    k: v for k, v in
                    sorted(by_cls.items(), key=lambda kv: int(kv[0][1:]))},
                "t9_by_class": {c: t9_by_class[c] for c in by_cls},
                "matches_json": (
                    {k: v for k, v in by_cls.items()} ==
                    {k: list(v) for k, v in
                     geom["f512_frobenius_classes"]["class_to_reps"].items()}),
            },
            "point_counts": {
                "histogram": {str(k): v for k, v in point_hist.items()},
                "histogram_json": {str(k): v for k, v in
                                   point_hist_json.items()},
                "t9_values": sorted(set(t9map.values())),
                "formula": "#X(F512) = 512^2 + 1 + 512*t9 = 262145 + 512*t9",
                "all_36_formula_verified": (
                    not point_mismatch and
                    all(grows[r]["t9"] == t9map[r] for r in reps)),
            },
            "line_counts": {
                "formula": "#F512-rational lines = fixed lines of g^9 = "
                           "c1 + 3*c3 + 9*c9 (divisors of 9)",
                "method": "direct fixed points of literal e6 g^9 on the 27 "
                          "lines; equals sum_{d|9} d*c_d of cycle_type_27",
                "counts_by_rep": {str(r): line_direct[r] for r in reps},
                "formula_by_rep": {str(r): line_formula[r] for r in reps},
                "histogram": {str(k): v for k, v in line_hist.items()},
                "histogram_json": {str(k): v for k, v in
                                   line_hist_json.items()},
                "27_line_orbits": reps_27,
                "27_line_orbits_are_C1": reps_27 == reps_C1,
                "all_36_verified": (
                    all(line_direct[r] == line_formula[r] for r in reps) and
                    all(grows[r]["n_lines_f512"] == line_direct[r]
                        for r in reps)),
            },
            "small_q_machinery": {
                "description": "Direct counts at all points of PG(3,2^k) for "
                               "k=1..8 and all 36 reps, compared with "
                               "#X(F_q)=q^2+1+q*trace(g^k); q=2,4,8,16 also "
                               "by a pure-Python evaluator.",
                "by_k": small_q,
                "all_match": small_all_ok,
                "python_naive_all_match": naive_reps_ok,
            },
            "direct_point_counts": direct_info,
            "bounds": bounds_info,
            "reported": {
                "f512_checks_all_true": all(geom.get("checks", {}).values()),
                "f512_checks": geom.get("checks", {}),
                "rows_checked": len(grows),
            },
            "checks": checks,
            "failures": failures,
            "concerns": concerns,
            "verdict": (
                "AGREEMENT: group-level F512-Frobenius partition, t9 traces, "
                "point/line formulas, histograms, 27-line orbits and the "
                "11 <= N_F512 <= 30 bounds all agree with "
                "output/f512_base_change_geometry.json"
                if not failures else "DISCREPANCIES: see failures"),
            "seconds": round(time.time() - t_start, 2),
        }

        with open(OUT_JSON, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(output, fh, indent=1, sort_keys=True)
            fh.write("\n")

        print("verdict:", output["verdict"])
        print("field: modulus=0x%X (first irred 0x%X), primitive=%s" %
              (F512["mod"], F512["first_irred"], F512["gen"]))
        print("subfield root counts:", sub_counts)
        print("group order:", len(group), "classes:", len(labels))
        print("frob partition sizes:", sizes)
        print("point histogram:", point_hist)
        print("line histogram:", line_hist)
        print("t9 values:", sorted(set(t9map.values())))
        print("27-line reps:", reps_27)
        print("small-q direct/formula: all_match=%s, python naive=%s" %
              (small_all_ok, naive_reps_ok))
        print("direct q=512: %d reps in %.1fs; total=%s; mismatches=%d" %
              (len(direct_reps), secs512, total512, len(dir_mismatch)))
        print("bounds: %d <= N_F512 <= %d" % (lower, upper))
        print("checks: %d passed, %d failed (total %d)" %
              (sum(1 for v in checks.values() if v), len(failures),
               len(checks)))
        for f_ in failures:
            print("FAILED:", f_["check"], f_["detail"])
        print("seconds: %.1f" % (time.time() - t_start))
        return 0 if not failures else 1
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
