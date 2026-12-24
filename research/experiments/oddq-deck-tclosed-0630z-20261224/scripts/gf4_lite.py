"""Low-memory GF(q^4) for the odd-q norm model (0630z fastlane).

The original oddq_norm_model.GF4 keeps four full-length Python lists
(log, alog, frob1, frob2), each n = q^4 entries of boxed ints. At q = 47
(n = 4,879,681) that is ~660 MB just for the tables, which together with
the geometry structures exceeds the ~1.09 GB memcg limit and gets the
q=47/53 E_q extraction OOM-killed (0400z kit notes section 7: three
failed attempts, RSS ~1.03 GB).

GF4Lite subclasses the original GF4 and replaces the four tables by
array('i') (4 bytes/entry, values < 2^31 for all q <= 255), cutting the
steady table cost by ~8x. Two further changes:

  - frob1/frob2 are computed from the log/alog tables by index
    arithmetic (a^q = alog[(log a) * q mod (n-1)]) instead of _pow per
    element -- identical values, no temporary lists;
  - log/alog are built as lists (they must coexist during the
    generator walk), then converted to arrays and the lists freed, so
    the transient peak is one table pair, not four.

Everything else (irreducible polynomial search, generator, arithmetic
conventions, the _pow speed patch from oddq_census_q19.apply_patch) is
inherited unchanged. Equivalence is verified by scripts/check_gf4lite.py:
element-wise table equality against the original GF4 and full-pipeline
extraction equality at small q.

Usage from a driver script:

    import oddq_norm_model as ONM
    from gf4_lite import install_lite
    install_lite()          # ONM.GF4 = GF4Lite (before importing the
                            # census/extract modules, so their
                            # 'from oddq_norm_model import GF4' binds lite)
"""
import sys
from array import array

sys.path.insert(0, 'scripts')
from oddq_norm_model import GF4 as GF4Base


class GF4Lite(GF4Base):
    """GF4 with array-based tables (see module docstring)."""

    def __init__(self, q):
        assert q % 2 == 1 and q > 2
        self.q = q
        self.n = q ** 4
        assert self.n < 2 ** 31
        self.f = self._irreducible4()
        self.gen = self._generator()
        # log/alog walk (must coexist; lists transiently)
        n1 = self.n - 1
        log = [-1] * self.n
        alog = [0] * n1
        x = 1
        for i in range(n1):
            alog[i] = x
            log[x] = i
            x = self._mulraw(x, self.gen)
        assert x == 1
        self.log = array('i', log)
        self.alog = array('i', alog)
        del log, alog, x
        # frobenius tables by index arithmetic (values identical to
        # [self._pow(a, q)] / [self._pow(a, q*q)] but O(1) per element)
        q2 = q * q
        self.frob1 = array('i', (0 if a == 0 else
                                 self.alog[(self.log[a] * q) % n1]
                                 for a in range(self.n)))
        self.frob2 = array('i', (0 if a == 0 else
                                 self.alog[(self.log[a] * q2) % n1]
                                 for a in range(self.n)))


def install_lite():
    """Make oddq_norm_model.build() construct GF4Lite fields.

    Must run BEFORE importing modules that do
    'from oddq_norm_model import GF4' at import time (oddq_census_q19,
    cprime_data, ...), so their name binding picks up the lite class.
    """
    import oddq_norm_model as ONM
    ONM.GF4 = GF4Lite
    return GF4Lite
