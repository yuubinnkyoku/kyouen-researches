"""LD-s family symbolic sufficiency proof (Part S of K2309).

Theorem LD-s (claim).  For integers a > c >= 2, s >= 0, t >= 0 and
m = a + (s+1)c + 2s + 3t + 7, the walk grammar

    (0,0) (0,1)^a (1,1) (1,2)^c (2,2) (2,3)
    [(2,3)^(c-1) (2,2) (2,3)]^s  [(3,3) (3,4)]^t

carries the seed W(m) = [0,m-1] u [m+1,4m] to the 4-block state

    LD-s(a,c,s,t)(m) = {-(a+1)} u [-c,-c+s] u [s,s+t] u [4+s+t,4m]

by the census sym_apply step semantics, with every intermediate
state a sorted union of blocks with gap >= 1 (a legal census state).

Machine-checked here (X/S/B/E below, run twice byte-identical):
  X  run split coverage: s=0, s=1, and (s>=2, t=0), (s>=2, t>=1)
     reparametrized s := S+1 (S >= 1), t := T+1 (T >= 0); the two
     low-s runs reproduce the published LD s=0/s=1 proofs exactly.
  S  prefix P0..P5 (seed through the first block entry) proved in
     composite coordinates with P := s*c (affine: P = (S+1)c).
  B  block loop: the generic block transition
        E(v,h) = {-(a+1)},[-C,v-C],{v},[v+3,h],[h+2,4m]
        -> E(v+1, h-C-1)
     (extras (2,3)^(c-1) with the walker merging into B2 exactly at
     the last extra, close (2,2), final (2,3)) is verified once over
     the rectangle v in [0, V_HI], w in [0, W_HI] (w the cumulative
     decrement, h = H0 - w), which contains every on-curve entry
     (sigma, sigma*(C+1)); the RS rectangle pattern (K2304 kit):
     corner elimination by sign, on-curve corner for the exits.
     Boundary block at t=0 (J = h-v-C-5 = -1 exactly): the close
     leaves a singleton block 3, the final (2,3) drops BOTH blocks
     (y-x = 2 is legal; the census skips only y-x in {0,-2}) and
     the exit is the 4-block final form directly.
  E  rounds (t >= 1): generic q in [0,T-1] and the last q = T
     (block 3 collapses to a singleton, both (3,3)/(3,4) remainders
     drop), final form LD-s.
  Loop scaffolds (declared, standard arithmetic, not machine
  checked): (i) the block applications chain on-curve entries
  sigma = 0..m_s-1 with w = sigma*(C+1) <= W_HI at actual
  parameters (W_HI = (S-1)(C+1) resp. S*(C+1), exact at P=(S+1)c);
  (ii) the extras/rounds generic-step iteration.  Same epistemic
  level as the published LD/RS kits' generic-loop arguments.

Concrete spot: the symbolic final forms of all four runs are
evaluated on a box grid and six far points and compared against
byte-exact sym_apply replays of the published grammar.

Epistemic status: sufficiency of the grammar for the LD-s family
(states, not inc) is PROVED for all a > c >= 2, s >= 0, t >= 0.
The inc closed form is K2309's separate polynomial identity (Part
I, already proved).  11x11 empty board: UNKNOWN, untouched.
check.py/build.py: not run (no repo checkout in this environment;
fast-lane convention, disclosed).
"""
import json
import sys
from fractions import Fraction

sys.path.insert(0, ".")

LOG = []
FAILED = []


def ok(cond, msg):
    if not cond:
        FAILED.append(msg)
        raise AssertionError(msg)


def note(part, msg):
    LOG.append(f"{part}: {msg}")
    print(f"LDSS_SYMBOLIC [{part}] {msg}")


# ----------------------------------------------------------------------
# Affine core over (A, C, S, T, P, U, V, W):
#   a, c       domain a >= c+1, c >= 2
#   S, T       reparametrized s-1 / t-1 (run dependent)
#   P          composite s*c  (s >= 1 runs: P >= 2S+2)
#   U          loop index (bounded per loop, affine bounds)
#   V, W       block-loop rectangle vars (sigma, cumulative
#              decrement); per-run corners V_HI, W_HI; None -> the
#              var must not occur.
# Sequential exact minimization: U, V, W, A (at C+1), C (at 2),
# T (at 0), P (at 2S+2), S (at S_LO).  P before S (coupled bound).
# ----------------------------------------------------------------------

class Aff:
    __slots__ = ("A", "C", "S", "T", "P", "U", "V", "W", "K")

    def __init__(self, A=0, C=0, S=0, T=0, P=0, U=0, V=0, W=0,
                 K=0):
        (self.A, self.C, self.S, self.T, self.P, self.U, self.V,
         self.W, self.K) = (Fraction(A), Fraction(C), Fraction(S),
                            Fraction(T), Fraction(P), Fraction(U),
                            Fraction(V), Fraction(W), Fraction(K))

    def _o(self, o, sgn):
        o = aff(o)
        return Aff(self.A + sgn * o.A, self.C + sgn * o.C,
                   self.S + sgn * o.S, self.T + sgn * o.T,
                   self.P + sgn * o.P, self.U + sgn * o.U,
                   self.V + sgn * o.V, self.W + sgn * o.W,
                   self.K + sgn * o.K)

    def __add__(self, o):
        return self._o(o, 1)

    __radd__ = __add__

    def __sub__(self, o):
        return self._o(o, -1)

    def __rsub__(self, o):
        return aff(o) - self

    def __neg__(self):
        return Aff(-self.A, -self.C, -self.S, -self.T, -self.P,
                   -self.U, -self.V, -self.W, -self.K)

    def __mul__(self, k):
        k = Fraction(k)
        return Aff(k * self.A, k * self.C, k * self.S, k * self.T,
                   k * self.P, k * self.U, k * self.V, k * self.W,
                   k * self.K)

    __rmul__ = __mul__

    def __eq__(self, o):
        o = aff(o)
        return (self.A == o.A and self.C == o.C and self.S == o.S
                and self.T == o.T and self.P == o.P
                and self.U == o.U and self.V == o.V
                and self.W == o.W and self.K == o.K)

    def __hash__(self):
        return hash((self.A, self.C, self.S, self.T, self.P,
                     self.U, self.V, self.W, self.K))

    def __repr__(self):
        return (f"Aff({self.A}a+{self.C}c+{self.S}S+{self.T}T"
                f"+{self.P}P+{self.U}u+{self.V}v+{self.W}w"
                f"+{self.K})")


def aff(x):
    return x if isinstance(x, Aff) else Aff(K=x)


Cv = Aff(C=1)  # the variable c, for bound substitution


# Per-run environment (RS set_run pattern).
RUN_SUBST = {}      # var name -> Aff (u-free), applied everywhere
V_HI = None         # Aff or None
W_HI = None
S_LO = 0            # lower bound of S for this run


def prep(f):
    for name, val in RUN_SUBST.items():
        f = subst_one(f, name, val)
    return f


def subst_one(f, name, val):
    """Replace variable 'name' by the affine val (free of name)."""
    f, val = aff(f), aff(val)
    idx = {"A": 0, "C": 1, "S": 2, "T": 3, "P": 4, "U": 5,
           "V": 6, "W": 7}[name]
    ok(getattr(val, "ABCSTPUVW"[idx] if False else
               ["A", "C", "S", "T", "P", "U", "V", "W"][idx]) == 0,
       f"substitution expr for {name} must be {name}-free")
    out = [getattr(f, k) for k in
           ("A", "C", "S", "T", "P", "U", "V", "W")]
    cv = out[idx]
    out[idx] = Fraction(0)
    res = Aff(*out, K=f.K)
    if cv:
        # res + cv * val
        res = res + val * cv
    return res


def subst_u(f, expr):
    """Replace u by the affine expression expr (u-free)."""
    return subst_one(f, "U", aff(expr))


def shift_var(f, name, k):
    """Reparametrization f(x) -> f(x+k): the slot keeps its
    coefficient, the constant shifts (published t := T+1 trick;
    the new variable has domain >= 0)."""
    f = aff(f)
    idx = {"A": 0, "C": 1, "S": 2, "T": 3, "P": 4, "U": 5,
           "V": 6, "W": 7}[name]
    cv = [getattr(f, kk) for kk in
          ("A", "C", "S", "T", "P", "U", "V", "W")][idx]
    return Aff(A=f.A, C=f.C, S=f.S, T=f.T, P=f.P, U=f.U, V=f.V,
               W=f.W, K=f.K + cv * Fraction(k))


def shift_var_state(st, name, k):
    return [blk(shift_var(lo, name, k), shift_var(hi, name, k))
            for (lo, hi) in st]


def _min_sub(f, ulo, uhi):
    """Exact infimum of affine f on the run box, or None."""
    f = prep(aff(f))
    ulo, uhi = aff(ulo), aff(uhi)
    ok(ulo.U == 0 and uhi.U == 0, "u-bounds must be u-free")
    if f.U > 0:
        f = subst_u(f, ulo)
    elif f.U < 0:
        f = subst_u(f, uhi)
    # rectangle vars: corner by sign; None -> must not occur
    if f.V > 0:
        f = subst_one(f, "V", 0)
    elif f.V < 0:
        ok(V_HI is not None, f"negative V coeff, no V_HI: {f}")
        f = subst_one(f, "V", V_HI)
    if f.W > 0:
        f = subst_one(f, "W", 0)
    elif f.W < 0:
        ok(W_HI is not None, f"negative W coeff, no W_HI: {f}")
        f = subst_one(f, "W", W_HI)
    if f.A > 0:
        f = subst_one(f, "A", Cv + 1)      # a >= c+1
    elif f.A < 0:
        return None
    if f.C > 0:
        f = subst_one(f, "C", 2)          # c >= 2
    elif f.C < 0:
        return None
    if f.T > 0:
        f = subst_one(f, "T", 0)
    elif f.T < 0:
        return None
    if f.P > 0:
        f = subst_one(f, "P", 2 * Cv)      # P >= 2c (S >= 1)
    elif f.P < 0:
        return None
    if f.S > 0:
        f = subst_one(f, "S", S_LO)
    elif f.S < 0:
        return None
    ok(f.U == 0 and f.V == 0 and f.W == 0, f"leftover vars: {f}")
    return f.K


def prove_pos(f, ulo=0, uhi=None, what=""):
    uhi = ulo if uhi is None else uhi
    v = _min_sub(aff(f), ulo, uhi)
    ok(v is not None and v > 0,
       f"prove_pos FAILED {what}: {f} -> {v}")


def prove_nonneg(f, ulo=0, uhi=None, what=""):
    uhi = ulo if uhi is None else uhi
    v = _min_sub(aff(f), ulo, uhi)
    ok(v is not None and v >= 0,
       f"prove_nonneg FAILED {what}: {f} -> {v}")


def prove_eq(f, g, what=""):
    ok(prep(aff(f)) == prep(aff(g)),
       f"prove_eq FAILED {what}: {f} vs {g}")


# ----------------------------------------------------------------------
# Symbolic states and the step executor (published semantics).
# ----------------------------------------------------------------------

def blk(lo, hi):
    return (aff(lo), aff(hi))


def st_prep(st):
    return [(prep(lo), prep(hi)) for (lo, hi) in st]


def check_sorted(st, ulo, uhi, ctx):
    for (lo, hi) in st:
        prove_nonneg(hi - lo, ulo, uhi, f"{ctx} nonempty")
    for i in range(len(st) - 1):
        prove_nonneg(st[i + 1][0] - st[i][1] - 1, ulo, uhi,
                     f"{ctx} gap after block {i}")


def classify(p, lo, hi, ulo, uhi):
    p, lo, hi = aff(p), aff(lo), aff(hi)
    v = _min_sub(lo - 2 - p, ulo, uhi)
    if v is not None and v >= 0:
        return "below"
    v = _min_sub(p - hi - 2, ulo, uhi)
    if v is not None and v >= 0:
        return "above"
    if prep(p) == prep(lo) - 1:
        return "merge-lo"
    if prep(p) == prep(hi) + 1:
        return "merge-hi"
    return None


def step(st, i, j, ulo, uhi, ctx):
    """One symbolic sym_apply step (i, j), decisions proved.

    Semantics (published sym_apply): block i min x -> x-1, block j
    max y -> y+1; remainders [x+1,e_i] / [s_j,y-1]; empty
    remainders vanish; new singletons merge with adjacent blocks.
    Legality (census skip): y-x >= 1 and y+2-x >= 1, i.e. y-x
    not in {0, -2}.
    """
    st = list(st)
    x, e = st[i][0], st[i][1]
    y, s = st[j][1], st[j][0]
    prove_pos(y - x, ulo, uhi, f"{ctx} legality y-x>=1")
    prove_pos(y + 2 - x, ulo, uhi, f"{ctx} no add-add collision")
    out = []
    singles = []
    if i == j:
        if prep(e) == prep(x) + 1:
            rem = None
        else:
            prove_pos(e - x - 1, ulo, uhi, f"{ctx} rem nonempty")
            rem = [x + 1, e - 1]
        for k in range(len(st)):
            if k == i:
                out.append([x - 1, x - 1])
                singles.append((len(out) - 1, x - 1))
                if rem is not None:
                    out.append(rem)
                out.append([e + 1, e + 1])
                singles.append((len(out) - 1, e + 1))
            else:
                out.append([st[k][0], st[k][1]])
    else:
        if prep(e) == prep(x):
            rem_i = None
        else:
            prove_pos(e - x, ulo, uhi, f"{ctx} rem_i nonempty")
            rem_i = [x + 1, e]
        if prep(y) == prep(s):
            rem_j = None
        else:
            prove_pos(y - s, ulo, uhi, f"{ctx} rem_j nonempty")
            rem_j = [s, y - 1]
        for k in range(len(st)):
            if k == i:
                out.append([x - 1, x - 1])
                singles.append((len(out) - 1, x - 1))
                if rem_i is not None:
                    out.append(rem_i)
            elif k == j:
                if rem_j is not None:
                    out.append(rem_j)
                out.append([y + 1, y + 1])
                singles.append((len(out) - 1, y + 1))
            else:
                out.append([st[k][0], st[k][1]])
    for (slot, p) in singles:
        _place_single(out, slot, p, ulo, uhi, ctx)
    res = [blk(b[0], b[1]) for b in out if b is not None]
    check_sorted(res, ulo, uhi, ctx)
    return res


def _place_single(out, slot, p, ulo, uhi, ctx):
    rels = []
    for k in range(len(out)):
        if k == slot or out[k] is None:
            continue
        rels.append((k, classify(p, out[k][0], out[k][1],
                                 ulo, uhi)))
    merges = [(k, r) for (k, r) in rels
              if r in ("merge-lo", "merge-hi")]
    ok(len(merges) <= 1,
       f"{ctx}: new single {p} adjacent to {len(merges)} blocks")
    if merges:
        k, r = merges[0]
        b = out[k]
        if r == "merge-lo":
            out[k] = [b[0] - 1, b[1]]
        else:
            out[k] = [b[0], b[1] + 1]
        out[slot] = None
        return
    for (k, r) in rels:
        want = "above" if k < slot else "below"
        ok(r == want,
           f"{ctx}: new single {p} vs block {k}: {r}, want {want}")


def subst_var(st, which, expr):
    return [blk(subst_one(lo, which, expr),
                subst_one(hi, which, expr)) for (lo, hi) in st]


def subst_u_state(st, expr):
    return subst_var(st, "U", expr)


def prove_eq_state(x, y, what):
    xp, yp = st_prep(x), st_prep(y)
    ok(len(xp) == len(yp),
       f"{what}: block count {len(xp)} vs {len(yp)}")
    for k, (bx, by) in enumerate(zip(xp, yp)):
        prove_eq(bx[0], by[0], f"{what} block {k} lo")
        prove_eq(bx[1], by[1], f"{what} block {k} hi")


# ----------------------------------------------------------------------
# Grammar phases.  For s >= 1 runs: s := S+1, P := s*c, T-slot = t.
# ----------------------------------------------------------------------

A = Aff(A=1)
C = Aff(C=1)
S = Aff(S=1)
T = Aff(T=1)
P = Aff(P=1)
U = Aff(U=1)
V = Aff(V=1)
W = Aff(W=1)


def prefix(m):
    """P0..P5: seed to the first block entry E(0, H0)."""
    def S1(u):
        return [blk(-(u + 1), -(u + 1)), blk(1, m - 2 - u),
                blk(m - u, 4 * m)]

    Wm = [blk(0, m - 1), blk(m + 1, 4 * m)]
    check_sorted(Wm, 0, 0, "W entry")
    st = step(Wm, 0, 0, 0, 0, "P0 (0,0)")
    prove_eq_state(st, S1(aff(0)), "P0 form")

    st2 = step(S1(U), 0, 1, 0, A - 1, "P1 generic")
    prove_eq_state(st2, S1(U + 1), "P1 preserves form")
    st = S1(A)
    check_sorted(st, A, A, "P1 exit")

    st = step(st, 1, 1, A, A, "P2 (1,1)")
    S2 = [blk(-(A + 1), -(A + 1)), blk(0, 0),
          blk(2, m - 3 - A), blk(m - 1 - A, 4 * m)]
    prove_eq_state(st, S2, "P2 form")

    def S3(u):
        return [blk(-(A + 1), -(A + 1)), blk(-u, -u),
                blk(2, m - 3 - A - u),
                blk(m - 1 - A - u, 4 * m)]

    st2 = step(S3(U), 1, 2, 0, C - 1, "P3 generic")
    prove_eq_state(st2, S3(U + 1), "P3 preserves form")
    st = S3(C)
    check_sorted(st, C, C, "P3 exit")

    st = step(st, 2, 2, C, C, "P4 (2,2)")
    S4 = [blk(-(A + 1), -(A + 1)), blk(-C, -C), blk(1, 1),
          blk(3, m - 4 - A - C), blk(m - 2 - A - C, 4 * m)]
    prove_eq_state(st, S4, "P4 form")
    return S4


def do_p5(S4, tag):
    """P5 (2,3): S4 -> the first block entry E(0, H0).  Requires
    block 3 of S4 nonempty (t=0 at s=0 is the published special
    case, handled by the caller)."""
    st = step(S4, 2, 3, C, C, f"{tag} P5 (2,3)")
    H0 = run_m() - 5 - A - C
    S5 = [blk(-(A + 1), -(A + 1)), blk(-C, -C), blk(0, 0),
          blk(3, H0), blk(H0 + 2, 4 * run_m())]
    prove_eq_state(st, S5, f"{tag} P5 form (block entry E(0,H0))")
    return S5


def E_form(v, h):
    """Block entry state E(v, h)."""
    m = run_m()
    return [blk(-(A + 1), -(A + 1)), blk(-C, v - C), blk(v, v),
            blk(v + 3, h), blk(h + 2, 4 * m)]


def block_transition(tag):
    """One generic block: extras (2,3)^(c-1), close (2,2), final
    (2,3).  Entry E(V, H0-W) over the run rectangle; exit
    E(V+1, H0-W-C-1).  All decisions proved on the rectangle."""
    H0 = run_H0()
    h = H0 - W
    st = E_form(V, h)
    check_sorted(st, 0, 0, f"{tag} entry")

    # extras generic: u = 0..c-3
    def X(u):
        return [blk(-(A + 1), -(A + 1)), blk(-C, V - C),
                blk(V - u, V - u), blk(V + 3, h - u),
                blk(h - u + 2, 4 * run_m())]

    prove_eq_state(st, X(aff(0)), f"{tag} X entry")
    st2 = step(X(U), 2, 3, 0, C - 3, f"{tag} extras generic")
    prove_eq_state(st2, X(U + 1), f"{tag} extras preserves form")
    # extras last: u = c-2 -> walker merges into B2
    st = subst_u_state(X(C - 2), C - 2)
    st = step(st, 2, 3, C - 2, C - 2, f"{tag} extras last")
    M = [blk(-(A + 1), -(A + 1)), blk(-C, V - C + 1),
         blk(V + 3, h - C + 1), blk(h - C + 3, 4 * run_m())]
    prove_eq_state(st, M, f"{tag} M form (walker merged)")

    # close (2,2)
    st = step(st, 2, 2, C, C, f"{tag} close")
    C1 = [blk(-(A + 1), -(A + 1)), blk(-C, V - C + 1),
          blk(V + 2, V + 2), blk(V + 4, h - C),
          blk(h - C + 2, 4 * run_m())]
    prove_eq_state(st, C1, f"{tag} C1 form")

    # final (2,3)
    st = step(st, 2, 3, C, C, f"{tag} final")
    EXIT = E_form(V + 1, h - C - 1)
    prove_eq_state(st, EXIT, f"{tag} exit E(v+1, h-c-1)")
    return EXIT


# ----------------------------------------------------------------------
# Rounds (t >= 1), in run coordinates (s = S+1, t = T+1).
# ----------------------------------------------------------------------

def rounds(Hs, tag):
    """R(q) rounds from E(s, Hs); generic q in [0,T-1], last q=T.
    Returns the final 4-block state."""
    m = run_m()
    sm = S + 1

    def R(u):
        return [blk(-(A + 1), -(A + 1)), blk(-C, sm - C),
                blk(sm, sm + u), blk(sm + 3 + u, Hs - 2 * u),
                blk(Hs - 2 * u + 2, 4 * m)]

    st2 = step(R(U), 3, 3, 0, T - 1, f"{tag} R a generic")
    st2 = step(st2, 3, 4, 0, T - 1, f"{tag} R b generic")
    prove_eq_state(st2, R(U + 1), f"{tag} R preserves form")
    st = subst_u_state(R(T), T)
    st = step(st, 3, 3, T, T, f"{tag} R a last")
    st = step(st, 3, 4, T, T, f"{tag} R b last")
    FIN = [blk(-(A + 1), -(A + 1)), blk(-C, sm - C),
           blk(sm, sm + T + 1), blk(sm + T + 5, 4 * m)]
    prove_eq_state(st, FIN, f"{tag} final")
    return FIN


# ----------------------------------------------------------------------
# Run environment helpers.
# ----------------------------------------------------------------------

RUN_M = None
RUN_H0 = None


def set_run(subst, v_hi=None, w_hi=None, s_lo=0):
    global RUN_SUBST, V_HI, W_HI, S_LO, RUN_M, RUN_H0
    RUN_SUBST = subst
    V_HI = None if v_hi is None else aff(v_hi)
    W_HI = None if w_hi is None else aff(w_hi)
    S_LO = s_lo


def run_m():
    ok(RUN_M is not None, "run m not set")
    return RUN_M


def run_H0():
    ok(RUN_H0 is not None, "run H0 not set")
    return RUN_H0


# ----------------------------------------------------------------------
# The four runs.
# ----------------------------------------------------------------------

def run_s0():
    """s = 0: P := 0, S := 0; m = a+c+3t+7.  Published s=0 proof."""
    set_run({"S": 0, "P": 0})
    m = A + C + 3 * T + 7
    global RUN_M, RUN_H0
    RUN_M, RUN_H0 = m, m - 5 - A - C
    S4 = prefix(m)

    # t = 0: block 3 of S4 is the singleton {3}; P5 empties it,
    # the new point 4 merges into block 4 (published special case).
    S4t0 = subst_var(S4, "T", 0)
    st = step(S4t0, 2, 3, C, C, "s0 t=0 P5")
    FIN0 = [blk(-(A + 1), -(A + 1)), blk(-C, -C), blk(0, 0),
            blk(4, 4 * (A + C + 7))]
    prove_eq_state(st, FIN0, "s0 t=0 final")
    note("S", "s=0 t=0: prefix + P5 boundary -> LD-s(a,c,0,0)")

    # t >= 1: t := T+1 (substitute BEFORE P5)
    mm = A + C + 10 + 3 * T
    RUN_M = mm
    S4x = shift_var_state(S4, "T", 1)
    S5x = do_p5(S4x, "s0 t>=1")
    st = S5x

    def R(u):
        return [blk(-(A + 1), -(A + 1)), blk(-C, -C),
                blk(0, u), blk(3 + u, mm - 5 - A - C - 2 * u),
                blk(mm - 3 - A - C - 2 * u, 4 * mm)]

    prove_eq_state(st, R(aff(0)), "s0 t>=1 R entry")
    st2 = step(R(U), 3, 3, 0, T - 1, "s0 R a generic")
    st2 = step(st2, 3, 4, 0, T - 1, "s0 R b generic")
    prove_eq_state(st2, R(U + 1), "s0 R preserves form")
    st = subst_u_state(R(T), T)
    st = step(st, 3, 3, T, T, "s0 R a last")
    st = step(st, 3, 4, T, T, "s0 R b last")
    FIN = [blk(-(A + 1), -(A + 1)), blk(-C, -C), blk(0, T + 1),
           blk(5 + T, 4 * mm)]
    prove_eq_state(st, FIN, "s0 t>=1 final")
    note("S", "s=0 t>=1: rounds -> LD-s(a,c,0,t), t=T+1")


def run_s1():
    """s = 1: P := C, S := 0; m = a+2c+3t+9.  Published s=1 proof
    (the single block is the generic block at v=0, w=0)."""
    set_run({"S": 0, "P": C})
    m = A + 2 * C + 3 * T + 9
    global RUN_M, RUN_H0
    RUN_M, RUN_H0 = m, m - 5 - A - C
    S4 = prefix(m)
    S5 = do_p5(S4, "s1")
    H0 = m - 5 - A - C
    prove_eq_state(S5, E_form(aff(0), H0), "s1 block entry")

    # the single block, t uniform: extras + close + final (2,3)
    # gives E(1, H0-C-1); the t=0 boundary (J=-1) is the same step
    # sequence with the singleton drop, handled by the t split.
    H1 = H0 - C - 1

    # t = 0: J = H0-0-C-5 = -1 exactly (boundary block).
    # All forms in t=0 coordinates (T := 0).
    mt0 = A + 2 * C + 9
    H0t0 = C + 4
    S5t0 = subst_var(S5, "T", 0)
    st = S5t0
    prove_eq(H0t0 - C - 5, aff(-1), "s1 t=0 J=-1 exact")
    # extras generic + last
    def X(u):
        return [blk(-(A + 1), -(A + 1)), blk(-C, -C),
                blk(-u, -u), blk(3, H0t0 - u),
                blk(H0t0 - u + 2, 4 * mt0)]

    prove_eq_state(st, X(aff(0)), "s1 t=0 X entry")
    st2 = step(X(U), 2, 3, 0, C - 3, "s1 t=0 extras generic")
    prove_eq_state(st2, X(U + 1), "s1 t=0 extras preserves form")
    st = subst_u_state(X(C - 2), C - 2)
    st = step(st, 2, 3, C - 2, C - 2, "s1 t=0 extras last")
    M = [blk(-(A + 1), -(A + 1)), blk(-C, -C + 1),
         blk(3, H0t0 - C + 1), blk(H0t0 - C + 3, 4 * mt0)]
    prove_eq_state(st, M, "s1 t=0 M form")
    st = step(st, 2, 2, C, C, "s1 t=0 close")
    C1 = [blk(-(A + 1), -(A + 1)), blk(-C, -C + 1), blk(2, 2),
          blk(4, H0t0 - C), blk(H0t0 - C + 2, 4 * mt0)]
    prove_eq_state(st, C1, "s1 t=0 C1 form")
    st = step(st, 2, 3, C, C, "s1 t=0 final")
    FIN0 = [blk(-(A + 1), -(A + 1)), blk(-C, -C + 1), blk(1, 1),
            blk(5, 4 * (A + 2 * C + 9))]
    prove_eq_state(st, FIN0, "s1 t=0 final")
    note("S", "s=1 t=0: single boundary block -> LD-s(a,c,1,0)")

    # t >= 1: J = 3t-1 >= 2, generic block; then rounds
    mm = A + 2 * C + 12 + 3 * T
    RUN_M = mm
    S5x = shift_var_state(S5, "T", 1)
    H0x = mm - 5 - A - C
    st = S5x
    prove_nonneg(H0x - C - 5, C, C, "s1 t>=1 J>=0")
    def Xx(u):
        return [blk(-(A + 1), -(A + 1)), blk(-C, -C),
                blk(-u, -u), blk(3, H0x - u),
                blk(H0x - u + 2, 4 * mm)]

    prove_eq_state(st, Xx(aff(0)), "s1 t>=1 X entry")
    st2 = step(Xx(U), 2, 3, 0, C - 3, "s1 t>=1 extras generic")
    prove_eq_state(st2, Xx(U + 1), "s1 t>=1 extras preserves form")
    st = subst_u_state(Xx(C - 2), C - 2)
    st = step(st, 2, 3, C - 2, C - 2, "s1 t>=1 extras last")
    Mx = [blk(-(A + 1), -(A + 1)), blk(-C, -C + 1),
          blk(3, H0x - C + 1), blk(H0x - C + 3, 4 * mm)]
    prove_eq_state(st, Mx, "s1 t>=1 M form")
    st = step(st, 2, 2, C, C, "s1 t>=1 close")
    C1x = [blk(-(A + 1), -(A + 1)), blk(-C, -C + 1), blk(2, 2),
           blk(4, H0x - C), blk(H0x - C + 2, 4 * mm)]
    prove_eq_state(st, C1x, "s1 t>=1 C1 form")
    st = step(st, 2, 3, C, C, "s1 t>=1 final")
    S7 = [blk(-(A + 1), -(A + 1)), blk(-C, -C + 1), blk(1, 1),
          blk(4, H0x - C - 1), blk(H0x - C + 1, 4 * mm)]
    prove_eq_state(st, S7, "s1 t>=1 block exit E(1,H1)")

    # rounds with s = 1
    def R(u):
        return [blk(-(A + 1), -(A + 1)), blk(-C, -C + 1),
                blk(1, 1 + u), blk(4 + u, H0x - C - 1 - 2 * u),
                blk(H0x - C + 1 - 2 * u, 4 * mm)]

    prove_eq_state(S7, R(aff(0)), "s1 t>=1 R entry")
    st2 = step(R(U), 3, 3, 0, T - 1, "s1 R a generic")
    st2 = step(st2, 3, 4, 0, T - 1, "s1 R b generic")
    prove_eq_state(st2, R(U + 1), "s1 R preserves form")
    st = subst_u_state(R(T), T)
    st = step(st, 3, 3, T, T, "s1 R a last")
    st = step(st, 3, 4, T, T, "s1 R b last")
    FIN = [blk(-(A + 1), -(A + 1)), blk(-C, -C + 1),
           blk(1, T + 2), blk(6 + T, 4 * mm)]
    prove_eq_state(st, FIN, "s1 t>=1 final")
    note("S", "s=1 t>=1: generic block + rounds -> LD-s(a,c,1,t)")


def run_s2_t0():
    """s >= 2, t = 0: S >= 1, T := 0.  Generic blocks sigma =
    0..S-1 over the rectangle v in [0,S-1], w in [0,(S-1)(C+1)];
    boundary block at the on-curve corner (S, S(C+1))."""
    set_run({"T": 0}, v_hi=S - 1, w_hi=P - 2 * C + S - 1, s_lo=1)
    m = A + P + C + 2 * S + 9
    global RUN_M, RUN_H0
    RUN_M, RUN_H0 = m, m - 5 - A - C
    S4 = prefix(m)
    S5 = do_p5(S4, "s2t0")
    H0 = m - 5 - A - C
    prove_eq_state(S5, E_form(aff(0), H0), "s2t0 block entry 0")

    # rectangle sanity: J = H0 - w - v - C - 5 >= 0 on the rect
    prove_nonneg(H0 - W - V - C - 5, 0, 0,
                 "s2t0 rect J>=0 (worst corner C+1)")
    # generic block transition over the rectangle
    EXIT = block_transition("s2t0")
    prove_eq_state(EXIT, E_form(V + 1, H0 - W - C - 1),
                   "s2t0 generic exit form")

    # the boundary entry: on-curve corner (S, S*(C+1) = P-C+S)
    corner_v = S
    corner_w = P - C + S
    BENTRY = E_form(corner_v, H0 - corner_w)
    # J at the corner is exactly -1
    prove_eq(H0 - corner_w - corner_v - C - 5, aff(-1),
             "s2t0 boundary J=-1 exact")
    # exit of the last generic application == boundary entry
    LASTX = subst_var(EXIT, "V", S - 1)
    LASTX = subst_var(LASTX, "W", P - 2 * C + S - 1)
    prove_eq_state(LASTX, BENTRY,
                   "s2t0 corner exit == boundary entry")

    # boundary block: same sequence at the corner (V/W substituted)
    set_run({"T": 0, "V": S, "W": P - C + S}, s_lo=1)
    st = BENTRY
    check_sorted(st, 0, 0, "s2t0 boundary entry")
    def X(u):
        h = H0 - (P - C + S)
        return [blk(-(A + 1), -(A + 1)), blk(-C, S - C),
                blk(S - u, S - u), blk(S + 3, h - u),
                blk(h - u + 2, 4 * m)]

    prove_eq_state(st, X(aff(0)), "s2t0 boundary X entry")
    st2 = step(X(U), 2, 3, 0, C - 3, "s2t0 boundary extras generic")
    prove_eq_state(st2, X(U + 1), "s2t0 boundary extras form")
    st = subst_u_state(X(C - 2), C - 2)
    st = step(st, 2, 3, C - 2, C - 2, "s2t0 boundary extras last")
    h = H0 - (P - C + S)
    M = [blk(-(A + 1), -(A + 1)), blk(-C, S - C + 1),
         blk(S + 3, h - C + 1), blk(h - C + 3, 4 * m)]
    prove_eq_state(st, M, "s2t0 boundary M form")
    st = step(st, 2, 2, C, C, "s2t0 boundary close")
    C1 = [blk(-(A + 1), -(A + 1)), blk(-C, S - C + 1),
          blk(S + 2, S + 2), blk(S + 4, h - C),
          blk(h - C + 2, 4 * m)]
    prove_eq_state(st, C1, "s2t0 boundary C1 form")
    st = step(st, 2, 3, C, C, "s2t0 boundary final")
    FIN = [blk(-(A + 1), -(A + 1)), blk(-C, S + 1 - C),
           blk(S + 1, S + 1), blk(S + 5, 4 * m)]
    prove_eq_state(st, FIN, "s2t0 final (4-block)")
    note("B", "s>=2 t=0: S generic blocks (rectangle) + boundary "
         "block (J=-1) -> LD-s(a,c,s,0), s=S+1")


def run_s2_t1():
    """s >= 2, t >= 1: S >= 1, t := T+1.  All S+1 blocks generic
    over v in [0,S], w in [0,S(C+1)]; last block exit at the
    corner = rounds entry; rounds q = 0..T."""
    set_run({}, v_hi=S, w_hi=P - C + S, s_lo=1)
    m0 = A + P + C + 2 * S + 3 * T + 9
    global RUN_M, RUN_H0
    RUN_M, RUN_H0 = m0, m0 - 5 - A - C
    S4 = prefix(m0)
    # t := T+1 reparametrization (T-slot shift, T >= 0), BEFORE P5
    S4 = shift_var_state(S4, "T", 1)
    m = A + P + C + 2 * S + 3 * T + 12
    RUN_M, RUN_H0 = m, m - 5 - A - C
    S5 = do_p5(S4, "s2t1")
    H0 = m - 5 - A - C
    prove_eq_state(S5, E_form(aff(0), RUN_H0), "s2t1 block entry 0")

    # rectangle sanity: J >= 0 on the rect (worst corner 3T+2)
    prove_nonneg(RUN_H0 - W - V - C - 5, 0, 0,
                 "s2t1 rect J>=0 (worst corner 3T+2)")
    EXIT = block_transition("s2t1")
    prove_eq_state(EXIT, E_form(V + 1, RUN_H0 - W - C - 1),
                   "s2t1 generic exit form")

    # last block (sigma = S) exit at the on-curve corner
    # (S, S(C+1) = P-C+S) == rounds entry E(S+1, S+3T+6)
    LASTX = subst_var(EXIT, "V", S)
    LASTX = subst_var(LASTX, "W", P - C + S)
    Hs = S + 3 * T + 6
    prove_eq_state(LASTX, E_form(S + 1, Hs),
                   "s2t1 corner exit == rounds entry")

    # rounds
    rounds(Hs, "s2t1")
    note("E", "s>=2 t>=1: S+1 generic blocks (rectangle) + "
         "rounds -> LD-s(a,c,s,t), s=S+1, t=T+1")


# ----------------------------------------------------------------------
# Concrete spot: symbolic final forms vs byte-exact replays.
# ----------------------------------------------------------------------

def grammar(a, c, s, t):
    blk = [(2, 3)] * (c - 1) + [(2, 2), (2, 3)]
    return ([(0, 0)] + [(0, 1)] * a + [(1, 1)] + [(1, 2)] * c
            + [(2, 2), (2, 3)] + blk * s + [(3, 3), (3, 4)] * t)


def ldss_m(a, c, s, t):
    return a + (s + 1) * c + 2 * s + 3 * t + 7


def final_form(a, c, s, t):
    """The proved final form, evaluated at the domain point."""
    m = ldss_m(a, c, s, t)
    return ((-(a + 1), -(a + 1)), (-c, -c + s), (s, s + t),
            (4 + s + t, 4 * m))


def concrete_spot():
    from q20_extract import W_blocks, sym_apply
    pts = [(a, c, s, t) for s in range(0, 6) for c in range(2, 7)
           for t in range(0, 4) for a in range(c + 1, c + 5)]
    pts += [(50, 2, 0, 0), (30, 7, 3, 1), (20, 2, 6, 2),
            (100, 2, 0, 3), (12, 2, 10, 0), (9, 2, 3, 4)]
    for (a, c, s, t) in pts:
        m = ldss_m(a, c, s, t)
        st = W_blocks(m)
        for (i, j) in grammar(a, c, s, t):
            st = sym_apply(st, i, j)
            ok(st is not None,
               f"spot ({a},{c},{s},{t}): sym_apply None")
        want = final_form(a, c, s, t)
        ok(tuple(st) == want,
           f"spot ({a},{c},{s},{t}): {st} vs {want}")
    note("X", f"concrete spot: {len(pts)} replays byte-exact == "
         "the proved final forms (box s in [0,5] x c in [2,6] x "
         "t in [0,3] x a in [c+1,c+4] + 6 far points)")


def main():
    run_s0()
    run_s1()
    run_s2_t0()
    run_s2_t1()
    concrete_spot()
    out = {"log": LOG, "failed": FAILED}
    with open("ldss-symbolic-log.json", "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("LDSS_SYMBOLIC all runs proved, log written")


if __name__ == "__main__":
    main()
