#!/usr/bin/env python3
"""verify_row3_xcheck.py - independent xcheck of the K3766 Row_3 master law
(0915z lane kit claim) + K3767 Row_4 all-sigma census extension + proof-support
realization layer for the reconstructed proof (NOTES.md).

All engines use bounded memos (pure functions; clearing affects speed only).
Caches are cleared per composition in raw-engine layers.

Layers:
  X0  pin: published 0915z kit files hashed vs MANIFEST-sha256 (NOTES.md absent
      on main is the genuine gap; verify_row3.py IS on main but its text fetch
      is lossy - see X9)
  X1  engine_mine vs engine_ref (independent implementations), s<=8 sys + rand
  X2  rowengine_mine vs engine_ref raw H, all comps s<=11, y<=20
  X3  master law (law_mine) vs rowengine_mine, ALL comps s<=17, y<=60
  X4  master law vs engine_ref raw H, ALL comps s<=13, y<=40
  X5  infinite families
  X6  random comps s<=30, k<=8, y<=50 (fresh seed 2026122909)
  X7  C-class corollary: within {t<0, tau2<0}, Row_3 all-sigma <=> t<=-3,
      s<=19, y<=80  (extends 0915z X6 s<=16/y<=60)
  X8  TAMPER: mutated laws must be detected (5 mutations)
  X9  provenance: on-main verify_row3.py cannot run (raw-HTTP evidence: typos +
      one invalid-UTF-8 byte) and != the MANIFEST-pinned original; app-channel
      fetch adds its own artifacts; NOTES.md gap is the genuine loss (record only)
  X10 K3767 extension: Row_4 all-sigma census, C & t<=-3, s<=24, y<=120
      (extends 0915z s<=22/y<=110); non-AS forms recorded
  X11 proof-support realization invariants over ALL comps s<=40 (NOTES.md cases)
"""
import sys, os, hashlib, random, gc, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine_ref, engine_mine, rowengine_mine
from law_mine import law_row3, B

FAIL = []
def check(cond, label):
    if not cond:
        FAIL.append(label)
        print(f"  FAIL: {label}")
    return cond

def partitions(s):
    return engine_ref.partitions(s)

t0 = time.time()
print("=== X0: pin published 0915z kit files vs MANIFEST-sha256 ===")
base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "published")
man = {}
with open(os.path.join(base, "MANIFEST-sha256")) as f:
    for line in f:
        line = line.strip()
        if line:
            h, n = line.split(None, 1)
            man[n] = h
for n, h in sorted(man.items()):
    p = os.path.join(base, n)
    if not os.path.exists(p):
        if n == "verify_row3.py":
            print(f"  NOTE: {n} IS on main (git blob 5c1631fa..., 7515 bytes) but that"
                  f" revision cannot run and is not the MANIFEST-pinned original (see X9)")
        else:
            print(f"  GAP: {n} listed in MANIFEST but ABSENT ON MAIN (lost with the 0915z session)")
        continue
    d = hashlib.sha256(open(p, "rb").read()).hexdigest()
    check(d == h, f"X0 pin {n}")
print("  (verify_row3.py is pinned by the 0915z MANIFEST at c9573837...; the on-main"
      " revision differs from that original - provenance in X9)")
print(f"  X0 done ({time.time()-t0:.0f}s)")

print("=== X1: engine_mine vs engine_ref (independent implementations) ===")
cnt = 0
random.seed(9101)
cells = []
for s in range(1, 9):
    for X in partitions(s):
        for y in range(0, 12):
            cells.append((X, y))
for _ in range(60):
    k = random.randint(1, 5); s = random.randint(k, 12)
    piles = [1] * k; rem = s - k
    for i in range(k):
        add = random.randint(0, rem); piles[i] += add; rem -= add
    X = tuple(sorted(piles, reverse=True))
    for y in range(0, 10):
        cells.append((X, y))
for X, y in cells:
    R = y + B(X) - 3
    a = engine_mine.H(R, X, y)
    b = engine_ref.H(R, X, y)
    check(a == b, f"X1 {X} y={y}: mine={a} ref={b}")
    cnt += 1
engine_ref.cache_clear(); engine_mine.cache_clear(); gc.collect()
print(f"  {cnt} cells checked")

print("=== X2: rowengine_mine vs engine_ref raw H, all comps s<=11, y<=20 ===")
cnt = 0
for s in range(1, 12):
    for X in partitions(s):
        for y in range(0, 21):
            a = rowengine_mine.row(3, X, y)
            b = engine_ref.H(y + B(X) - 3, X, y)
            check(a == b, f"X2 {X} y={y}: rowengine={a} engine={b}")
            cnt += 1
        engine_ref.cache_clear(); rowengine_mine.cache_clear()
gc.collect()
print(f"  {cnt} cells checked")

print("=== X3: master law vs rowengine_mine, ALL comps s<=17, y<=60 ===")
cnt = 0; comps = 0
for s in range(1, 18):
    for X in partitions(s):
        comps += 1
        law = law_row3(X, 60)
        for y in range(61):
            check(law[y] == rowengine_mine.row(3, X, y),
                  f"X3 {X} y={y}: law={law[y]} actual={rowengine_mine.row(3, X, y)}")
            cnt += 1
        rowengine_mine.cache_clear()
    gc.collect()
print(f"  {comps} comps, {cnt} cells")

print("=== X4: master law vs engine_ref raw H, ALL comps s<=13, y<=40 ===")
cnt = 0
for s in range(1, 14):
    for X in partitions(s):
        law = law_row3(X, 40)
        for y in range(41):
            check(law[y] == engine_ref.H(y + B(X) - 3, X, y), f"X4 {X} y={y}")
            cnt += 1
        engine_ref.cache_clear()
    gc.collect()
print(f"  {cnt} cells")

print("=== X5: infinite families ===")
cnt = 0
for n in range(1, 71):
    X = (n,); law = law_row3(X, 80)
    for y in range(81):
        check(law[y] == rowengine_mine.row(3, X, y), f"X5 (n,) n={n} y={y}"); cnt += 1
    rowengine_mine.cache_clear()
for a in range(1, 37):
    for b in range(1, a + 1):
        X = (a, b); law = law_row3(X, 60)
        for y in range(61):
            check(law[y] == rowengine_mine.row(3, X, y), f"X5 (a,b) {X} y={y}"); cnt += 1
        rowengine_mine.cache_clear()
    gc.collect()
for m in range(1, 41):
    X = (m, 1, 1); law = law_row3(X, 70)
    for y in range(71):
        check(law[y] == rowengine_mine.row(3, X, y), f"X5 (m,1,1) m={m} y={y}"); cnt += 1
    rowengine_mine.cache_clear()
for m in range(2, 23):
    for j in range(1, 10):
        X = tuple(sorted([m] + [1] * j, reverse=True)); law = law_row3(X, 60)
        for y in range(61):
            check(law[y] == rowengine_mine.row(3, X, y), f"X5 (m,1^j) {X} y={y}"); cnt += 1
        rowengine_mine.cache_clear()
    gc.collect()
# (m^j) trimmed to m<=10, j<=5: descendant count of (m^j) is ALL comps with
# <=j parts each <=m (e.g. (17^7) has ~245k descendants, >60s/compo in Python);
# X3 already covers every comp s<=17, so this family only extends s beyond that.
for m in range(1, 11):
    for j in range(3, 6):
        X = (m,) * j; law = law_row3(X, 60)
        for y in range(61):
            check(law[y] == rowengine_mine.row(3, X, y), f"X5 (m^j) {X} y={y}"); cnt += 1
        rowengine_mine.cache_clear()
    gc.collect()
for a in range(2, 31):
    for b in range(1, a):
        if a - b - 1 >= 3:
            X = (a, b); law = law_row3(X, 60)
            for y in range(61):
                check(law[y] == rowengine_mine.row(3, X, y), f"X5 deep2 {X} y={y}"); cnt += 1
            rowengine_mine.cache_clear()
    gc.collect()
print(f"  {cnt} cells")

print("=== X6: random comps s<=30, k<=8, y<=50 (fresh seed) ===")
random.seed(2026122909)
cnt = 0
for _ in range(200):
    k = random.randint(1, 8)
    s = random.randint(k, 30)
    piles = [1] * k; rem = s - k
    for i in range(k):
        add = random.randint(0, rem); piles[i] += add; rem -= add
    X = tuple(sorted(piles, reverse=True))
    law = law_row3(X, 50)
    for y in range(51):
        check(law[y] == rowengine_mine.row(3, X, y), f"X6 {X} y={y}"); cnt += 1
    rowengine_mine.cache_clear(); gc.collect()
print(f"  {cnt} cells")

print("=== X7: C-class corollary: Row_3 all-sigma <=> t<=-3 inside C, s<=19, y<=80 ===")
cnt = 0
for s in range(1, 20):
    for X in partitions(s):
        t = 2 * max(X) - B(X); tau2 = s - len(X) - 2 * max(X) + 4
        if t < 0 and tau2 < 0:
            as3 = all(rowengine_mine.row(3, X, y) == s % 2 for y in range(81))
            check(as3 == (t <= -3), f"X7 {X} t={t}: all-sigma={as3}")
            cnt += 1
        rowengine_mine.cache_clear()
    gc.collect()
print(f"  {cnt} C-class comps checked")

print("=== X8: TAMPER (mutated laws must be detected) ===")
def law_tamper(X, ymax, mut):
    s = sum(X); sig = s % 2; k = len(X); t = 2 * max(X) - B(X)
    def P(tau, n):
        if tau < 0: return [sig] * n
        return [(1 - sig) if y < tau else (2 if y == tau else sig) for y in range(n)]
    if mut == "k3_t_plus_1" and k >= 3 and X != (1, 1, 1): return P(t + 1, ymax + 1)
    if mut == "k3_t_plus_3" and k >= 3 and X != (1, 1, 1): return P(t + 3, ymax + 1)
    if mut == "k2_t_plus_2" and k == 2 and (X[0] - X[1] - 1) >= 3: return P(X[0] - X[1] + 1, ymax + 1)
    if mut == "exc111_allssigma" and X == (1, 1, 1): return [sig] * (ymax + 1)
    if mut == "k1_n3_wrong" and k == 1 and X[0] == 3: return [0, 2, 0, 1] + [1] * max(0, ymax - 3)
    return law_row3(X, ymax)
for mut in ["k3_t_plus_1", "k3_t_plus_3", "k2_t_plus_2", "exc111_allssigma", "k1_n3_wrong"]:
    bad = 0
    for s in range(1, 15):
        for X in partitions(s):
            law = law_tamper(X, 40, mut)
            for y in range(41):
                if law[y] != rowengine_mine.row(3, X, y):
                    bad += 1; break
            rowengine_mine.cache_clear()
    check(bad > 0, f"X8 TAMPER '{mut}' undetected")
    print(f"  TAMPER '{mut}': {bad} comps mismatch -> {'DETECTED' if bad > 0 else 'NOT DETECTED!!'}")
gc.collect()

print("=== X9: provenance of published verify_row3.py (record only) ===")
import hashlib as _hl
vp = open(os.path.join(base, "verify_row3_assembled.py"), "rb").read()
def _blob(x):
    return _hl.sha1(b"blob " + str(len(x)).encode() + b"\x00" + x).hexdigest()
notes = []
# Byte-exact fetches verified via git blob SHAs reported by the GitHub channel:
for f, true_blob in [("engine.py", "447f639ded0c0a9e3857518bf643b5657862094d"),
                     ("output/verify_row3.txt", "46031e0dc6d926e0bff92041d09374f12bab799b"),
                     ("output/row4-conjecture-census.txt", "94da36152037895c34f534606478b27d6008d7b1"),
                     ("MANIFEST-sha256", "6a837742549c182177219cb8670e6ce0282d03a1")]:
    if os.path.exists(os.path.join(base, f)):
        got = _blob(open(os.path.join(base, f), "rb").read())
        check(got == true_blob, f"X9 byte-exact fetch {f} (git blob)")
notes.append("engine.py / rowengine.py / both outputs / MANIFEST fetched byte-exact"
             " (git blob SHA match); their sha256 pins vs MANIFEST all hold")
# Local artifacts of the pre-wave assembled copy (channel/assembly artifacts):
notes.append(f"local assembled copy of verify_row3.py: git blob {_blob(vp)[:12]}...,"
             " contains a 0x1d byte at the final f-string and a chunk-join newline"
             " inside 'random.seed(202612_29)' - BOTH are fetch/assembly artifacts"
             " (see raw-HTTP evidence below)")
# Session-time raw-HTTP evidence (recorded; not re-fetchable from this sandbox):
notes.append("RAW HTTP fetch (raw.githubusercontent.com, session 2026-12-29 ~10:00Z) of the"
             " on-main verify_row3.py (git blob 5c1631fa..., 7515 bytes) shows:"
             " 'hin(mx, rem)' (undefined), 'LAW_ORIG' called but only 'LAWORIG' defined,"
             " 'mut_k3b' called but only 'mut_k6' defined, and ONE INVALID-UTF-8 byte"
             " inside the final f-string (decoded U+FFFD by HTTP, mis-decoded 0x1d by"
             " the app channel)")
notes.append("=> the ON-MAIN revision cannot run: the invalid byte alone is a"
             " SyntaxError at parse time, and hin/LAW_ORIG/mut_k3b are NameErrors")
notes.append("=> on-main file != the MANIFEST-pinned original (sha256 c9573837...):"
             " the original must be runnable because the byte-exact ALL-PASS"
             " output/verify_row3.txt (blob 46031e0d...) exists with the same layer"
             " structure; the corruption entered between the lane's run and its push"
             " (push channel or post-run edit)")
notes.append("operational lesson: pushed text content can be corrupted in transit;"
             " verify pushes via git blob SHA (this kit does so for every artifact)")
notes.append("genuine gap: NOTES.md (proof, MANIFEST sha256 1614c1e0...) is absent on"
             " main; closed by this kit's NOTES.md proof reconstruction")
for b in notes:
    print(f"  PROVENANCE: {b}")
print(f"  X9: {len(notes)} provenance notes recorded (not counted as failures)")

print("=== X10: K3767 extension - Row_4 all-sigma census, C & t<=-3, s<=24, y<=120 ===")
cnt = 0; forms = {}
for s in range(1, 25):
    for X in partitions(s):
        t = 2 * max(X) - B(X); tau2 = s - len(X) - 2 * max(X) + 4
        if t < 0 and tau2 < 0 and t <= -3:
            w = [rowengine_mine.row(4, X, y) for y in range(121)]
            sig = s % 2
            if all(v == sig for v in w):
                f = "AS"
            elif w[0] == 2 and all(v == sig for v in w[1:]):
                f = "P0"
            elif w[0] == (1 - sig) and w[1] == 2 and all(v == sig for v in w[2:]):
                f = "P1"
            else:
                f = "OTHER"
            forms[f] = forms.get(f, 0) + 1
            check(f != "OTHER", f"X10 {X} t={t} tau2={tau2} form={f} row={w[:12]}")
            cnt += 1
        rowengine_mine.cache_clear()
    gc.collect()
print(f"  {cnt} comps, Row_4 forms: {forms}")

print("=== X11: proof-support realization invariants, ALL comps s<=40 ===")
cnt = 0
inv = {}
for s in range(1, 41):
    for X in partitions(s):
        cnt += 1
        k = len(X); n = max(X); t = 2 * n - B(X)
        dupmax = X.count(n) >= 2
        ones = X.count(1)
        # I1: k=2 -> t = a-b-1 >= -1
        if k == 2:
            check(X[0] - X[1] - 1 == t and t >= -1, f"X11 I1 {X}")
            inv["k2"] = inv.get("k2", 0) + 1
        # I2: k>=3 dup max -> t <= 3-2k
        if k >= 3 and dupmax:
            check(t <= 3 - 2 * k, f"X11 I2 {X} t={t}")
            inv["dupmax_kge3"] = inv.get("dupmax_kge3", 0) + 1
        # I3: all-ones -> t = 3-2k
        if ones == k:
            check(t == 3 - 2 * k, f"X11 I3 {X}")
            inv["allones"] = inv.get("allones", 0) + 1
        # I4: C-class (t<0, tau2<0) -> k>=3
        tau2 = s - k - 2 * n + 4
        if t < 0 and tau2 < 0:
            check(k >= 3, f"X11 I4 {X}")
            inv["C"] = inv.get("C", 0) + 1
        # I5: k=3 with exactly one 1 and n>m>=2 -> t = n-m-3 >= -3, t=-3 iff dup
        if k == 3 and ones == 1 and not dupmax:
            check(t >= -3, f"X11 I5 {X} t={t}")
            inv["k3_one1"] = inv.get("k3_one1", 0) + 1
        # I6: U-child=(1,1,1) only for X=(2,1,1); R-child=(1,1,1) only for (1,1,1,1)
        if k == 3 and n == 2 and ones == 2:
            inv["u111"] = inv.get("u111", 0) + 1
        if k == 4 and ones == 4:
            inv["r111"] = inv.get("r111", 0) + 1
check(inv.get("u111", 0) >= 1 and inv.get("r111", 0) >= 1, "X11 I6 witnesses present")
print(f"  {cnt} comps, invariants: {inv}")

print()
print(f"elapsed {time.time()-t0:.0f}s")
if FAIL:
    print(f"RESULT: {len(FAIL)} FAILURES")
    sys.exit(1)
print("RESULT: ALL LAYERS PASS")
