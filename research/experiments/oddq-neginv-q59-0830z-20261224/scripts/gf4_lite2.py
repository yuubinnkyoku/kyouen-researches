"""GF4Lite2: log/alog built directly as array('i') (0830z fastlane).

GF4Lite (0630z kit) still constructs log/alog as Python lists during
the generator walk (the two tables must coexist), which costs
~(28+8) bytes per entry of transient memory: ~440 MB at q = 59
(n = 12,117,361) on top of the ~194 MB steady array tables, i.e. the
peak would sit ~250 MB above the q=53 peak (817 MB) and exceed the
~1.09 GB memcg limit before the geometry phase even starts.

GF4Lite2 preallocates BOTH tables as array('i') (4 bytes/entry) and
fills them in place during the walk, so the transient peak is
2*n*4 bytes (~97 MB at q=59) instead of the boxed-int lists.
Values are element-wise identical to GF4/GF4Lite:
  - log[0] stays -1 (never assigned; nonzero elements fill the rest),
  - alog[i] = gen^i, log[alog[i]] = i by construction,
  - frob1/frob2 by the same index arithmetic as GF4Lite.
Verified by check_q59prep.py (C1 table equality vs GF4Lite, C2
pipeline equality of the full extract at small q).

Usage from a driver (BEFORE importing cprime/census modules):

    from gf4_lite2 import install_lite2
    install_lite2()          # oddq_norm_model.GF4 = GF4Lite2
"""
import sys
from array import array

sys.path.insert(0, 'scripts')
from oddq_norm_model import GF4 as GF4Base


class GF4Lite2(GF4Base):
    """GF4 with array tables built without boxed-int transients."""

    def __init__(self, q):
        assert q % 2 == 1 and q > 2
        self.q = q
        self.n = q ** 4
        assert self.n < 2 ** 31
        self.f = self._irreducible4()
        self.gen = self._generator()
        n1 = self.n - 1
        # direct array construction: no intermediate Python lists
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
        # frobenius tables by index arithmetic (identical values to
        # GF4Lite / to [_pow(a, q)] / [_pow(a, q*q)])
        q2 = q * q
        self.frob1 = array('i', (0 if a == 0 else
                                 self.alog[(self.log[a] * q) % n1]
                                 for a in range(self.n)))
        self.frob2 = array('i', (0 if a == 0 else
                                 self.alog[(self.log[a] * q2) % n1]
                                 for a in range(self.n)))


def install_lite2():
    """Make oddq_norm_model.build() construct GF4Lite2 fields.

    Must run BEFORE importing modules that bind GF4 at import time
    (oddq_census_q19, cprime_data, ...).
    """
    import oddq_norm_model as ONM
    ONM.GF4 = GF4Lite2
    return GF4Lite2
