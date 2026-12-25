#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
regcyc_class_verify.py — REG-CYC-CLASS 定理パッケージの検証器
高速レーン 2026-12-25 1300z・K3260 kit。stdlib のみ・決定的・単一ファイル。

主張 (全称・初等群論・紙証明 + 有限機械アンカー):
  G を N 点上の置換群、c ∈ G を full N-cycle とする。
  R(G) := {⟨h⟩ ≤ G : h は full N-cycle} (正則巡回部分群) とおく。
  (1) LEM-CENT: 各 full cycle h に対し C_G(h) = ⟨h⟩ (位数 N)。
  (2) LEM-MU: μ: N_G(⟨h⟩) → U(N) (ghg⁻¹ = h^{μ(g)}) は群準同型で
      (h の生成元取り替えで不変)、h^a と h^b が G-共役 ⟺ ba⁻¹ ∈ im μ。
  (3) THM-COUNT: full N-cycle の G-共役類は R 上の G-軌道 O ごとに
      剰余類群 U(N)/im μ_{C_O} と全単射対応し、各類のサイズはちょうど |G|/N。
      したがって
        #full(G) = (|G|/N) · Σ_{O} φ(N)/|im μ_{C_O}|
        #classes = Σ_{O} φ(N)/|im μ_{C_O}|  (各項は正整数・和 ≥ 1)
      特に #full は常に |G|/N の正整数倍で、倍率 = 類数 (K3259 下界の精密化)。
  (4) THM-EQUAL-CHAR: #full(G) = |G|/N ⟺
      (i) G は R(G) 上共役作用で推移的、かつ
      (ii) μ: N_G(⟨c⟩) → U(N) は全射。
  (5) 等号の破れは2つの独立な欠陥モードに分解: 乗数欠陥 (im μ ⊊ U(N)) と
      多軌道欠陥 (#orbits > 1)。Hol(C_9) は複合 (軌道2の im μ は位数 3)。
  (6) COR-GRID: grid 群 S_m×S_n (gcd(m,n)=1) は (i)+(ii) を満たし
      #full = (m−1)!(n−1)! ・単一類 (K3253 GRID-CYC の構造的再導出)。
  (7) COR-ALTN: A_N (N 奇 ≥3) の full N-cycle はちょうど 2 類
      (古典: C_{S_N}(h) = ⟨h⟩ ≤ A_N ⟹ S_N 类は A_N にちょうど 2 分裂)。
      REG-CYC-CLASS 内部では軌道×乗数のトレードオフで再現:
      各軌道の im μ = E_N (偶乗数群) で、E_N ⊊ U(N) なら単一軌道 ×
      [U(N):E_N] 類 (N=5,7・Zolotarev で E_p = QR(p))、
      E_N = U(N) なら 2 軌道 × 1 類 (N=9・E_9 = U(9) は全乗数偶)。
  (8) COR-POW: c^a が full ⟺ gcd(a,N)=1 (⟨c⟩ 内では φ(N) 個)・
      c^a ~_G c ⟺ a ∈ im μ (K3259 open「c の冪の一般論」の解決)。
"""
import itertools, json, sys, time, math

T0 = time.time()
RESULTS = {}
LOG = []

def log(msg):
    LOG.append(msg)

# ---------------- 置換ユーティリティ ----------------
def compose(p1, p2):
    """p1 ∘ p2 (先に p2 を適用)"""
    return tuple(p1[p2[i]] for i in range(len(p1)))

def inv(p):
    r = [0] * len(p)
    for i, q in enumerate(p):
        r[q] = i
    return tuple(r)

def is_full(p):
    n = len(p)
    x = p[0]
    l = 1
    while x != 0:
        x = p[x]
        l += 1
    return l == n

def powers(p):
    out = []
    cur = tuple(range(len(p)))
    while True:
        out.append(cur)
        cur = compose(p, cur)
        if cur == tuple(range(len(p))):
            break
    return out

def sign(p):
    n = len(p)
    seen = [False] * n
    s = 1
    for i in range(n):
        if not seen[i]:
            j, l = i, 0
            while not seen[j]:
                seen[j] = True
                j = p[j]
                l += 1
            s *= (-1) ** (l - 1)
    return s

def closure(gens, n):
    """gens が生成する群の全要素 (BFS)。"""
    ident = tuple(range(n))
    G = {ident}
    frontier = [ident]
    gens = [tuple(g) for g in gens]
    while frontier:
        new = []
        for g in frontier:
            for t in gens:
                h = compose(g, t)
                if h not in G:
                    G.add(h)
                    new.append(h)
        frontier = new
    return sorted(G)

def conjugate(g, h):
    return compose(compose(g, h), inv(g))

def conj_sub(sub, g):
    """subgroup (frozenset of perms) を g で共役。"""
    gi = inv(g)
    return frozenset(compose(compose(g, p), gi) for p in sub)

def subkey(sub):
    """frozenset の決定的順序付け用キー。"""
    return sorted(sub)

# ---------------- 群の動物園 ----------------
def cyc_perm(N):
    return tuple([(i + 1) % N for i in range(N)])

def cyclic_regular(N):
    c = cyc_perm(N)
    return closure([c], N), [c]

def dihedral(N):
    r = cyc_perm(N)
    s = tuple(N - 1 - i for i in range(N))
    return closure([r, s], N), [r, s]

def hol(N):
    """AGL(1, Z_N): x ↦ a x + b (a ∈ U(N), b ∈ Z_N)。"""
    units = [a for a in range(1, N) if math.gcd(a, N) == 1]
    els = []
    for a in units:
        for b in range(N):
            els.append(tuple((a * x + b) % N for x in range(N)))
    els = sorted(set(els))
    gens = [tuple((a * x) % N for x in range(N)) for a in units if a != 1]
    gens.append(tuple((x + 1) % N for x in range(N)))
    return els, gens

def sym(N):
    els = sorted(itertools.permutations(range(N)))
    gens = []
    ident = tuple(range(N))
    for i in range(N - 1):
        t = list(ident)
        t[i], t[i + 1] = t[i + 1], t[i]
        gens.append(tuple(t))
    return els, gens

def alt(N):
    els = sorted(p for p in itertools.permutations(range(N)) if sign(p) == 1)
    gens = []
    ident = tuple(range(N))
    for i in range(N - 2):
        t = list(ident)
        t[i], t[i + 1], t[i + 2] = i + 1, i + 2, i
        gens.append(tuple(t))
    return els, gens

def grid_group(m, n):
    """S_m × S_n の mn 点への積作用 (K3259 と同一構成)。"""
    els = []
    for sg in itertools.permutations(range(m)):
        for tg in itertools.permutations(range(n)):
            els.append(tuple(sg[i] * n + tg[j] for i in range(m) for j in range(n)))
    els = sorted(set(els))

    def grid_of(sg, tg):
        return tuple(sg[i] * n + tg[j] for i in range(m) for j in range(n))
    gens = []
    sg_c = [(i + 1) % m for i in range(m)]
    tg_c = [(j + 1) % n for j in range(n)]
    gens.append(grid_of(sg_c, list(range(n))))
    if m > 2:
        sg_t = list(range(m)); sg_t[0], sg_t[1] = 1, 0
        gens.append(grid_of(sg_t, list(range(n))))
    gens.append(grid_of(list(range(m)), tg_c))
    if n > 2:
        tg_t = list(range(n)); tg_t[0], tg_t[1] = 1, 0
        gens.append(grid_of(list(range(m)), tg_t))
    return els, gens

def wreath_s3_s2():
    """S_3 wr S_2 の 6 点へのイミテーション積作用。位数 72。"""
    def mk(a, b, t):
        perm = []
        for i in range(6):
            if i < 3:
                x = a[i]
                perm.append(x + 3 if t else x)
            else:
                x = b[i - 3] + 3
                perm.append(x - 3 if t else x)
        return tuple(perm)
    els = []
    for a in itertools.permutations(range(3)):
        for b in itertools.permutations(range(3)):
            for t in (0, 1):
                els.append(mk(a, b, t))
    els = sorted(set(els))
    a1 = (1, 0, 2); a2 = (0, 2, 1)
    gens = [mk(a1, (0, 1, 2), 0), mk(a2, (0, 1, 2), 0),
            mk((0, 1, 2), a1, 0), mk((0, 1, 2), a2, 0),
            mk((0, 1, 2), (0, 1, 2), 1)]
    return els, gens

# ---------------- E_3×E_4 の stab (K3258 E34-RM・K3259 と同一構成) ----------------
def stab_e34():
    p0 = 3
    i_x = [0, 1, 2]
    j_y = [0, 1, 2, 3]

    def fv(v, mat):
        out = 0
        for r in range(2):
            s = 0
            for c in range(2):
                if mat[r][c] and ((v >> c) & 1):
                    s ^= 1
            if s:
                out |= 1 << r
        return out

    GL22 = []
    for a0, a1, a2, a3 in itertools.product(range(2), repeat=4):
        c0 = a0 | (a2 << 1)
        c1 = a1 | (a3 << 1)
        if c0 and c1 and c0 != c1:
            GL22.append(((a0, a1), (a2, a3)))
    M22 = [((cc & 1, (cc >> 1) & 1), ((cc >> 2) & 1, (cc >> 3) & 1)) for cc in range(16)]
    stab = set()
    for A in GL22:
        t_x = p0 ^ fv(p0, A)
        for D in GL22:
            for Cc in M22:
                for t_y in range(4):
                    perm = []
                    for i in range(3):
                        x = i_x[i]
                        nx = fv(x, A) ^ t_x
                        for j in range(4):
                            y = j_y[j]
                            ny = fv(x, Cc) ^ fv(y, D) ^ t_y
                            perm.append(i_x.index(nx) * 4 + j_y.index(ny))
                    stab.add(tuple(perm))
    return sorted(stab)

def code_words(m, n):
    full = (1 << n) - 1
    cw = set()
    ev_n = [w for w in range(1 << n) if bin(w).count('1') % 2 == 0]
    for u in range(1 << m):
        if bin(u).count('1') % 2 != 0:
            continue
        bits = [(u >> i) & 1 for i in range(m)]
        for v in ev_n:
            nv = full ^ v
            mask = 0
            for i in range(m):
                mask |= (nv if bits[i] else v) << (i * n)
            cw.add(mask)
    return cw

def basis_words(m, n):
    basis = []
    for j in range(1, n):
        mask = 0
        for i in range(m):
            mask |= 1 << (i * n) | 1 << (i * n + j)
        basis.append(mask)
    for b in range(1, m):
        mask = 0
        for j in range(n):
            mask |= 1 << (0 * n + j) | 1 << (b * n + j)
        basis.append(mask)
    return basis

def apply_perm(perm, w):
    out = 0
    for p in range(len(perm)):
        if (w >> p) & 1:
            out |= 1 << perm[p]
    return out

# ---------------- 中核解析 ----------------
def im_mu_of(G, h):
    """⟨h⟩ の正規化群の乗数像 μ: N_G(⟨h⟩) → U(N)。
    g ∈ N_G(⟨h⟩) ⟺ g h g⁻¹ ∈ ⟨h⟩ (ghg⁻¹ は g⟨h⟩g⁻¹ を生成するので)。
    im μ は ⟨h⟩ の生成元の選び方に依存しない。"""
    N = len(h)
    pw = powers(h)
    expmap = {p: k for k, p in enumerate(pw)}
    pwset = set(pw)
    im_mu = set()
    n_norm = 0
    for g in G:
        t = conjugate(g, h)
        if t in pwset:
            n_norm += 1
            im_mu.add(expmap[t])
    return sorted(im_mu), n_norm

def analyze(name, G, gens, N, orbit_via_all=False):
    """COUNT-FORMULA・EQUAL-CHAR の直接検証。"""
    Gset = set(G)
    assert all(len(g) == N for g in G), name
    # 群の健全性: 逆元閉 + 生成元との積閉
    for g in G:
        assert inv(g) in Gset, (name, 'inv')
    for g in G:
        for t in gens:
            assert compose(g, t) in Gset, (name, 'gen-closure')
    # 小さい群は完全な積閉も確認
    if len(G) <= 1000:
        for g in G:
            for h in G:
                assert compose(g, h) in Gset, (name, 'full-closure')

    fulls = [g for g in G if is_full(g)]
    info = {'name': name, 'order': len(G), 'N': N, 'n_full': len(fulls)}
    if not fulls:
        info['premise'] = False
        info['ok'] = True
        return info
    info['premise'] = True

    # 共役類分割 (直接)
    remaining = set(fulls)
    classes = []
    while remaining:
        c = min(remaining)
        cl = {conjugate(g, c) for g in G}
        assert cl <= remaining, (name, 'class-subset')
        remaining -= cl
        classes.append(cl)
    info['n_classes_direct'] = len(classes)
    info['class_sizes'] = sorted(len(cl) for cl in classes)
    info['G_over_N'] = len(G) // N
    info['all_class_size_G_over_N'] = all(len(cl) == info['G_over_N'] for cl in classes)

    # R: 正則巡回部分群
    R = set()
    for h in fulls:
        R.add(frozenset(powers(h)))
    info['n_regular_cyclic'] = len(R)
    # 生成元ごとの部分群重複確認: #full = |R| · φ(N)
    phi = len([a for a in range(1, N) if math.gcd(a, N) == 1])
    assert len(fulls) == len(R) * phi, (name, 'R-phi')

    # R 上の軌道 (gens による共役閉包・または全要素)
    conj_gens = G if orbit_via_all else gens
    rem = set(R)
    orbits = []
    while rem:
        s0 = min(rem, key=subkey)
        orb = {s0}
        stack = [s0]
        while stack:
            s = stack.pop()
            for g in conj_gens:
                t = conj_sub(s, g)
                if t not in orb:
                    orb.add(t)
                    stack.append(t)
        rem -= orb
        orbits.append(orb)
    info['n_orbits_R'] = len(orbits)
    info['orbit_sizes_R'] = sorted(len(o) for o in orbits)

    # 各軌道の代表の im μ とクラス数予測
    UN = [a for a in range(1, N) if math.gcd(a, N) == 1]
    UNset = set(UN)
    per_orbit = []
    for orb in orbits:
        rep = min(orb, key=subkey)
        h = next(p for p in sorted(rep) if is_full(p))
        im_mu, n_norm = im_mu_of(G, h)
        assert set(im_mu) <= UNset, (name, 'mu-unit')
        for a in im_mu:
            for b in im_mu:
                assert (a * b) % N in im_mu, (name, 'mu-subgroup')
        k = phi // len(im_mu)
        assert k * len(im_mu) == phi, (name, 'mu-divides')
        per_orbit.append({'orbit_size': len(orb), 'normalizer_size': n_norm,
                          'im_mu_size': len(im_mu), 'im_mu': im_mu,
                          'mu_surjective': set(im_mu) == UNset,
                          'predicted_classes': k})
    info['per_orbit'] = per_orbit
    pred_classes = sum(po['predicted_classes'] for po in per_orbit)
    info['predicted_classes'] = pred_classes
    info['predicted_full'] = pred_classes * info['G_over_N']
    info['formula_classes_match'] = pred_classes == len(classes)
    info['formula_full_match'] = info['predicted_full'] == len(fulls)

    # 軌道ごとのクラス数の直接確認 (類は軌道分割内に留まる)
    sub_to_orbit = {}
    for oi, orb in enumerate(orbits):
        for s in orb:
            sub_to_orbit[s] = oi
    classes_per_orbit = [0] * len(orbits)
    for cl in classes:
        h0 = min(cl)
        oi = sub_to_orbit[frozenset(powers(h0))]
        classes_per_orbit[oi] += 1
    info['classes_per_orbit_direct'] = classes_per_orbit
    info['per_orbit_class_match'] = (
        classes_per_orbit == [po['predicted_classes'] for po in per_orbit])

    # EQUAL-CHAR: 等式 ⟺ (単一軌道 かつ μ 全射)
    equality = (len(fulls) == info['G_over_N'])
    ichar = (len(orbits) == 1 and per_orbit[0]['mu_surjective'])
    info['equality'] = equality
    info['equal_char_holds'] = (equality == ichar)
    info['ratio'] = len(fulls) // info['G_over_N']
    info['ratio_eq_classes'] = info['ratio'] == len(classes)

    info['ok'] = (info['all_class_size_G_over_N'] and info['formula_classes_match']
                  and info['formula_full_match'] and info['per_orbit_class_match']
                  and info['equal_char_holds'] and info['ratio_eq_classes'])
    return info

# ============================ checks ============================
def check_formula_groups():
    """COUNT-FORMULA を全検査群で直接列挙と照合。"""
    detail = {}
    ok = True
    groups = []
    groups.append(('C_6_regular', *cyclic_regular(6), 6, False))
    groups.append(('C_8_regular', *cyclic_regular(8), 8, False))
    groups.append(('C_9_regular', *cyclic_regular(9), 9, False))
    groups.append(('D_5', *dihedral(5), 5, False))
    groups.append(('D_6', *dihedral(6), 6, False))
    groups.append(('D_8', *dihedral(8), 8, False))
    groups.append(('Hol(C_5)', *hol(5), 5, False))
    groups.append(('Hol(C_7)', *hol(7), 7, False))
    groups.append(('Hol(C_8)', *hol(8), 8, False))
    groups.append(('Hol(C_9)', *hol(9), 9, False))
    groups.append(('S_4', *sym(4), 4, False))
    groups.append(('S_5', *sym(5), 5, False))
    groups.append(('S_6', *sym(6), 6, False))
    groups.append(('A_5', *alt(5), 5, False))
    groups.append(('A_7', *alt(7), 7, False))
    groups.append(('A_9', *alt(9), 9, False))
    groups.append(('grid_3x4', *grid_group(3, 4), 12, False))
    groups.append(('grid_3x5', *grid_group(3, 5), 15, False))
    groups.append(('grid_3x7', *grid_group(3, 7), 21, False))
    groups.append(('grid_5x6', *grid_group(5, 6), 30, False))
    groups.append(('S3wrS2', *wreath_s3_s2(), 6, False))
    stab = stab_e34()
    groups.append(('AutE3xE4_stab', stab, stab, 12, True))
    for name, G, gens, N, via_all in groups:
        t = time.time()
        info = analyze(name, G, gens, N, orbit_via_all=via_all)
        ok &= info['ok']
        detail[name] = info
        log(f"  group {name}: order={info['order']} n_full={info['n_full']} "
            f"classes={info.get('n_classes_direct')} orbits_R={info.get('n_orbits_R')} "
            f"ratio={info.get('ratio')} ok={info['ok']}")
    return ok, detail

def check_expected_values(detail):
    """理論予測値 (紙計算) との照合・主要ケース。"""
    d = {}
    ok = True
    def expect(key, field, value):
        nonlocal ok
        got = detail[key][field]
        match = got == value
        ok &= match
        d[f"{key}.{field}"] = {'got': got, 'expected': value, 'match': match}
    # 乗数欠陥 (単一軌道・im μ 真部分群)
    expect('C_6_regular', 'n_full', 2)
    expect('C_6_regular', 'n_classes_direct', 2)
    expect('C_6_regular', 'n_orbits_R', 1)
    expect('C_8_regular', 'n_full', 4)
    expect('C_8_regular', 'n_classes_direct', 4)
    expect('C_9_regular', 'n_full', 6)
    expect('C_9_regular', 'n_classes_direct', 6)
    expect('D_5', 'n_full', 4)
    expect('D_5', 'n_classes_direct', 2)
    expect('D_5', 'equality', False)
    expect('D_8', 'n_full', 4)
    expect('D_8', 'n_classes_direct', 2)
    expect('D_8', 'equality', False)
    expect('D_6', 'n_full', 2)
    expect('D_6', 'n_classes_direct', 1)
    expect('D_6', 'equality', True)
    # 多軌道欠陥 (Hol)
    expect('Hol(C_8)', 'n_full', 8)
    expect('Hol(C_8)', 'n_classes_direct', 2)
    expect('Hol(C_8)', 'n_orbits_R', 2)
    expect('Hol(C_8)', 'equality', False)
    expect('Hol(C_9)', 'n_full', 18)
    expect('Hol(C_9)', 'n_classes_direct', 3)
    expect('Hol(C_9)', 'n_orbits_R', 2)
    expect('Hol(C_9)', 'orbit_sizes_R', [1, 2])
    expect('Hol(C_9)', 'equality', False)
    # Hol(C_p) は等号 (AGL(1,p) の古典的単一類)
    expect('Hol(C_5)', 'n_full', 4)
    expect('Hol(C_5)', 'equality', True)
    expect('Hol(C_7)', 'n_full', 6)
    expect('Hol(C_7)', 'equality', True)
    # S_N・A_N
    expect('S_4', 'n_full', 6)
    expect('S_4', 'equality', True)
    expect('S_5', 'n_full', 24)
    expect('S_5', 'equality', True)
    expect('S_6', 'n_full', 120)
    expect('S_6', 'equality', True)
    expect('A_5', 'n_full', 24)
    expect('A_5', 'n_classes_direct', 2)
    expect('A_5', 'n_orbits_R', 1)
    expect('A_5', 'equality', False)
    expect('A_7', 'n_full', 720)
    expect('A_7', 'n_classes_direct', 2)
    expect('A_7', 'n_orbits_R', 1)
    expect('A_9', 'n_full', 40320)
    expect('A_9', 'n_classes_direct', 2)
    expect('A_9', 'n_orbits_R', 2)
    # grid (K3253 回帰)
    expect('grid_3x4', 'n_full', 12)
    expect('grid_3x4', 'equality', True)
    expect('grid_3x5', 'n_full', 48)
    expect('grid_3x5', 'equality', True)
    expect('grid_3x7', 'n_full', 1440)
    expect('grid_3x7', 'equality', True)
    expect('grid_5x6', 'n_full', 2880)
    expect('grid_5x6', 'equality', True)
    # (3,4) leak 群 (K3258/K3259 回帰)
    expect('AutE3xE4_stab', 'n_full', 192)
    expect('AutE3xE4_stab', 'n_classes_direct', 1)
    expect('AutE3xE4_stab', 'equality', True)
    expect('AutE3xE4_stab', 'n_regular_cyclic', 48)
    # wreath
    expect('S3wrS2', 'n_full', 12)
    expect('S3wrS2', 'equality', True)
    return ok, d

def check_defect_modes(detail):
    """等号破れの2モードの分解確認 (主張 (5))。順序非依存で判定。"""
    d = {}
    ok = True
    # 純乗数欠陥: 単一軌道・im μ ⊊ U(N)
    for key, im_mu_exp, ratio_exp in [
        ('C_6_regular', 1, 2), ('C_8_regular', 1, 4), ('C_9_regular', 1, 6),
        ('D_5', 2, 2), ('D_8', 2, 2),
    ]:
        po = detail[key]['per_orbit'][0]
        match = (detail[key]['n_orbits_R'] == 1 and po['im_mu_size'] == im_mu_exp
                 and not po['mu_surjective']
                 and detail[key]['ratio'] == ratio_exp)
        ok &= match
        d[key] = {'mode': 'multiplier', 'orbits': detail[key]['n_orbits_R'],
                  'im_mu_size': po['im_mu_size'], 'ratio': detail[key]['ratio'],
                  'match': match}
    # 純多軌道欠陥: 複数軌道・全軌道 μ 全射 (Hol(C_8))
    po8 = detail['Hol(C_8)']['per_orbit']
    match = (detail['Hol(C_8)']['n_orbits_R'] == 2
             and all(po['mu_surjective'] for po in po8)
             and detail['Hol(C_8)']['ratio'] == 2)
    ok &= match
    d['Hol(C_8)'] = {'mode': 'multi-orbit', 'orbits': 2,
                     'all_surjective': all(po['mu_surjective'] for po in po8),
                     'ratio': detail['Hol(C_8)']['ratio'], 'match': match}
    # 純多軌道欠陥のもう一例: A_9 (E_9 = U(9) で Hol ≤ A_9 ⟹ R が 2 軌道)
    poA9 = detail['A_9']['per_orbit']
    matchA9 = (detail['A_9']['n_orbits_R'] == 2
               and all(po['mu_surjective'] for po in poA9)
               and detail['A_9']['ratio'] == 2)
    ok &= matchA9
    d['A_9'] = {'mode': 'multi-orbit', 'orbits': 2,
                'all_surjective': all(po['mu_surjective'] for po in poA9),
                'ratio': detail['A_9']['ratio'], 'match': matchA9}
    # 複合欠陥: Hol(C_9) は軌道2つ・一方のみ全射 (im μ 位数 3)
    po9 = detail['Hol(C_9)']['per_orbit']
    surj = [po['mu_surjective'] for po in po9]
    nonsurj = [po for po in po9 if not po['mu_surjective']]
    match = (detail['Hol(C_9)']['n_orbits_R'] == 2
             and sorted(surj) == [False, True]
             and len(nonsurj) == 1 and nonsurj[0]['im_mu_size'] == 3
             and detail['Hol(C_9)']['ratio'] == 3)
    ok &= match
    d['Hol(C_9)'] = {'mode': 'compound', 'orbits': 2, 'surj_flags': sorted(surj),
                     'nonsurj_im_mu_size': nonsurj[0]['im_mu_size'] if nonsurj else None,
                     'ratio': detail['Hol(C_9)']['ratio'], 'match': match}
    return ok, d

def check_zolotarev(detail):
    """COR-ALTN: A_N (N 奇) の full cycle はちょうど 2 類。
    各軌道 im μ = E_N (偶乗数群)・軌道数×乗数欠陥のトレードオフを機械確認。
    N=5,7 は単一軌道 + E_p = QR(p) (Zolotarev)・N=9 は 2 軌道 + E_9 = U(9)。"""
    d = {}
    ok = True
    for N in (5, 7, 9):
        E = []
        for a in range(1, N):
            if math.gcd(a, N) != 1:
                continue
            perm = tuple((a * x) % N for x in range(N))
            if sign(perm) == 1:
                E.append(a)
        UN = [a for a in range(1, N) if math.gcd(a, N) == 1]
        key = f'A_{N}'
        po_list = detail[key]['per_orbit']
        # 各軌道の im μ = E_N
        mu_match = all(po['im_mu'] == E for po in po_list)
        # ちょうど 2 類
        two_classes = detail[key]['n_classes_direct'] == 2
        # トレードオフ: E_N ⊊ U(N) ⟹ 単一軌道 / E_N = U(N) ⟹ 2 軌道
        if E != UN:
            trade = (detail[key]['n_orbits_R'] == 1
                     and po_list[0]['im_mu_size'] == len(E)
                     and detail[key]['n_classes_direct'] == len(UN) // len(E))
        else:
            trade = (detail[key]['n_orbits_R'] == 2
                     and all(po['mu_surjective'] for po in po_list))
        match = mu_match and two_classes and trade
        ok &= match
        d[key] = {'E_N': E, 'U_N': UN, 'E_equals_U': E == UN,
                  'orbits': detail[key]['n_orbits_R'],
                  'im_mu_sizes': [po['im_mu_size'] for po in po_list],
                  'classes': detail[key]['n_classes_direct'],
                  'n_full': detail[key]['n_full'],
                  'two_G_over_N': detail[key]['n_full'] == 2 * detail[key]['G_over_N'],
                  'mu_match': mu_match, 'trade_off': trade, 'match': match}
    for p in (5, 7):
        E = d[f'A_{p}']['E_N']
        qr = sorted({(x * x) % p for x in range(1, p)})
        match = (E == qr and len(E) == (p - 1) // 2)
        ok &= match
        d[f'QR_{p}'] = {'E': E, 'QR': qr, 'match': match}
    for Nn in (4, 5, 6):
        po = detail[f'S_{Nn}']['per_orbit'][0]
        match = po['mu_surjective']
        ok &= match
        d[f'S_{Nn}_surjective'] = {'im_mu_size': po['im_mu_size'], 'match': match}
    return ok, d

def check_pow_cor(detail):
    """COR-POW: c^a full ⟺ gcd(a,N)=1・c^a ~_G c ⟺ a ∈ im μ(⟨c⟩)。"""
    d = {}
    ok = True
    builders = {
        'C_6_regular': (cyclic_regular(6), 6),
        'D_6': (dihedral(6), 6),
        'D_8': (dihedral(8), 8),
        'Hol(C_8)': (hol(8), 8),
        'Hol(C_9)': (hol(9), 9),
        'A_5': (alt(5), 5),
        'grid_3x4': (grid_group(3, 4), 12),
    }
    for key, (Gg, N) in builders.items():
        G = Gg[0]
        c = next(g for g in G if is_full(g))
        pw = powers(c)
        full_flags = [is_full(p) for p in pw]
        expect_full = [math.gcd(a, N) == 1 for a in range(N)]
        match1 = full_flags == expect_full
        im_mu, _ = im_mu_of(G, c)
        im_mu_set = set(im_mu)
        cls = {conjugate(g, c) for g in G}
        conj_flags = []
        for a in range(N):
            if math.gcd(a, N) != 1:
                continue
            conj_flags.append((pw[a] in cls) == (a in im_mu_set))
        match2 = len(conj_flags) > 0 and all(conj_flags)
        m = match1 and match2
        ok &= m
        d[key] = {'pow_full_matches_gcd': match1, 'conj_iff_in_im_mu': match2,
                  'n_units': len(conj_flags), 'im_mu': im_mu, 'match': m}
    return ok, d

def check_stab34_structural(detail):
    """(3,4) leak 群の構造的証明: (i) R 推移的 + (ii) μ 全射 ⟹ 単一類。
    K3259 の共役閉包直接確認と独立なルート。"""
    info = detail['AutE3xE4_stab']
    stab = stab_e34()
    C34 = code_words(3, 4)
    basis = basis_words(3, 4)
    in_aut = all(apply_perm(list(p), b) in C34 for p in stab for b in basis)
    sanity = (len(stab) == 2304 and in_aut)
    i_ok = info['n_orbits_R'] == 1
    ii_ok = info['per_orbit'][0]['mu_surjective']
    im_mu = info['per_orbit'][0]['im_mu']
    U12 = [1, 5, 7, 11]
    match = (sanity and i_ok and ii_ok and im_mu == U12
             and info['n_classes_direct'] == 1 and info['n_full'] == 192
             and info['n_full'] == 2304 // 12)
    d = {'stab_size': len(stab), 'stab_in_aut': in_aut,
         'R_single_orbit': i_ok, 'n_regular_cyclic': info['n_regular_cyclic'],
         'mu_surjective': ii_ok, 'im_mu': im_mu, 'U12': U12,
         'single_class': info['n_classes_direct'] == 1,
         'n_full': info['n_full'], 'match': match}
    return match, d

def check_grid_rederive(detail):
    """COR-GRID: grid 群の (i)+(ii) から #full = (m-1)!(n-1)! を構造的に再導出。"""
    d = {}
    ok = True
    for (m, n) in [(3, 4), (3, 5), (3, 7), (5, 6)]:
        key = f'grid_{m}x{n}'
        info = detail[key]
        po = info['per_orbit'][0]
        exp = math.factorial(m - 1) * math.factorial(n - 1)
        match = (info['n_orbits_R'] == 1 and po['mu_surjective']
                 and info['n_classes_direct'] == 1
                 and info['n_full'] == exp
                 and info['n_full'] == info['order'] // (m * n))
        ok &= match
        d[key] = {'orbits': info['n_orbits_R'], 'surjective': po['mu_surjective'],
                  'im_mu_size': po['im_mu_size'],
                  'single_class': info['n_classes_direct'] == 1,
                  'n_full': info['n_full'], 'expected': exp, 'match': match}
    return ok, d

def check_k3259_regression(detail):
    """K3259 出版値の回帰。"""
    d = {}
    ok = True
    def eq(key, field, value, label):
        nonlocal ok
        got = detail[key][field]
        match = got == value
        ok &= match
        d[label] = {'got': got, 'expected': value, 'match': match}
    eq('C_6_regular', 'n_full', 2, 'C6_nfull')
    eq('C_6_regular', 'G_over_N', 1, 'C6_GoverN')
    eq('C_8_regular', 'n_full', 4, 'C8_nfull')
    eq('D_6', 'n_full', 2, 'D6_nfull')
    eq('D_6', 'n_classes_direct', 1, 'D6_single_class')
    eq('grid_3x5', 'n_full', 48, 'grid35_nfull')
    eq('grid_3x5', 'G_over_N', 48, 'grid35_GoverN')
    eq('AutE3xE4_stab', 'n_full', 192, 'stab34_nfull')
    eq('AutE3xE4_stab', 'G_over_N', 192, 'stab34_GoverN')
    eq('AutE3xE4_stab', 'n_classes_direct', 1, 'stab34_single_class')
    bound_all = True
    for key, info in detail.items():
        if info.get('premise'):
            bound_all &= info['n_full'] >= info['G_over_N']
    ok &= bound_all
    d['lower_bound_all_groups'] = bound_all
    rc = all((not info.get('premise')) or info['ratio'] == info['n_classes_direct']
             for info in detail.values())
    ok &= rc
    d['ratio_equals_classes_all'] = rc
    return ok, d

# ============================ main ============================
def main():
    all_ok = True
    t = time.time()
    ok, detail = check_formula_groups()
    all_ok &= ok
    RESULTS['formula_groups'] = {'pass': bool(ok), 'detail': detail}
    log(f"[{'PASS' if ok else 'FAIL'}] formula_groups")
    print(LOG[-1], flush=True)

    for name, fn in [
        ('expected_values', lambda: check_expected_values(detail)),
        ('defect_modes', lambda: check_defect_modes(detail)),
        ('zolotarev', lambda: check_zolotarev(detail)),
        ('pow_cor', lambda: check_pow_cor(detail)),
        ('stab34_structural', lambda: check_stab34_structural(detail)),
        ('grid_rederive', lambda: check_grid_rederive(detail)),
        ('k3259_regression', lambda: check_k3259_regression(detail)),
    ]:
        t = time.time()
        ok2, d = fn()
        all_ok &= ok2
        RESULTS[name] = {'pass': bool(ok2), 'detail': d}
        log(f"[{'PASS' if ok2 else 'FAIL'}] {name}")
        print(LOG[-1], flush=True)

    RESULTS['meta'] = {'kit': 'regcyc-class-1300z-20261225',
                       'k_number': 'K3260',
                       'all_pass': bool(all_ok),
                       'elapsed_sec': round(time.time() - T0, 2)}
    print(json.dumps({'all_pass': all_ok}, sort_keys=True))
    return RESULTS, LOG, all_ok

if __name__ == '__main__':
    results, loglines, all_ok = main()
    out = json.dumps(results, sort_keys=True, indent=1, ensure_ascii=False)
    with open(sys.argv[1] if len(sys.argv) > 1 else 'outputs/regcyc_class_verify.json', 'w') as f:
        f.write(out + '\n')
    with open(sys.argv[2] if len(sys.argv) > 2 else 'outputs/regcyc_class_verify.log', 'w') as f:
        f.write('\n'.join(loglines) + '\n')
    sys.exit(0 if all_ok else 1)
