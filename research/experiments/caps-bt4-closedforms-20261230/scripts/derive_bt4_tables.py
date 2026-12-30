#!/usr/bin/env python3
"""K8166 generator: symbolic derivation of V_fam = d*Phi(4) - S_fam closed forms.

Exact Pascal down-conversion engine (no floating point, no guessing):
  - terms poly(t) * C(N - c, t + koff), integer polynomial coefficients;
  - normalize to a common base c via C(N-c, m) = C(N-c-1, m) + C(N-c-1, m-1)
    (universally valid with the convention C(n,k)=0 for k<0 or k>n);
  - output tables are verified against the engine on t=3..60, w=4..30.
The tables printed here for the catalog families are hardcoded in
verify_bt4_closedforms.py (TABLES) and re-verified there against Lemma V
and the raw engine (gates H4c).

Term representation: (c, koff, poly) means poly(t) * C(N - c, t + koff),
poly = ascending int coeffs in t. Pascal reductions (exact, universal with
the convention C(n,k)=0 for k<0 or k>n):
  down: C(N-c, m)   = C(N-c-1, m)   + C(N-c-1, m-1)      (c -> c+1)
  up:   C(N-c, m)   = C(N-c+1, m)   - C(N-c+1, m-1)      (c -> c-1)
Normalize everything to base c = 4  (i.e. C(N-4, t+koff)).
"""
from collections import defaultdict
from math import comb

def safe_comb(n, k):
    if k < 0 or n < 0 or k > n: return 0
    return comb(n, k)

# ---------- polynomial helpers (ascending coeff lists) ----------
def padd(a, b):
    n = max(len(a), len(b))
    r = [0]*n
    for i,x in enumerate(a): r[i] += x
    for i,x in enumerate(b): r[i] += x
    return tuple(r)
def pscale(a, c): return tuple(x*c for x in a)
def pneg(a): return tuple(-x for x in a)
def pmul(a, b):
    r = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j] += x*y
    return tuple(r)
# poly in t for (t - j)
def t_minus(j): return (-j, 1)

class Expr:
    """terms: dict {(c,koff): poly}, const: poly"""
    def __init__(self):
        self.terms = defaultdict(lambda: (0,))
        self.const = (0,)
    def add_term(self, c, koff, poly):
        key = (c, koff)
        self.terms[key] = padd(self.terms[key], poly)
    def add_const(self, poly):
        self.const = padd(self.const, poly)
    def scaled(self, lam):
        e = Expr()
        for (c,koff),poly in self.terms.items():
            e.terms[(c,koff)] = pscale(poly, lam)
        e.const = pscale(self.const, lam)
        return e
    def iadd(self, other):
        for (c,koff),poly in other.terms.items():
            self.terms[(c,koff)] = padd(self.terms[(c,koff)], poly)
        self.const = padd(self.const, other.const)
    def normalize(self, base=8):
        """Reduce all terms to base c = base via DOWN-conversion only:
        C(N-c, m) = C(N-c-1, m) + C(N-c-1, m-1)  (universally valid with
        the convention C(n,k)=0 for k<0 or k>n). Requires max c <= base."""
        mx = max((c for (c, koff) in self.terms), default=0)
        assert mx <= base, f"term base c={mx} deeper than target {base}"
        changed = True
        while changed:
            changed = False
            newterms = defaultdict(lambda: (0,))
            for (c,koff),poly in self.terms.items():
                if not any(poly):
                    changed = True
                    continue
                if c == base:
                    newterms[(c,koff)] = padd(newterms[(c,koff)], poly)
                else:
                    newterms[(c+1,koff)]   = padd(newterms[(c+1,koff)],   poly)
                    newterms[(c+1,koff-1)] = padd(newterms[(c+1,koff-1)], poly)
                    changed = True
            self.terms = newterms
        return self
    def eval_at(self, t, N):
        total = 0
        for (c,koff),poly in self.terms.items():
            pval = sum(coef * t**i for i,coef in enumerate(poly))
            total += pval * safe_comb(N - c, t + koff)
        total += sum(coef * t**i for i,coef in enumerate(self.const))
        return total
    def pretty(self):
        items = []
        for (c,koff),poly in sorted(self.terms.items()):
            if poly == (0,): continue
            items.append(f"[{fmt_poly(poly)}]*C(N-{c},t{koff:+d})")
        items.append(f"[{fmt_poly(self.const)}]")
        return " + ".join(items)

def fmt_poly(p):
    if not p: return "0"
    parts = []
    for i, c in enumerate(p):
        if c == 0: continue
        if i == 0: parts.append(str(c))
        elif i == 1: parts.append(f"{c}*t" if c != 1 else "t")
        else: parts.append(f"{c}*t^{i}" if c != 1 else f"t^{i}")
    return "(" + " + ".join(parts).replace("+ -", "- ") + ")" if parts else "0"

# ---------- engine (exact, for verification) ----------
def raw_S(profile, t):
    k = sum(profile)
    D = [r for r in profile if r <= t-1]
    h = sum(1 for r in profile if r == t)
    total = 0
    for r in D:
        total += 2*comb(k-r, t) + r*comb(k-r, t-1) - 2*h
    total += sum(D)
    return total

def N_of(t, w): return t*(w-1)
def Phi(d, t, w):
    N = N_of(t, w)
    return 2*comb(N-d+1, t) + (t-1)*comb(N-d+1, t-1) - 2*(w-d) + (t-1)

# ---------- symbolic S for a family given low rows' deficits ----------
def sym_S(deficits, w_sym="w"):
    """deficits: list of j values (low rows r = t - j). Returns symbolic
    raw_S with h = w - d expressed via N = t*(w-1):  w = N/t + 1.
    To keep integer polynomial arithmetic, we keep -2h = -2(w-d) as the
    *constant* term -2*w + 2d and substitute w symbolically later.
    Strategy: build S in terms of N, t, w (w only in constants), then
    convert: the final V_fam = d*Phi(4) - S must have all w-terms cancel
    (they do: both scale with w only linearly through -2h and -2(w-d))."""
    d = len(deficits)
    E = sum(deficits)
    # k = N + t - E ; k - r_i = N + t - E - (t - j_i) = N + j_i - E
    S = Expr()
    for j in deficits:
        s = j - E           # C(N + s, .)
        # 2*C(k-r, t) + (t-j)*C(k-r, t-1)
        S.add_term(-s, 0, (2,))       # c = -s  since base N - c = N + s
        S.add_term(-s, -1, t_minus(j))
        S.add_const((2*d,))          # -2h = -2w + 2d per low row; keep only +2d
    # sum(D) = d*t - E
    S.add_const((-E, d))
    return S, d, E

def build_V(deficits):
    """V = d*Phi(4) - S_fam, w-terms handled exactly:
    Phi(4) has -2(w-4); S has d * (-2)(w-d)... careful: -2h per low row, h=w-d,
    so S has d*(-2)(w-d) = -2dw + 2d^2. d*Phi(4) has d*(-2)(w-4) = -2dw + 8d.
    Difference: ( -2dw + 8d ) - ( -2dw + 2d^2 ) = 8d - 2d^2  (w cancels!)."""
    S, d, E = sym_S(deficits)
    N_expr_part = Expr()
    # d*Phi(4) = d*[2*C(N-3,t) + (t-1)*C(N-3,t-1)] + const
    N_expr_part.add_term(3, 0, (2*d,))
    N_expr_part.add_term(3, -1, (-d, d))     # (t-1) = -1 + t, scaled by d
    V = N_expr_part
    V.iadd(S.scaled(-1))
    V.add_const((8*d,))                        # +8d from -2d(w-4); -2dw parts cancel
    # sum(D) and per-row -2h constants: S included -2 per low row => -2d;
    # that -2d is part of S's -2h = -2(w-d) = -2w + 2d  =>  the +2d part.
    # We accounted -2d? Let us recheck: in sym_S we added const -2 per low row
    # (that's the +2d part of -2h) and the -2w part is handled by the
    # w-cancellation constant. Also d*Phi(4) has +d*(t-1) const: (t-1)*d.
    V.add_const((-d, d))                      # + d*(t-1)
    return V.normalize(max(8, max(deficits) if deficits else 0)), d

def engine_V_check(deficits, t, w):
    profile = tuple(t - j for j in deficits) + (t,) * (w - len(deficits))
    d = len(deficits)
    S = raw_S(profile, t)
    return d * Phi(4, t, w) - S

if __name__ == "__main__":
    # Catalog matching verify_bt4_closedforms.py TABLES (base N-8), plus champ4.
    families = {
        "L(4)":    [4, 1], "L(5)": [5, 1], "L(6)": [6, 1], "L(7)": [7, 1],
        "L(8)":    [8, 1], "(2,3)": [2, 3], "(2,4)": [2, 4], "(2,5)": [2, 5],
        "(3,3)":   [3, 3], "(1,1,3)": [1, 1, 3], "(1,2,3)": [1, 2, 3],
        "(1,1,4)": [1, 1, 4], "(1,1,1,2)": [1, 1, 1, 2],
        "champ4":  [1, 1, 1, 1],   # must give V = 0 (S = 4*Phi(4))
    }
    for name, defi in families.items():
        V, d = build_V(defi)
        # verify on grid
        ok = True
        for t in range(3, 61):
            for w in range(4, 31):
                if max(defi) > t: continue
                N = N_of(t, w)
                got = V.eval_at(t, N)
                exp = engine_V_check(defi, t, w)
                if got != exp:
                    print(f"MISMATCH {name} t={t} w={w}: sym={got} engine={exp}")
                    ok = False
                    break
            if not ok: break
        status = "OK " if ok else "FAIL"
        print(f"{status} {name}: V = {V.pretty()}")
