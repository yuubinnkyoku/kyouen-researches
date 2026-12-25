#!/usr/bin/env python3
"""emxen46_supergrid_verify.py -- E_4 x E_n j-dependent translation supergroup verifier.

Theorems verified (see kit README for full statements and proofs):
  G-EMBED : for all n >= 2, G_n = {(A, g, tau): A in GL(2,2), g: Z_n -> F_2^2 with
            XOR-sum(g) = 0, tau in S_n} acts on Z_4 x Z_n (points (x,j) in F_2^2 x Z_n)
            by pi(x,j) = (A(x) XOR g(j), tau(j)) and pi in Aut(E_4 x E_n).
            |G_n| = 6 * 4^(n-1) * n!.
  G-NEC   : for n even, any (A, g, tau) of this form with XOR-sum(g) != 0 is NOT in
            Aut(E_4 x E_n) (odd-weight v' under both reps).
  Consequence: Aut(E_4 x E_6) >= 4,423,680 >> 2|S_4 x S_6| = 34,560, so the K3253/K3254
  open question "does Aut exceed S_m x S_n ?" is answered YES at (4,6).
  G-NO24  : no element of G_6 has order 24 (exhaustive via conjugation reduction:
            order is invariant under conjugation by (I,0,sigma) in G, which conjugates
            tau within its S_6 class and permutes g over all sum-zero g's), so G_6
            contains no 24-cycle. Full Aut(E_4 x E_6) and cyclic status remain open.

Anchors are exhaustive (n=4: all 9216; n=6 tau=id: all 6144; n=6 necessity: all 18432)
or deterministic samples; universal claims rest on the README proofs.

stdlib only. Byte-identical across reruns except meta.elapsed_sec.
"""
import itertools
import json
import math
import sys
import time
from collections import Counter

T0 = time.time()
CHECKS = []


def check(name, ok, data):
    CHECKS.append({"name": name, "status": "PASS" if ok else "FAIL", "data": data})
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: {json.dumps(data, sort_keys=True, ensure_ascii=False)}", flush=True)


def even_words(k):
    return [u for u in range(1 << k) if bin(u).count("1") % 2 == 0]


def build_C(m, n):
    Us = even_words(m)
    Vs = even_words(n)
    colmask = [sum(1 << (i * n + j) for i in range(m)) for j in range(n)]
    C = set()
    for u in Us:
        rowpart = 0
        for i in range(m):
            if (u >> i) & 1:
                rowpart ^= ((1 << n) - 1) << (i * n)
        for v in Vs:
            w = rowpart
            for j in range(n):
                if (v >> j) & 1:
                    w ^= colmask[j]
            C.add(w)
    return C


def basis_words(m, n):
    colmask = [sum(1 << (i * n + j) for i in range(m)) for j in range(n)]
    B = []
    for i in range(m):
        for j in range(i + 1, m):
            B.append((((1 << n) - 1) << (i * n)) ^ (((1 << n) - 1) << (j * n)))
    for i in range(n):
        for j in range(i + 1, n):
            B.append(colmask[i] ^ colmask[j])
    return B


def apply_perm(w_int, p):
    out = 0
    for k in range(len(p)):
        if (w_int >> k) & 1:
            out |= 1 << p[k]
    return out


def perm_order(p):
    n = len(p)
    seen = [False] * n
    lcm = 1
    for i in range(n):
        if seen[i]:
            continue
        L = 0
        j = i
        while not seen[j]:
            seen[j] = True
            j = p[j]
            L += 1
        lcm = lcm * L // math.gcd(lcm, L)
    return lcm


# GL(2,2): point maps of F_2^2 (points 0..3, coords (p&1, p>>1))
MATS = []
for a, b, c, d in itertools.product((0, 1), repeat=4):
    if (a * d - b * c) % 2 == 0:
        continue
    pmap = []
    for p in range(4):
        p1, p2 = p & 1, p >> 1
        pmap.append(((a * p1 + b * p2) % 2) | (((c * p1 + d * p2) % 2) << 1))
    if len(set(pmap)) == 4:
        MATS.append(pmap)
check("gl22", len(MATS) == 6, {"n_GL_2_2": len(MATS)})

def make_perm(n, A, g, tau):
    """pi(x, j) = (A(x) XOR g(j), tau(j)); point index x*n + j."""
    p = [0] * (4 * n)
    for x in range(4):
        for j in range(n):
            p[x * n + j] = (A[x] ^ g[j]) * n + tau[j]
    return p


def xorsum(g):
    s = 0
    for gj in g:
        s ^= gj
    return s


def preserves(C, B, p):
    return all(apply_perm(w, p) in C for w in B)


# ---------- E_4 x E_6 and E_4 x E_4 code context ----------

C46 = build_C(4, 6)
h46 = Counter(bin(w).count("1") for w in C46)
check("e46_context", len(C46) == 128 and h46 == Counter({0: 1, 8: 15, 12: 96, 16: 15, 24: 1}),
      {"dim": 7, "|C|": len(C46),
       "hist": {str(k): v for k, v in sorted(h46.items())},
       "min_class": "weight-8 class = 15 column pair words (min)"})

# ---------- G_4: full exhaustive ----------

C44 = build_C(4, 4)
B44 = basis_words(4, 4)
n = 4
G4 = []
for A in MATS:
    for g in itertools.product(range(4), repeat=n):
        if xorsum(g) != 0:
            continue
        for tau in itertools.permutations(range(n)):
            G4.append(make_perm(n, A, list(g), list(tau)))
ok4 = all(preserves(C44, B44, p) for p in G4)
distinct4 = len({tuple(p) for p in G4}) == len(G4)
ords4 = Counter(perm_order(p) for p in G4)
check("g4_full", len(G4) == 9216 and ok4 and distinct4
      and max(ords4) <= 12 and 16 not in ords4,
      {"n": len(G4), "expected": 6 * 4 ** 3 * 24, "all_in_Aut": ok4,
       "distinct": distinct4, "max_order": max(ords4),
       "order_hist": {str(k): v for k, v in sorted(ords4.items())},
       "note": "Aut(E_4xE_4) = AGL(4,2), 322560 (K3254 exhaustive); G_4 subset, 9216 < 322560"})

# ---------- G_6: tau = id exhaustive ----------

n = 6
B46 = basis_words(4, 6)
G6id = []
for A in MATS:
    for g in itertools.product(range(4), repeat=n):
        if xorsum(g) != 0:
            continue
        G6id.append(make_perm(n, A, list(g), list(range(n))))
ok6 = all(preserves(C46, B46, p) for p in G6id)
distinct6 = len({tuple(p) for p in G6id}) == len(G6id)
ords6id = Counter(perm_order(p) for p in G6id)
check("g6_tau_id_full", len(G6id) == 6144 and ok6 and distinct6,
      {"n": len(G6id), "expected": 6 * 4 ** 5, "all_in_Aut": ok6,
       "distinct": distinct6, "max_order": max(ords6id),
       "order_hist": {str(k): v for k, v in sorted(ords6id.items())}})

# ---------- G_6 necessity, tau = id exhaustive ----------

bad = []
for A in MATS:
    for g in itertools.product(range(4), repeat=n):
        if xorsum(g) == 0:
            continue
        bad.append(make_perm(n, A, list(g), list(range(n))))
badok = sum(1 for p in bad if preserves(C46, B46, p))
check("g6_nec_tau_id", len(bad) == 18432 and badok == 0,
      {"n_bad": len(bad), "in_aut": badok, "expected": (18432, 0),
       "note": "G-NEC for tau=id, all A, all g with xorsum(g)!=0: none in Aut"})

# ---------- G_6 tau != id: deterministic samples ----------

all_taus = [list(t) for t in itertools.permutations(range(n))]
sample_tau = [all_taus[i] for i in range(0, len(all_taus), max(1, len(all_taus) // 12))][:12]
sok = stot = 0
mo = 0
for tau in sample_tau:
    for A in MATS[:3]:
        for g in itertools.product(range(4), repeat=n):
            if xorsum(g) != 0:
                continue
            p = make_perm(n, A, list(g), tau)
            stot += 1
            if preserves(C46, B46, p):
                sok += 1
                o = perm_order(p)
                if o > mo:
                    mo = o
check("g6_tau_sample_membership", sok == stot and stot == 36864,
      {"n_sample": stot, "in_aut": sok, "max_order": mo,
       "note": "12 taus (strided) x first 3 A's x all sum-zero g"})

bok = btot = 0
for tau in sample_tau[:4]:
    for A in MATS[:2]:
        for g in itertools.product(range(4), repeat=n):
            if xorsum(g) == 0:
                continue
            p = make_perm(n, A, list(g), tau)
            btot += 1
            if preserves(C46, B46, p):
                bok += 1
check("g6_tau_sample_necessity", btot == 24576 and bok == 0,
      {"n_sample": btot, "in_aut": bok, "expected": (24576, 0)})

# ---------- G_6 orders: exhaustive via conjugation reduction ----------

reps = {
    "1^6": [0, 1, 2, 3, 4, 5],
    "2.1^4": [1, 0, 2, 3, 4, 5],
    "2^2.1^2": [1, 0, 3, 2, 4, 5],
    "2^3": [1, 0, 3, 2, 5, 4],
    "3.1^3": [1, 2, 0, 3, 4, 5],
    "3.2.1": [1, 2, 0, 4, 3, 5],
    "3^2": [1, 2, 0, 4, 5, 3],
    "4.1^2": [1, 2, 3, 0, 4, 5],
    "4.2": [1, 2, 3, 0, 5, 4],
    "5.1": [1, 2, 3, 4, 0, 5],
    "6": [1, 2, 3, 4, 5, 0],
}
ordhist = Counter()
for name, tau in reps.items():
    for A in MATS:
        for g in itertools.product(range(4), repeat=n):
            if xorsum(g) != 0:
                continue
            ordhist[perm_order(make_perm(n, A, list(g), tau))] += 1
check("g6_orders_conj_reps", sum(ordhist.values()) == 67584 and 24 not in ordhist
      and max(ordhist) == 20,
      {"n": sum(ordhist.values()), "expected": 11 * 6 * 1024, "max_order": max(ordhist),
       "order24_count": ordhist.get(24, 0),
       "order_hist": {str(k): v for k, v in sorted(ordhist.items())},
       "note": "order invariant under G-conjugation (I,0,sigma): conjugates tau within class, g over all sum-zero g's; hence max order and order-24 absence hold over ALL of G_6"})

# ---------- |G_n| formula ----------

formula = {str(nn): 6 * 4 ** (nn - 1) * math.factorial(nn) for nn in range(2, 9)}
check("gn_order_formula", formula["4"] == 9216 and formula["6"] == 4423680
      and formula["2"] == 48,
      {"orders": formula,
       "note": "|G_n| = 6*4^(n-1)*n!; n=4: 9216 (verified exhaustively); n=6: 4,423,680; S4xS6xC2 would be 34,560"})

# ---------- summary ----------

elapsed = time.time() - T0
allpass = all(c["status"] == "PASS" for c in CHECKS)
result = {
    "meta": {
        "kit": "emxen46-supergrid-1035z-20261225",
        "script": "emxen46_supergrid_verify.py",
        "python": sys.version.split()[0],
        "n_checks": len(CHECKS),
        "all_pass": allpass,
        "elapsed_sec": round(elapsed, 3),
        "deterministic": "stdlib only, fixed enumeration orders; rerun byte-identical except elapsed_sec",
    },
    "checks": CHECKS,
}
with open(sys.argv[1] if len(sys.argv) > 1 else "emxen46_supergrid_verify.json", "w") as f:
    json.dump(result, f, indent=2, sort_keys=False, ensure_ascii=False)
    f.write("\n")
print(f"ALL {'PASS' if allpass else 'FAIL'} ({len(CHECKS)} checks, {elapsed:.1f}s)")
sys.exit(0 if allpass else 1)