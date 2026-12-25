#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
leak54_singleclass_verify.py — Aut(E_5×E_4) の full 20-cycle 単一類の直接認証
高速レーン 2026-12-25 1300z・K3259 evidence upgrade kit。stdlib のみ・決定的・単一ファイル。

目的:
  K3259 は leak 例外 (5,4)（|Aut| = 737280・N = 20）の単一類を
  「DFS 等号 36864 = 737280/20 + 補題 (3)」から**導出**した
  （機械直接列挙は |Aut| 大で実施せず・と明記）。
  本キットは DFS 完了法に要素収集を加えて Aut の全 737280 元を取得し、
  (a) 共役閉包の直接計算で単一類を直接認証、
  (b) K3260 EQUAL-CHAR の (i) R 推移性 + (ii) 乗数全射の軽い 2 検査でも
      同じ結論を認証できることを実証する。

収集の健全性 (完備):
  完了法の決定集合 (basis_words + extra) は C = E_m×E_n を F₂ 上で張る
  (dim C = m+n−2 = basis サイズ・線形独立性) ので、点置換の F₂^N 線形作用
  π(w₁⊕w₂) = π(w₁)⊕π(w₂) により basis を保つ完備は C 全体を保つ。
  全点が決定集合に覆われる (pt_basis が空の点なし) ので完備は Aut と
  ちょうど一致する。さらに本キットは収集要素全てが basis 語を C に
  写すことを直接走査して collected ⊆ Aut を独立に確認する。

主張 (computed・有限完全):
  Aut(E_5×E_4) (737280 元・N = 20):
  1. #full = 36864 = |Aut|/20 (K3258/K3259 DFS 値の回帰)。
  2. **単一類 (直接)**: full 20-cycle c の Aut 内共役閉包は
     36864 個の full cycle 全体と一致。
  3. **EQUAL-CHAR による構造認証 (K3260 テンプレート)**:
     (i) R = 36864/φ(20) = 4608 個の正則巡回部分群は単一軌道・
     (ii) 乗数写像 im μ = U(20) = {1,3,7,9,11,13,17,19} が全射。
     ⟹ 単一類・#full = |Aut|/N (直接計算と一致)。
  回帰: (3,4) は DFS 収集集合が stab_e34 構成 (2304) と集合一致
  (K3258 E34-RM)・192 full・単一類・(i) 48 部分群・(ii) U(12)。
"""
import itertools, json, sys, time, math

T0 = time.time()
RESULTS = {}
LOG = []

def log(msg):
    LOG.append(msg)

# ---------------- 語・置換ユーティリティ (K3259 と同一構成) ----------------
def popcount(x):
    return bin(x).count('1')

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

def family_rows(m, n):
    s = set()
    for a in range(m):
        mask = 0
        for j in range(n):
            mask |= 1 << (a * n + j)
        s.add(mask)
    return s

def apply_perm(perm, w):
    out = 0
    for p in range(len(perm)):
        if (w >> p) & 1:
            out |= 1 << perm[p]
    return out

# ---------------- 完了法 DFS (K3259 と同一・要素収集つき) ----------------
def aut_dfs_collect(m, n, order='col', extra=None):
    N = m * n
    C = code_words(m, n)
    by_weight = {}
    for w in C:
        if w:
            by_weight.setdefault(popcount(w), []).append(w)
    basis = basis_words(m, n)
    if extra:
        for w in extra:
            assert w in C
        basis = basis + list(extra)
    pts = ([i * n + j for j in range(n) for i in range(m)] if order == 'col'
           else [i * n + j for i in range(m) for j in range(n)])
    pt_basis = [[] for _ in range(N)]
    for bi, b in enumerate(basis):
        for p in range(N):
            if (b >> p) & 1:
                pt_basis[p].append(bi)
    cands0 = [by_weight[popcount(b)] for b in basis]
    perm = [-1] * N
    used = 0
    count = 0
    fullc = 0
    collected = []
    A = [0] * len(basis)

    def rec(k, cands):
        nonlocal count, used, fullc
        if k == N:
            count += 1
            if is_full(perm):
                fullc += 1
            collected.append(bytes(perm))
            return
        p = pts[k]
        for q in range(N):
            bit = 1 << q
            if used & bit:
                continue
            perm[p] = q
            bl = pt_basis[p]
            if bl:
                ok = True
                newc = list(cands)
                for bi in bl:
                    A2 = A[bi] | bit
                    cl = [c for c in newc[bi] if (c & A2) == A2]
                    if not cl:
                        ok = False
                        break
                    newc[bi] = cl
                if ok:
                    for bi in bl:
                        A[bi] |= bit
                    used |= bit
                    rec(k + 1, newc)
                    used ^= bit
                    for bi in bl:
                        A[bi] ^= bit
            else:
                used |= bit
                rec(k + 1, cands)
                used ^= bit
        perm[p] = -1

    rec(0, cands0)
    return count, fullc, collected

# ---------------- bytes 置換ユーティリティ ----------------
def bcompose(p1, p2):
    return bytes(p1[p2[i]] for i in range(len(p1)))

def binv(p):
    r = bytearray(len(p))
    for i, q in enumerate(p):
        r[q] = i
    return bytes(r)

def is_full(p):
    n = len(p)
    x = p[0]
    l = 1
    while x != 0:
        x = p[x]
        l += 1
    return l == n

def bpowers(p):
    out = []
    cur = bytes(range(len(p)))
    while True:
        out.append(cur)
        cur = bcompose(p, cur)
        if cur == bytes(range(len(p))):
            break
    return out

def bconj(g, h):
    return bcompose(bcompose(g, h), binv(g))

def bapply(perm, w):
    out = 0
    for p in range(len(perm)):
        if (w >> p) & 1:
            out |= 1 << perm[p]
    return out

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
                    stab.add(bytes(perm))
    return sorted(stab)

# ============================ checks ============================
def check_dfs34_collect():
    """(3,4): DFS 収集 2304 元が stab_e34 構成と集合一致 (K3258 E34-RM 回帰)。"""
    t = time.time()
    count, fullc, collected = aut_dfs_collect(3, 4)
    cset = set(collected)
    stab = stab_e34()
    match_set = (cset == set(stab))
    match = (count == 2304 and len(cset) == 2304 and fullc == 192
             and match_set and len(collected) == count)
    d = {'dfs_count': count, 'unique': len(cset), 'n_full': fullc,
         'stab_size': len(stab), 'set_equal_stab': match_set,
         'no_duplicate_completions': len(collected) == count, 'match': match}
    log(f"  dfs34: count={count} unique={len(cset)} full={fullc} "
        f"set_equal_stab={match_set}")
    return match, d

def check_dfs54_collect():
    """(5,4): DFS 収集 737280 元・全要素が basis 語を C に写す (⊆ Aut の直接確認)。"""
    t = time.time()
    count, fullc, collected = aut_dfs_collect(5, 4, order='row',
                                              extra=sorted(family_rows(5, 4)))
    cset = set(collected)
    uniq = len(cset)
    # 全要素が basis 語を C に写す (collected ⊆ Aut の独立確認)
    C = code_words(5, 4)
    basis = basis_words(5, 4)
    all_preserve = True
    for g in cset:
        for b in basis:
            if bapply(g, b) not in C:
                all_preserve = False
                break
        if not all_preserve:
            break
    ident = bytes(range(20))
    has_id = ident in cset
    inv_ok = all(binv(g) in cset for g in cset)
    match = (count == 737280 and uniq == 737280 and fullc == 36864
             and len(collected) == count and all_preserve and has_id and inv_ok)
    d = {'dfs_count': count, 'unique': uniq, 'n_full': fullc,
         'no_duplicate_completions': len(collected) == count,
         'all_preserve_basis_to_code': all_preserve,
         'has_identity': has_id, 'inverse_closed': inv_ok, 'match': match}
    log(f"  dfs54: count={count} unique={uniq} full={fullc} "
        f"preserve={all_preserve}")
    return match, d, cset

def check_class54_direct(cset):
    """(5,4) 単一類の直接認証: c の共役閉包 = 全 36864 full cycle。"""
    t = time.time()
    fulls = {g for g in cset if is_full(g)}
    n_full = len(fulls)
    c = min(fulls)
    cls = {bconj(g, c) for g in cset}
    single = (cls == fulls)
    match = (n_full == 36864 and len(cls) == 36864 and single
             and n_full == 737280 // 20)
    d = {'n_full': n_full, 'class_size': len(cls),
         'single_class_direct': single,
         'class_equals_all_fulls': single,
         'G_over_N': 737280 // 20, 'match': match}
    log(f"  class54: n_full={n_full} class={len(cls)} single={single} "
        "")
    return match, d, fulls, c

def check_equal_char54(cset, fulls, c):
    """EQUAL-CHAR (K3260 テンプレート): (i) R 単一軌道 + (ii) im μ = U(20)。"""
    t = time.time()
    N = 20
    phi = len([a for a in range(1, N) if math.gcd(a, N) == 1])
    # R 全体
    R = set()
    for h in fulls:
        R.add(frozenset(bpowers(h)))
    # (i) ⟨c⟩ の軌道 = R ? (共役した部分群の集合が R 全体に届くか・早期終了つき)
    pw_c = frozenset(bpowers(c))
    orbit = {pw_c}
    for g in cset:
        sub = frozenset(bpowers(bconj(g, c)))
        orbit.add(sub)
        if len(orbit) == len(R):
            break
    single_orbit = (orbit == R)
    # (ii) im μ: N_G(⟨c⟩) = {g : g c g⁻¹ ∈ ⟨c⟩}
    pwlist = bpowers(c)
    expmap = {p: k for k, p in enumerate(pwlist)}
    pwset = set(pwlist)
    im_mu = set()
    for g in cset:
        tt = bconj(g, c)
        if tt in pwset:
            im_mu.add(expmap[tt])
    U20 = [1, 3, 7, 9, 11, 13, 17, 19]
    surj = (sorted(im_mu) == U20)
    match = (len(R) == 36864 // phi and single_orbit and surj
             and phi == 8 and len(R) == 4608)
    d = {'n_regular_cyclic': len(R), 'phi_N': phi,
         'orbit_of_c_covers_R': single_orbit,
         'im_mu': sorted(im_mu), 'U20': U20, 'mu_surjective': surj,
         'equal_char_certifies_single_class': single_orbit and surj,
         'match': match}
    log(f"  equal_char54: |R|={len(R)} orbit_covers_R={single_orbit} "
        f"im_mu={sorted(im_mu)}")
    return match, d

def check_regression34():
    """(3,4) を同一パイプラインで: 2304/192・単一類・(i) 48・(ii) U(12)。"""
    t = time.time()
    count, fullc, collected = aut_dfs_collect(3, 4)
    cset = set(collected)
    fulls = {g for g in cset if is_full(g)}
    c = min(fulls)
    cls = {bconj(g, c) for g in cset}
    single = (cls == fulls and len(cls) == 192)
    R = set()
    for h in fulls:
        R.add(frozenset(bpowers(h)))
    pw_c = frozenset(bpowers(c))
    orbit = {pw_c}
    for g in cset:
        orbit.add(frozenset(bpowers(bconj(g, c))))
    single_orbit = (orbit == R)
    pwlist = bpowers(c)
    expmap = {p: k for k, p in enumerate(pwlist)}
    pwset = set(pwlist)
    im_mu = set()
    for g in cset:
        tt = bconj(g, c)
        if tt in pwset:
            im_mu.add(expmap[tt])
    U12 = [1, 5, 7, 11]
    match = (count == 2304 and fullc == 192 and single and single_orbit
             and len(R) == 48 and sorted(im_mu) == U12)
    d = {'order': 2304, 'n_full': 192, 'single_class': single,
         'n_regular_cyclic': len(R), 'orbit_covers_R': single_orbit,
         'im_mu': sorted(im_mu), 'U12': U12, 'match': match}
    log(f"  reg34: full={fullc} single={single} |R|={len(R)} "
        f"im_mu={sorted(im_mu)}")
    return match, d

# ============================ main ============================
def main():
    all_ok = True
    t = time.time()
    ok, d = check_dfs34_collect()
    all_ok &= ok
    RESULTS['dfs34_collect'] = {'pass': bool(ok), 'detail': d}
    log(f"[{'PASS' if ok else 'FAIL'}] dfs34_collect")
    print(LOG[-1], flush=True)

    t = time.time()
    ok, d, cset54 = check_dfs54_collect()
    all_ok &= ok
    RESULTS['dfs54_collect'] = {'pass': bool(ok), 'detail': d}
    log(f"[{'PASS' if ok else 'FAIL'}] dfs54_collect")
    print(LOG[-1], flush=True)

    ok, d, fulls54, c54 = check_class54_direct(cset54)
    all_ok &= ok
    RESULTS['class54_direct'] = {'pass': bool(ok), 'detail': d}
    log(f"[{'PASS' if ok else 'FAIL'}] class54_direct")
    print(LOG[-1], flush=True)

    ok, d = check_equal_char54(cset54, fulls54, c54)
    all_ok &= ok
    RESULTS['equal_char54'] = {'pass': bool(ok), 'detail': d}
    log(f"[{'PASS' if ok else 'FAIL'}] equal_char54")
    print(LOG[-1], flush=True)

    ok, d = check_regression34()
    all_ok &= ok
    RESULTS['regression34'] = {'pass': bool(ok), 'detail': d}
    log(f"[{'PASS' if ok else 'FAIL'}] regression34")
    print(LOG[-1], flush=True)

    RESULTS['meta'] = {'kit': 'leak54-singleclass-1300z-20261225',
                       'k_numbers': ['K3259 (evidence upgrade)', 'K3260 (template application)'],
                       'all_pass': bool(all_ok),
                       'elapsed_sec': round(time.time() - T0, 2)}
    print(json.dumps({'all_pass': all_ok}, sort_keys=True))
    return RESULTS, LOG, all_ok

if __name__ == '__main__':
    results, loglines, all_ok = main()
    out = json.dumps(results, sort_keys=True, indent=1, ensure_ascii=False)
    with open(sys.argv[1] if len(sys.argv) > 1 else 'outputs/leak54_singleclass_verify.json', 'w') as f:
        f.write(out + '\n')
    with open(sys.argv[2] if len(sys.argv) > 2 else 'outputs/leak54_singleclass_verify.log', 'w') as f:
        f.write('\n'.join(loglines) + '\n')
    sys.exit(0 if all_ok else 1)
