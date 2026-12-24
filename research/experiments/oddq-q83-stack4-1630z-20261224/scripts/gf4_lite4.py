"""GF4Lite4: GF4Lite3 + 26-bit packed log/alog + per-q singleton (1630z stack4).

At q = 83 (n = 47,458,321) the two GF4Lite3 tables cost 2 * 4B * n =
380 MB of steady state, and the 0400z pipeline constructs GF4(q) TWICE
(cprime_data.extract's F0 and oddq_norm_model.build's F), i.e. 760 MB
in fields alone, which OOMs the ~1040 MB memcg together with the fast3
geometry (~460 MB at q = 83). Two changes bring the UNCHANGED pipeline
under the limit:

  1. log/alog are packed at 26 bits per entry (3.25 B/entry) into a
     bytearray. Valid for q <= 89 (n - 1 < 2^26). The tables are built
     by the unchanged GF4Lite2/3 generator walk as array('i') and then
     packed in place; the unpacked arrays are freed right after, so
     the transient peak is 380 + 309 = 690 MB during conversion ONLY
     (before any geometry is built). Reads are element-wise identical
     (verified against GF4Lite3 by verify_stack4.py V1 at q = 7, 11,
     13, 19, full range). log[0] = -1 is stored as the 26-bit all-ones
     pattern and is never read back (every access path guards a == 0;
     audited in the 1630z session and re-audited by V1 here, which
     compares index 0 as the packed pattern against the lite3 -1 with
     an explicit exception).
  2. GF4Lite4 is a per-q singleton: GF4Lite4(q) returns the same
     instance on every call, so extract's F0 and build's F share one
     packed table set (saves a full second copy, ~309 MB packed).
     Class-level patches still work because GF4Lite4 remains a class
     (oddq_census_q19.apply_patch sets GF4._pow = _patch_pow on the
     class; both instances see it).

Usage from a driver (BEFORE importing cprime/census modules):

    from gf4_lite4 import install_lite4
    install_lite4()          # oddq_norm_model.GF4 = GF4Lite4 (singleton)
"""
import sys

sys.path.insert(0, 'scripts')
from gf4_lite3 import GF4Lite3

_MASK26 = (1 << 26) - 1


def _pack26(arr, count):
    """Pack `count` values (each in [0, 2^26), negatives wrap to the
    26-bit pattern of their two's-complement low bits) at 26 bits/entry
    into a fresh bytearray. Layout: entry i occupies bits [26i, 26i+26)
    of the little-endian bitstream."""
    nb = (count * 26 + 7) // 8
    buf = bytearray(nb + 8)          # +8 sentinel bytes for tail writes
    i = 0
    b = 0
    n4 = count - (count % 4)
    while i < n4:
        v0 = arr[i]; v1 = arr[i + 1]; v2 = arr[i + 2]; v3 = arr[i + 3]
        buf[b] = v0 & 0xFF
        buf[b + 1] = (v0 >> 8) & 0xFF
        buf[b + 2] = (v0 >> 16) & 0xFF
        buf[b + 3] = ((v0 >> 24) & 0x3) | ((v1 & 0x3F) << 2)
        buf[b + 4] = (v1 >> 6) & 0xFF
        buf[b + 5] = (v1 >> 14) & 0xFF
        buf[b + 6] = ((v1 >> 22) & 0x3) | ((v2 & 0xF) << 4)
        buf[b + 7] = (v2 >> 4) & 0xFF
        buf[b + 8] = (v2 >> 12) & 0xFF
        buf[b + 9] = ((v2 >> 20) & 0x3F) | ((v3 & 0x3) << 6)
        buf[b + 10] = (v3 >> 2) & 0xFF
        buf[b + 11] = (v3 >> 10) & 0xFF
        buf[b + 12] = (v3 >> 18) & 0xFF
        i += 4
        b += 13
    while i < count:
        v = arr[i] & _MASK26
        bit = i * 26
        off = bit >> 3
        sh = bit & 7
        w = (buf[off] | buf[off + 1] << 8 | buf[off + 2] << 16 |
             buf[off + 3] << 24 | buf[off + 4] << 32)
        w = (w & ((1 << sh) - 1)) | (v << sh)
        buf[off] = w & 0xFF
        buf[off + 1] = (w >> 8) & 0xFF
        buf[off + 2] = (w >> 16) & 0xFF
        buf[off + 3] = (w >> 24) & 0xFF
        buf[off + 4] = (w >> 32) & 0xFF
        i += 1
    return buf


class Packed26:
    """Read-only 26-bit packed table (values < 2^26)."""
    __slots__ = ('buf', 'count')

    def __init__(self, buf, count):
        self.buf = buf
        self.count = count

    def __getitem__(self, i):
        bit = i * 26
        off = bit >> 3
        buf = self.buf
        w = (buf[off] | buf[off + 1] << 8 | buf[off + 2] << 16 |
             buf[off + 3] << 24 | buf[off + 4] << 32)
        return (w >> (bit & 7)) & _MASK26

    def tolist(self):
        g = self.__getitem__
        return [g(i) for i in range(self.count)]


class GF4Lite4(GF4Lite3):
    """GF4Lite3 with 26-bit packed tables, per-q singleton."""
    _instances = {}

    def __new__(cls, q):
        inst = cls._instances.get(q)
        if inst is None:
            inst = super().__new__(cls)
            cls._instances[q] = inst
        return inst

    def __init__(self, q):
        if getattr(self, '_lite4_ready', False):
            return
        assert q % 2 == 1 and q > 2
        n = q ** 4
        assert n - 1 < 2 ** 26, "26-bit pack requires q <= 89"
        super().__init__(q)          # array('i') walk + LazyFrob (lite3)
        log = self.log
        alog = self.alog
        self.log = Packed26(_pack26(log, n), n)
        self.alog = Packed26(_pack26(alog, n - 1), n - 1)
        del log, alog                # free the unpacked tables
        self._lite4_ready = True

    @classmethod
    def reset(cls):
        """Drop the singleton cache (verify scripts / memory reuse)."""
        cls._instances.clear()


def install_lite4():
    """Make oddq_norm_model.build() construct GF4Lite4 singleton fields.

    Must run BEFORE importing modules that bind GF4 at import time
    (oddq_census_q19, cprime_data, ...).
    """
    import oddq_norm_model as ONM
    ONM.GF4 = GF4Lite4
    return GF4Lite4
