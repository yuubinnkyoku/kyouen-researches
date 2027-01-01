"""verify_shapewave.py - SHAPE-WAVE census verification kit (finite computation).

Observation SHAPE-WAVE (finite, complete computation k=17..60):
  Full near-row negative sets of d_k(0)|(a,v) for k in [17,60],
  rows a=k+1..k+14, v in [1,40] (exact integer arithmetic):

  (1) BANDWIDTH extension (extends the K8437 census, which probed
      v in {1,2} to k=45): w(k) = 3 (k=17), 4 [18,22], 5 [23,26],
      6 [27,31], 7 [32,35], 8 [36,39], 9 [40,44], 10 [45,48],
      11 [49,52], 12 [53,57], 13 [58,60].  New expansion points
      49, 53, 58 (intervals 4,4,5 continuing the ~4.5 law; full
      list 14,18,23,27,32,36,40,45,49,53,58).
  (2) SHAPE-WAVE (new): the {1,2} row shape propagates outward
      with a second wavefront behind the bandwidth wavefront.
      Widening points (row j gains v=2): row 2 at k=17, row 3 at
      k=24, row 4 at k=31, row 5 at k=38, row 6 at k=44, row 7 at
      k=51, row 8 at k=58 (intervals 7,7,6,7,6,7 ~ 6.7 = 1.5x
      the bandwidth interval).  A third wavefront: row 1 gains
      v=3 at k=31, row 2 at k=48 ({1,2,3} shape, interval 17).
      New band rows always ENTER with shape {1} (at expansion
      points 18,23,27,32,36,40,45,49,53,58).
  (3) k=17/k=18 cross-ties: the k=17 rows (a=18 {1,2},
      a=19 {1,2}, a=20 {1}, a=21 clean - the first k with TWO
      {1,2} rows) and the k=18 rows (a=19 {1,2}, a=20 {1,2},
      a=21 {1}, a=22 {1} - the first 4-row band) were derived
      here independently and agree with the K8455 T17-EXACT
      exception values and k=18 peek pins exactly (T17-EXACT
      was proved by the 1445z lane as K8455 while this census
      was being assembled; T18-EXACT remains open).
  (4) All v=0 values are exactly 0 (structural zeros, DK-ZEROS
      corroboration on 44x14 rows).

Scope: finite computation, NOT a universal claim. Offsets probed
1..14, v probed 1..40, k probed 17..60.

Gates (exact integer arithmetic, stdlib only, deterministic,
fail-closed):
  G1-ENGINE  engine sanity + k=16 cross-tie to the K8451
             published peek pins (independent re-derivation).
  G2-CENSUS  full negative-set table match k in [17,60] x
             off in [1,14] x v in [1,40] (complete recompute).
  G3-BAND    w(k) claims + contiguity + expansion points.
  G4-WAVE    {1,2}-wave widening points, {1,2,3} wavefront,
             entry shape {1} at expansion points.
  G5-PINS    exact pin values (expansion first-negatives,
             wave-widening pins, k=17 forecast pins, clean pins).

Usage:
  python3 verify_shapewave.py [output.json]
  python3 verify_shapewave.py --tamper NAME        (tamper test, exit 1)
"""
import sys, json, hashlib, time
from math import comb

TAMPER = None

def prodr(xs):
    r = 1
    for x in xs:
        r *= x
    return r

def NumL_a(a, t, v):
    N = t * (v + 1); tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    r = 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6
    if TAMPER == "engine" and t == 17:
        return r + 1
    return r

def diff(k, a, v):
    return sum((-1) ** (k - j) * comb(k, j) * NumL_a(a, j, v)
               for j in range(k + 1))

def negset(k, a, vmax):
    return [v for v in range(1, vmax + 1) if diff(k, a, v) < 0]

# expected table: EXPECTED[k][off] = negative v set (v in 1..40)
EXPECTED = {
    17: {1: [1, 2], 2: [1, 2], 3: [1], 4: [], 5: [], 6: [], 7: [], 8: [], 9: [], 10: [], 11: [], 12: [], 13: [], 14: []},
    18: {1: [1, 2], 2: [1, 2], 3: [1], 4: [1], 5: [], 6: [], 7: [], 8: [], 9: [], 10: [], 11: [], 12: [], 13: [], 14: []},
    19: {1: [1, 2], 2: [1, 2], 3: [1], 4: [1], 5: [], 6: [], 7: [], 8: [], 9: [], 10: [], 11: [], 12: [], 13: [], 14: []},
    20: {1: [1, 2], 2: [1, 2], 3: [1], 4: [1], 5: [], 6: [], 7: [], 8: [], 9: [], 10: [], 11: [], 12: [], 13: [], 14: []},
    21: {1: [1, 2], 2: [1, 2], 3: [1], 4: [1], 5: [], 6: [], 7: [], 8: [], 9: [], 10: [], 11: [], 12: [], 13: [], 14: []},
    22: {1: [1, 2], 2: [1, 2], 3: [1], 4: [1], 5: [], 6: [], 7: [], 8: [], 9: [], 10: [], 11: [], 12: [], 13: [], 14: []},
    23: {1: [1, 2], 2: [1, 2], 3: [1], 4: [1], 5: [1], 6: [], 7: [], 8: [], 9: [], 10: [], 11: [], 12: [], 13: [], 14: []},
    24: {1: [1, 2], 2: [1, 2], 3: [1, 2], 4: [1], 5: [1], 6: [], 7: [], 8: [], 9: [], 10: [], 11: [], 12: [], 13: [], 14: []},
    25: {1: [1, 2], 2: [1, 2], 3: [1, 2], 4: [1], 5: [1], 6: [], 7: [], 8: [], 9: [], 10: [], 11: [], 12: [], 13: [], 14: []},
    26: {1: [1, 2], 2: [1, 2], 3: [1, 2], 4: [1], 5: [1], 6: [], 7: [], 8: [], 9: [], 10: [], 11: [], 12: [], 13: [], 14: []},
    27: {1: [1, 2], 2: [1, 2], 3: [1, 2], 4: [1], 5: [1], 6: [1], 7: [], 8: [], 9: [], 10: [], 11: [], 12: [], 13: [], 14: []},
    28: {1: [1, 2], 2: [1, 2], 3: [1, 2], 4: [1], 5: [1], 6: [1], 7: [], 8: [], 9: [], 10: [], 11: [], 12: [], 13: [], 14: []},
    29: {1: [1, 2], 2: [1, 2], 3: [1, 2], 4: [1], 5: [1], 6: [1], 7: [], 8: [], 9: [], 10: [], 11: [], 12: [], 13: [], 14: []},
    30: {1: [1, 2], 2: [1, 2], 3: [1, 2], 4: [1], 5: [1], 6: [1], 7: [], 8: [], 9: [], 10: [], 11: [], 12: [], 13: [], 14: []},
    31: {1: [1, 2, 3], 2: [1, 2], 3: [1, 2], 4: [1, 2], 5: [1], 6: [1], 7: [], 8: [], 9: [], 10: [], 11: [], 12: [], 13: [], 14: []},
    32: {1: [1, 2, 3], 2: [1, 2], 3: [1, 2], 4: [1, 2], 5: [1], 6: [1], 7: [1], 8: [], 9: [], 10: [], 11: [], 12: [], 13: [], 14: []},
    33: {1: [1, 2, 3], 2: [1, 2], 3: [1, 2], 4: [1, 2], 5: [1], 6: [1], 7: [1], 8: [], 9: [], 10: [], 11: [], 12: [], 13: [], 14: []},
    34: {1: [1, 2, 3], 2: [1, 2], 3: [1, 2], 4: [1, 2], 5: [1], 6: [1], 7: [1], 8: [], 9: [], 10: [], 11: [], 12: [], 13: [], 14: []},
    35: {1: [1, 2, 3], 2: [1, 2], 3: [1, 2], 4: [1, 2], 5: [1], 6: [1], 7: [1], 8: [], 9: [], 10: [], 11: [], 12: [], 13: [], 14: []},
    36: {1: [1, 2, 3], 2: [1, 2], 3: [1, 2], 4: [1, 2], 5: [1], 6: [1], 7: [1], 8: [1], 9: [], 10: [], 11: [], 12: [], 13: [], 14: []},
    37: {1: [1, 2, 3], 2: [1, 2], 3: [1, 2], 4: [1, 2], 5: [1], 6: [1], 7: [1], 8: [1], 9: [], 10: [], 11: [], 12: [], 13: [], 14: []},
    38: {1: [1, 2, 3], 2: [1, 2], 3: [1, 2], 4: [1, 2], 5: [1, 2], 6: [1], 7: [1], 8: [1], 9: [], 10: [], 11: [], 12: [], 13: [], 14: []},
    39: {1: [1, 2, 3], 2: [1, 2], 3: [1, 2], 4: [1, 2], 5: [1, 2], 6: [1], 7: [1], 8: [1], 9: [], 10: [], 11: [], 12: [], 13: [], 14: []},
    40: {1: [1, 2, 3], 2: [1, 2], 3: [1, 2], 4: [1, 2], 5: [1, 2], 6: [1], 7: [1], 8: [1], 9: [1], 10: [], 11: [], 12: [], 13: [], 14: []},
    41: {1: [1, 2, 3], 2: [1, 2], 3: [1, 2], 4: [1, 2], 5: [1, 2], 6: [1], 7: [1], 8: [1], 9: [1], 10: [], 11: [], 12: [], 13: [], 14: []},
    42: {1: [1, 2, 3], 2: [1, 2], 3: [1, 2], 4: [1, 2], 5: [1, 2], 6: [1], 7: [1], 8: [1], 9: [1], 10: [], 11: [], 12: [], 13: [], 14: []},
    43: {1: [1, 2, 3], 2: [1, 2], 3: [1, 2], 4: [1, 2], 5: [1, 2], 6: [1], 7: [1], 8: [1], 9: [1], 10: [], 11: [], 12: [], 13: [], 14: []},
    44: {1: [1, 2, 3], 2: [1, 2], 3: [1, 2], 4: [1, 2], 5: [1, 2], 6: [1, 2], 7: [1], 8: [1], 9: [1], 10: [], 11: [], 12: [], 13: [], 14: []},
    45: {1: [1, 2, 3], 2: [1, 2], 3: [1, 2], 4: [1, 2], 5: [1, 2], 6: [1, 2], 7: [1], 8: [1], 9: [1], 10: [1], 11: [], 12: [], 13: [], 14: []},
    46: {1: [1, 2, 3], 2: [1, 2], 3: [1, 2], 4: [1, 2], 5: [1, 2], 6: [1, 2], 7: [1], 8: [1], 9: [1], 10: [1], 11: [], 12: [], 13: [], 14: []},
    47: {1: [1, 2, 3], 2: [1, 2], 3: [1, 2], 4: [1, 2], 5: [1, 2], 6: [1, 2], 7: [1], 8: [1], 9: [1], 10: [1], 11: [], 12: [], 13: [], 14: []},
    48: {1: [1, 2, 3], 2: [1, 2, 3], 3: [1, 2], 4: [1, 2], 5: [1, 2], 6: [1, 2], 7: [1], 8: [1], 9: [1], 10: [1], 11: [], 12: [], 13: [], 14: []},
    49: {1: [1, 2, 3], 2: [1, 2, 3], 3: [1, 2], 4: [1, 2], 5: [1, 2], 6: [1, 2], 7: [1], 8: [1], 9: [1], 10: [1], 11: [1], 12: [], 13: [], 14: []},
    50: {1: [1, 2, 3], 2: [1, 2, 3], 3: [1, 2], 4: [1, 2], 5: [1, 2], 6: [1, 2], 7: [1], 8: [1], 9: [1], 10: [1], 11: [1], 12: [], 13: [], 14: []},
    51: {1: [1, 2, 3], 2: [1, 2, 3], 3: [1, 2], 4: [1, 2], 5: [1, 2], 6: [1, 2], 7: [1, 2], 8: [1], 9: [1], 10: [1], 11: [1], 12: [], 13: [], 14: []},
    52: {1: [1, 2, 3], 2: [1, 2, 3], 3: [1, 2], 4: [1, 2], 5: [1, 2], 6: [1, 2], 7: [1, 2], 8: [1], 9: [1], 10: [1], 11: [1], 12: [], 13: [], 14: []},
    53: {1: [1, 2, 3], 2: [1, 2, 3], 3: [1, 2], 4: [1, 2], 5: [1, 2], 6: [1, 2], 7: [1, 2], 8: [1], 9: [1], 10: [1], 11: [1], 12: [1], 13: [], 14: []},
    54: {1: [1, 2, 3], 2: [1, 2, 3], 3: [1, 2], 4: [1, 2], 5: [1, 2], 6: [1, 2], 7: [1, 2], 8: [1], 9: [1], 10: [1], 11: [1], 12: [1], 13: [], 14: []},
    55: {1: [1, 2, 3], 2: [1, 2, 3], 3: [1, 2], 4: [1, 2], 5: [1, 2], 6: [1, 2], 7: [1, 2], 8: [1], 9: [1], 10: [1], 11: [1], 12: [1], 13: [], 14: []},
    56: {1: [1, 2, 3], 2: [1, 2, 3], 3: [1, 2], 4: [1, 2], 5: [1, 2], 6: [1, 2], 7: [1, 2], 8: [1], 9: [1], 10: [1], 11: [1], 12: [1], 13: [], 14: []},
    57: {1: [1, 2, 3], 2: [1, 2, 3], 3: [1, 2], 4: [1, 2], 5: [1, 2], 6: [1, 2], 7: [1, 2], 8: [1], 9: [1], 10: [1], 11: [1], 12: [1], 13: [], 14: []},
    58: {1: [1, 2, 3], 2: [1, 2, 3], 3: [1, 2], 4: [1, 2], 5: [1, 2], 6: [1, 2], 7: [1, 2], 8: [1, 2], 9: [1], 10: [1], 11: [1], 12: [1], 13: [1], 14: []},
    59: {1: [1, 2, 3], 2: [1, 2, 3], 3: [1, 2], 4: [1, 2], 5: [1, 2], 6: [1, 2], 7: [1, 2], 8: [1, 2], 9: [1], 10: [1], 11: [1], 12: [1], 13: [1], 14: []},
    60: {1: [1, 2, 3], 2: [1, 2, 3], 3: [1, 2], 4: [1, 2], 5: [1, 2], 6: [1, 2], 7: [1, 2], 8: [1, 2], 9: [1], 10: [1], 11: [1], 12: [1], 13: [1], 14: []},
}

# exact pins (independently re-derived; cross-tied to K8451 where applicable)
PINS = {
    # k=16 cross-tie (K8451 published k=16 peek)
    "d16(17,1)": -1534973196815106048000,
    "d16(17,2)": -528505508433545330688000,
    "d16(18,1)": -45120145698500640768000,
    "d16(18,2)": 4367947900774335381504000,
    "d16(19,1)": -591928583661016842240000,
    "d16(19,2)": 4756518259316099369533440000,
    "d16(20,1)": 11148676708836657070080000,
    "d16(20,2)": 580727335033772008396554240000,
    # k=17 rows (T17-EXACT forecast pins)
    "d17(18,1)": -67841902168418746368000,
    "d17(18,2)": -37210599001745649672192000,
    "d17(19,1)": -2348501308278665379840000,
    "d17(19,2)": -255190634416747329011712000,
    "d17(20,1)": -41800464857986089615360000,
    "d17(21,1)": 291907528030707127418880000,   # clean pin (a=k+4)
    # bandwidth expansion first-negatives (new rows enter with {1})
    "d18(22,1)": -3751170889395244766330880000,
    "d23(28,1)": -816174030675885199449135399095500800000,
    "d27(33,1)": -776798316398030860995546795275597119488000000000,
    "d32(39,1)": -972502056515653246872065560080533868972634565246976000000000,
    "d36(44,1)": -5705560851810009753429002533847969041696739346707188411269120000000000,
    "d40(49,1)": -38087751515148560056097818647434543273187509515750767633287019390566400000000000,
    "d45(55,1)": -561391439420332437484193064521931714107918381413740454320811558141194271803310080000000000000,
    "d49(60,1)": -16316528283857265459567959663356163705608683136340243378418293941078078136498335426711388160000000000000,
    "d53(65,1)": -419216894228863816360697884437107781119762448395107875785923076540604714160233704325719811510239232000000000000000,
    "d58(71,1)": -37085093608362563549464075299647767374484225355774924345004723705721456606683052083199685704416944543232908328960000000000000000,
    # {1,2,3} wavefront pins
    "d31(32,3)": -7097906435645478145134348130006027499102609080320000000,
    "d48(50,3)": -1409306474877283910409460643978309908693245548540465015701999995711392446803029828567040000000000,
    # {1,2}-wave widening pins (row j gains v=2)
    "d24(26,2)": -86142743190825071200112021526470983680000,
    "d38(42,2)": -439079566485688481865756406660790228192823934550102421771783241728000000000,
    "d44(50,2)": -19442487099804549888138434608921695992596237742230142571887694092560587139496017920000000000,
    "d51(58,2)": -122845233570111894815739412094403923980636650624771023258152055948593666042772125262931771890073600000000000000,
    "d58(66,2)": -1696189543809232731935944716637239932910792871088156918765559661386602498103732129380670178352454241197766839002726400000000000000,
}

# w(k) claims (contiguous band: rows 1..w all have negatives, row w+1 clean)
W_TABLE = {17: 3}
for k in range(18, 23): W_TABLE[k] = 4
for k in range(23, 27): W_TABLE[k] = 5
for k in range(27, 32): W_TABLE[k] = 6
for k in range(32, 36): W_TABLE[k] = 7
for k in range(36, 40): W_TABLE[k] = 8
for k in range(40, 45): W_TABLE[k] = 9
for k in range(45, 49): W_TABLE[k] = 10
for k in range(49, 53): W_TABLE[k] = 11
for k in range(53, 58): W_TABLE[k] = 12
for k in range(58, 61): W_TABLE[k] = 13
EXPANSIONS = [14, 18, 23, 27, 32, 36, 40, 45, 49, 53, 58]  # w increments here
# {1,2}-wave: row j has v=2 negative from WAVE12[j] on
WAVE12 = {2: 17, 3: 24, 4: 31, 5: 38, 6: 44, 7: 51, 8: 58}
# {1,2,3}-wave: row j has v=3 negative from WAVE123[j] on
WAVE123 = {1: 31, 2: 48}

class Gate:
    def __init__(self, name):
        self.name = name; self.checks = 0; self.errors = []
    def check(self, cond, label):
        self.checks += 1
        if not cond:
            self.errors.append(label)

def main():
    global TAMPER
    args = sys.argv[1:]
    outpath = "shapewave_verification.json"
    if "--tamper" in args:
        i = args.index("--tamper"); TAMPER = args[i + 1]; args = args[:i] + args[i + 2:]
    if args:
        outpath = args[0]
    t0 = time.time()
    gates = []

    # ============ G1-ENGINE ============
    g = Gate("G1-ENGINE")
    # engine sanity: d_k(k+1,0) == 0 structural for a few k
    for k in (16, 17, 30, 45, 60):
        g.check(diff(k, k + 1, 0) == 0, "structural zero k=%d" % k)
    # k=16 cross-tie to K8451 published pins
    for key, val in PINS.items():
        if key.startswith("d16("):
            a = int(key.split("(")[1].split(",")[0])
            v = int(key.split(",")[1].rstrip(")"))
            g.check(diff(16, a, v) == val, "xtie " + key)
    gates.append(g)

    # ============ G2-CENSUS ============
    g = Gate("G2-CENSUS")
    for k in range(17, 61):
        for off in range(1, 15):
            a = k + off
            got = negset(k, a, 40)
            exp = list(EXPECTED[k][off])
            if TAMPER == "census" and k == 31 and off == 1:
                exp = [1, 2]
            g.check(got == exp, "census k=%d off=%d got=%s exp=%s" % (k, off, got, exp))
            g.check(diff(k, a, 0) == 0, "v0 k=%d off=%d" % (k, off))
    gates.append(g)

    # ============ G3-BAND ============
    g = Gate("G3-BAND")
    for k in range(17, 61):
        w = W_TABLE[k]
        if TAMPER == "wtable" and k == 49:
            w = 10
        # rows 1..w all negative, row w+1 clean (within off<=14, v<=40)
        for off in range(1, w + 1):
            g.check(EXPECTED[k][off], "band nonempty k=%d off=%d" % (k, off))
        if w + 1 <= 14:
            g.check(not EXPECTED[k][w + 1], "band edge clean k=%d" % k)
        # w is exactly the contiguous prefix length
        ww = 0
        for off in range(1, 15):
            if EXPECTED[k][off]:
                ww = off
        g.check(ww == W_TABLE[k], "w exact k=%d" % k)
    # expansion points: w jumps at k in EXPANSIONS (new rows enter with {1})
    for i, kp in enumerate(EXPANSIONS):
        if kp < 18 or kp > 60:
            continue
        prev = W_TABLE[kp - 1]; cur = W_TABLE[kp]
        g.check(cur == prev + 1, "expansion step k=%d" % kp)
        g.check(EXPECTED[kp][cur] == [1], "entry shape {1} k=%d" % kp)
    # non-expansion: w constant between expansions
    for k in range(18, 61):
        if k not in EXPANSIONS:
            g.check(W_TABLE[k] == W_TABLE[k - 1], "w flat k=%d" % k)
    gates.append(g)

    # ============ G4-WAVE ============
    g = Gate("G4-WAVE")
    for j, kj in WAVE12.items():
        if TAMPER == "wave" and j == 3:
            kj = 25
        # before kj: row j has no v=2 negative; from kj on: it does
        for k in range(17, 61):
            if k < kj:
                g.check(2 not in EXPECTED[k][j], "wave12 pre k=%d j=%d" % (k, j))
            else:
                if k + j <= 60 + j:  # row within probed offsets
                    g.check(2 in EXPECTED[k][j], "wave12 post k=%d j=%d" % (k, j))
    for j, kj in WAVE123.items():
        for k in range(17, 61):
            if k < kj:
                g.check(3 not in EXPECTED[k][j], "wave123 pre k=%d j=%d" % (k, j))
            else:
                g.check(3 in EXPECTED[k][j], "wave123 post k=%d j=%d" % (k, j))
    # no v>=4 negatives anywhere in the probed range
    for k in range(17, 61):
        for off in range(1, 15):
            g.check(all(v <= 3 for v in EXPECTED[k][off]),
                    "no v>=4 k=%d off=%d" % (k, off))
    gates.append(g)

    # ============ G5-PINS ============
    g = Gate("G5-PINS")
    for key, val in PINS.items():
        kk, rest = key.split("(")
        k = int(kk[1:])
        a, v = map(int, rest.rstrip(")").split(","))
        got = diff(k, a, v)
        if TAMPER == "pin" and key == "d18(22,1)":
            val = val + 1
        g.check(got == val, "pin %s" % key)
    gates.append(g)

    # ============ report ============
    all_pass = all(not g.errors for g in gates)
    total = sum(g.checks for g in gates)
    rep = {
        "all_pass": all_pass,
        "failed_gates": [g.name for g in gates if g.errors],
        "gates": [{"name": g.name, "checks": g.checks,
                   "errors": g.errors[:5]} for g in gates],
        "kit": "caps-m4row-shapewave-20270101",
        "md5": None,
        "seconds": round(time.time() - t0, 3),
        "tamper": TAMPER,
        "observation": "SHAPE-WAVE",
        "total_checks": total,
    }
    body = json.dumps(dict(rep, seconds=None), indent=1, sort_keys=False)
    rep["md5"] = hashlib.md5(body.encode()).hexdigest()
    open(outpath, "w").write(json.dumps(rep, indent=1))
    print(json.dumps({k: rep[k] for k in
          ("all_pass", "failed_gates", "md5", "seconds", "total_checks")}))
    if not all_pass:
        sys.exit(1)

main()
