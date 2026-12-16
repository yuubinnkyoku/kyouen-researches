"""The arithmetic of the coverage law, kept separate from the geometry.

For a smooth cubic surface X in PG(3,q) whose 27 lines are all rational over
F_q, let m_P be the number of those lines through a point P of X and let
e = #{P : m_P = 3} be the number of Eckardt points.  A smooth cubic surface has
m_P <= 3, so the three moments of the multiplicity profile are

    sum_P m_P        = 27(q+1)      (each of the 27 lines contributes q+1 points)
    sum_P C(m_P,2)   = 135          (each of the 135 meeting pairs contributes 1)
    sum_P C(m_P,3)   = e            (an Eckardt point is exactly a triple)

and because C(m,k) = 0 for m < k those three equations are linear in the
profile counts.  With m_k = #{P : m_P = k},

    m_2 = 135 - 3e,   m_1 = 27q - 243 + 3e,   m_0 = #X - m_1 - m_2 - e.

Together with #X = q^2 + 7q + 1 (Lefschetz, under the same hypothesis) this
gives the uncovered count

    m_0 = q^2 - 20q + 109 - e = (q-10)^2 + 9 - e,

so the 27 lines cover X exactly when e = (q-10)^2 + 9.
"""

LINES = 27
PAIRS = 135
MAX_MULTIPLICITY = 3


def points(q):
    """#X(F_q) for a smooth cubic with all 27 lines rational."""
    return q * q + 7 * q + 1


def covered(q, e):
    """Points of X lying on at least one of the 27 lines."""
    return LINES * (q + 1) - PAIRS + e


def uncovered(q, e):
    return points(q) - covered(q, e)


def uncovered_closed(q, e):
    """The same count, written so that its dependence on e is visible."""
    return (q - 10) ** 2 + 9 - e


def required_e(q):
    """The Eckardt count a covering surface over F_q must have."""
    return (q - 10) ** 2 + 9


def profile(q, e):
    """The whole multiplicity profile, forced by (q, e)."""
    m2 = PAIRS - 3 * e
    m1 = LINES * (q + 1) - 2 * PAIRS + 3 * e
    m0 = points(q) - m1 - m2 - e
    return {0: m0, 1: m1, 2: m2, 3: e}


def eckardt_lower_bound(q):
    """e >= 9(9-q), from the ten lines that meet a fixed line.

    On a line L let a_L be the Eckardt points of L and b_L the points where
    exactly one other line of the surface meets L.  The ten lines that meet L do
    so in points of L, an Eckardt point accounting for two of them and a double
    point for one, so 2 a_L + b_L = 10.  Since a_L + b_L <= q+1, subtracting gives
    a_L >= 9-q, and summing over the 27 lines (each Eckardt point lies on three
    of them) gives e >= 9(9-q).
    """
    return max(0, 9 * (9 - q))


def sandwich(q):
    """The interval every 27-rational-line cubic surface over F_q must hit.

    Upper end: the 27 lines cannot cover more points than X has, so
    e <= (q-10)^2 + 9, and combinatorially e <= 45.  Lower end: 9(9-q).
    """
    lo = eckardt_lower_bound(q)
    hi = min(combinatorial_bound(), required_e(q))
    return lo, hi


def existence_window(limit=60):
    """Fields where the sandwich is not empty, i.e. where such a surface can be."""
    out = []
    for q in range(2, limit + 1):
        lo, hi = sandwich(q)
        if lo <= hi and is_prime_power(q):
            out.append(q)
    return out


def finite_covering_fields():
    """Fields inside the sandwich where coverage is not excluded by e <= 45."""
    out = []
    for q in range(2, 60):
        lo, hi = sandwich(q)
        if lo <= hi and required_e(q) <= combinatorial_bound() and is_prime_power(q):
            out.append(q)
    return out


def combinatorial_bound():
    """e <= 45, because each Eckardt point uses three of the 135 meeting pairs."""
    return PAIRS // 3


def char_zero_bound():
    """The classical bound in characteristic 0, 18, as a literature input.

    Dolgachev-Duncan Table 5 and Huybrechts 3.8 put the maximum at 18 outside
    characteristic 2; this module does not reprove it, it only uses it.
    """
    return 18


def is_prime_power(q):
    """Whether a field of order q exists.

    Every conclusion about which fields can be covered has to be filtered through
    this: q = 10 and q = 12 are not field sizes, so "coverage over F_10" is not a
    statement about anything.
    """
    if q < 2:
        return False
    for p in range(2, q + 1):
        if q % p:
            continue
        while q % p == 0:
            q //= p
        return q == 1 and _prime(p)
    return False


def _prime(p):
    if p < 2:
        return False
    d = 2
    while d * d <= p:
        if p % d == 0:
            return False
        d += 1
    return True


def covering_window(bound=None):
    """The fields where coverage is arithmetically possible at all.

    Coverage needs required_e(q) <= bound, i.e. (q-10)^2 <= bound - 9.
    """
    if bound is None:
        bound = combinatorial_bound()
    return [q for q in range(2, 40)
            if required_e(q) <= bound and is_prime_power(q)]


def attainable_required_e(bound=None):
    """q -> the Eckardt count that coverage over F_q would force (fields only)."""
    return {q: required_e(q) for q in covering_window(bound)}


# The set of Eckardt counts a smooth cubic surface can actually have.
# Reported as a literature input (Segre; collected in Brundu-Logar and in the
# del Pezzo literature): 5, 7, 8, 11..17 are absent.  Used only for the
# prediction table, and labelled as an input everywhere it appears.
ATTAINABLE_E_CHAR0 = (0, 1, 2, 3, 4, 6, 9, 10, 18)
# In characteristic 2 the classical bound 18 fails (K2522/K2524: the Fermat
# surface attains 45), so 45 has to be added to the attainable set there.
ATTAINABLE_E_CHAR2 = ATTAINABLE_E_CHAR0 + (45,)


def covering_fields_attainable(attainable=None):
    """Fields that admit a covering cubic surface, assuming an attainable set."""
    if attainable is None:
        attainable = ATTAINABLE_E_CHAR0
    return [(q, e) for q, e in sorted(attainable_required_e().items())
            if e in attainable]


def non_covering_fields_in_window(attainable=None):
    """Fields inside the window that no attainable Eckardt count reaches."""
    if attainable is None:
        attainable = ATTAINABLE_E_CHAR0
    return [q for q in covering_window() if required_e(q) not in attainable]
