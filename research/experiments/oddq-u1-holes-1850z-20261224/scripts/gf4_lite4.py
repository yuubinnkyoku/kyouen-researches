"""
stack4 field layer (1630z spec, rebuilt this session): GF4Lite4 =
GF4Lite3 with

(a) 26-bit packed log/alog tables (3.25 B/entry vs the 4 B/entry of
    array('i')); valid while n - 1 < 2^26, i.e. q <= 97
    (-71 MB at q = 83: 380 MB -> 308 MB steady);
(b) a per-q singleton cache: the 0400z pipeline constructs GF4(q)
    twice (cprime_data.extract's F0 and oddq_norm_model.build's F);
    the singleton returns the same instance, saving a full second
    table set (-380 MB at q = 83) and the second generator walk
    (-165 s).  This is the "GF4 singleton" patch of the 1630z
    minimal stack4 recipe.

Construction is two-pass so the packed writes stay out of the hot
generator walk:
  pass 1: the unchanged GF4Lite3 in-place walk into array('i');
  pass 2: bulk-pack alog (4 entries -> 13 bytes, sequential) and
          scan-pack log (sequential read, random packed write),
          then free both arrays.
Peak during construction = both arrays + one packed table
(534 MB at q = 83), steady state = 308 MB.

log[0] sentinel: Packed26 zero-initializes, so log[0] reads as 0,
not -1.  Audited (1630z and re-audited here): no code path reads
log[0] - mul/inv guard a == 0, LazyFrob guards a == 0, the census
_patch_pow guards a == 0, and the log0/alog0 helpers are unused
in the pipeline scripts.

Usage from a driver (BEFORE importing any pipeline module):

    from gf4_lite4 import install_lite4
    install_lite4()          # oddq_norm_model.GF4 = singleton class
"""
import sys
from array import array

sys.path.insert(0, 'scripts')
from oddq_norm_model import GF4 as GF4Base
from gf4_lite2 import GF4Lite2
from gf4_lite3 import LazyFrob

_MASK26 = (1 << 26) - 1


class Packed26:
    """26-bit packed table: 4 entries per 13 bytes of a bytearray.

    Entry i occupies bits [26 i, 26 i + 26) of the little-endian bit
    stream.  For i = 4 k + r (r = 0..3): byte offset 13 k + 3 r,
    in-word shift 2 r; a 5-byte read covers the entry (26 + 6 <= 40).
    """
    __slots__ = ('buf', 'size')

    def __init__(self, size):
        assert size >= 0
        self.size = size
        # ceil(26 * size / 8) + 8 slack bytes for the 5-byte reads
        self.buf = bytearray((size * 13 + 3) // 4 + 8)

    def __len__(self):
        return self.size

    def __getitem__(self, i):
        buf = self.buf
        off = (i >> 2) * 13 + (i & 3) * 3
        return (int.from_bytes(buf[off:off + 5], 'little')
                >> ((i & 3) * 2)) & _MASK26

    def __setitem__(self, i, v):
        buf = self.buf
        off = (i >> 2) * 13 + (i & 3) * 3
        sh = (i & 3) * 2
        w = int.from_bytes(buf[off:off + 5], 'little')
        w = (w & ~(_MASK26 << sh)) | ((v & _MASK26) << sh)
        buf[off:off + 5] = w.to_bytes(5, 'little')


class GF4Lite4(GF4Lite2):
    """GF4Lite2 with 26-bit packed tables (no frob tables, as lite3)."""

    def __init__(self, q):
        assert q % 2 == 1 and q > 2
        self.q = q
        self.n = q ** 4
        assert self.n < 2 ** 31
        assert self.n - 1 < 2 ** 26, "26-bit pack needs q <= 97"
        self.f = self._irreducible4()
        self.gen = self._generator()
        n1 = self.n - 1
        # ---- pass 1: unchanged lite3 walk into array('i') ----
        log = array('i', [-1]) * self.n
        alog = array('i', [0]) * n1
        x = 1
        mulraw = self._mulraw
        gen = self.gen
        for i in range(n1):
            alog[i] = x
            log[x] = i
            x = mulraw(x, gen)
        assert x == 1
        # ---- pass 2: pack, then free the arrays ----
        # alog: sequential, 4 entries -> one 13-byte word
        palog = Packed26(n1)
        buf = palog.buf
        for i in range(0, n1 - 3, 4):
            w = (alog[i] | (alog[i + 1] << 26) | (alog[i + 2] << 52)
                 | (alog[i + 3] << 78))
            off = (i >> 2) * 13
            buf[off:off + 13] = w.to_bytes(13, 'little')
        for i in range(n1 & ~3, n1):          # remainder (0..3)
            palog[i] = alog[i]
        del alog
        # log: sequential read, random packed write
        plog = Packed26(self.n)
        for xx in range(self.n):
            v = log[xx]
            if v >= 0:
                plog[xx] = v
        del log
        self.log = plog
        self.alog = palog
        self.frob1 = LazyFrob(self, q)
        self.frob2 = LazyFrob(self, q * q)


class GF4Singleton(GF4Lite4):
    """Per-q cached constructor (the pipeline builds GF4(q) twice)."""
    _cache = {}

    def __new__(cls, q):
        inst = cls._cache.get(q)
        if inst is None:
            inst = super().__new__(cls)
            inst.__dict__['_built'] = False
            cls._cache[q] = inst
        return inst

    def __init__(self, q):
        if self.__dict__.get('_built', False) and self.q == q:
            return
        super().__init__(q)
        self.__dict__['_built'] = True


def install_lite4():
    """Make oddq_norm_model.build() reuse one GF4Lite4 per q.

    Must run BEFORE importing modules that bind GF4 at import time
    (oddq_census_q19, cprime_data, ...).
    """
    import oddq_norm_model as ONM
    ONM.GF4 = GF4Singleton
    return GF4Singleton
