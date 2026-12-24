"""GF4Lite3: GF4Lite2 without the frob1/frob2 tables (1550z fastlane).

At q = 71 (n = 25,412,081) the four GF4Lite2 tables cost 4 * 4B * n =
407 MB; dropping the two frobenius tables saves 203 MB of steady state.
frob1/frob2 become lazy indexable objects computing

    frob1[a] = alog[(log[a] * q)     % (n-1)]
    frob2[a] = alog[(log[a] * q*q)  % (n-1)]

on demand - element-wise identical to the GF4Lite2 tables (verified
against the full tables at q = 7, 11, 13, 19 by verify_stack3.py V1).
The log/alog walk is byte-identical to GF4Lite2 (same code).
"""
import sys
from array import array

sys.path.insert(0, 'scripts')
from oddq_norm_model import GF4 as GF4Base
from gf4_lite2 import GF4Lite2


class LazyFrob:
    """Indexable lazy frobenius table: a -> a^(q^mult)."""
    __slots__ = ('F', 'mult', 'n1')

    def __init__(self, F, mult):
        self.F = F
        self.mult = mult
        self.n1 = F.n - 1

    def __getitem__(self, a):
        if a == 0:
            return 0
        F = self.F
        return F.alog[(F.log[a] * self.mult) % self.n1]


class GF4Lite3(GF4Lite2):
    """GF4Lite2 with lazy frobenius (no frob1/frob2 arrays)."""

    def __init__(self, q):
        assert q % 2 == 1 and q > 2
        self.q = q
        self.n = q ** 4
        assert self.n < 2 ** 31
        self.f = self._irreducible4()
        self.gen = self._generator()
        n1 = self.n - 1
        log = array('i', [-1]) * self.n     # log[0] remains -1
        alog = array('i', [0]) * n1
        x = 1
        mulraw = self._mulraw
        gen = self.gen
        for i in range(n1):
            alog[i] = x
            log[x] = i
            x = mulraw(x, gen)
        assert x == 1
        self.log = log
        self.alog = alog
        self.frob1 = LazyFrob(self, q)
        self.frob2 = LazyFrob(self, q * q)


def install_lite3():
    """Make oddq_norm_model.build() construct GF4Lite3 fields.

    Must run BEFORE importing modules that bind GF4 at import time.
    """
    import oddq_norm_model as ONM
    ONM.GF4 = GF4Lite3
    return GF4Lite3
