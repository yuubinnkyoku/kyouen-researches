#!/usr/bin/env python3
"""verify_sigproof.py — SIG 場合分け証明の独立検証器 (1600z fastlane).

K3193 (1500z) が残した課題「SIG の有限場合分けの書き下ろし」への回答。
SIG を5つの補題に分解し、各補題を q=5..23 の全 51 対で独立に検証する:

  L1 FLIP-CANCEL: flip(Q) = flip(d−Q)（和は偶数）。
     根拠: {i(Q), i(d−Q)} = {1,2}（case B: K3181 接線類=錨類 + ρ の定義）、
     {j(img Q), j(img d−Q)} = {1,2}（ANCHOR-SUM: {c1a, c2a} = {P, d−P}）、
     σ_a は {1,2} の置換。c ↦ 3−c の対合性から flip は両類で一致。
  L2 WRAP-SUM: m(q1)+m(q2) ≡ [P≥h] + [y≥h] (mod 2)、
     q1 = (P+h) mod ncls（P の対蹠類）、q2 = (y+h) mod ncls（y の対蹠類）、
     y = (d−P) mod ncls（P の対パートナー）。m(c) = [c+h ≥ ncls] = [c ≥ h]。
  L3 ANTIPODE-LEMMA (mod 2): [P≥h] + [y≥h] ≡ [Q = q2] (mod 2)。
     対レップ条件 P = min(P, y)（P < y）から場合分け:
     case 1 (both lower): q1=P+h<q2=y+h → Q=q1, 0≡0
     case 2 (P lower, y upper): q2=y−h<h≤q1 → Q=q2, 1=1
     case 3 (P upper, y lower): P<y で不可能
     case 4 (both upper): q1=P−h<q2=y−h → Q=q1, 2≡0
     （exact equality が成り立つのは case 1,2 のみ。case 4 では
     LHS=2, RHS=0 で exact は破れるが mod 2 で成立——これが
     SIG に必要な全て。数値検証で exact 破れ ≡ case 4 出現数を確認）。
  L4 PARITY: P + Q ≡ h + [Q=q2] (mod 2)
     （q1 ≡ P+h, q2 ≡ d+P+h (mod 2)、d 奇、Q = min(q1,q2)）。
  L5 HALF-PARITY: 1 + [q≡3 mod 4] ≡ h (mod 2)（q 毎、h=(q+1)/2）。

XI-INV も同じ場合分けで proved に昇格する:
  X1 閉形式: xi[R] = [(R+h) mod ncls < (d−R−h) mod ncls]（K3181 §6.1
     で T1c から proved 済みの閉形式。全ペア R で extract の eps-xor 値と照合）
  X3 構造: xi[P] = [Q = q1]（閉形式の言い換え: Q = min(q1,q2)）
  X4 像: Q = q1 なら h-像は (P, y) の順、Q = q2 なら (y, P) の順。
     ξ(Q) = [img(rep) < img(partner)] は Q=q1 → [P<y] = 1、
     Q=q2 → [y<P] = 0（いずれも P<y = 対レップ順）。
  ⟹ xi[Q] = [Q=q1] = xi[P]（XI-INV、C11 に対応）
  X5 SAME-HALF（新しい閉形式、K3181 閉形式と同値）:
     xi[P] = [P と y = (d−P) mod ncls が同じ半分（両方 <h または両方 ≥h）]
     導出: xi[P] = [Q=q1]（X3）で、case 1/4（同半分）では Q=q1、
     case 2（分割）では Q=q2。対蹠移動 c↦c+h は半分を入れ替えるので
     「同半分」は対不変 ⟹ XI-INV が即座に従う。

L1+L2+L3+L4+L5 ⟹ SIG:
  Σ = m(q1)+m(q2)+flip(Q)+flip(d−Q)
    ≡ [P≥h]+[y≥h]            (L1, L2)
    = [Q=q2]                  (L3)
    ≡ 1+[q≡3 mod 4]+P+Q (mod 2)   (L4, L5)
これが SIG の主張する符号恒等式（C2b で κ 因子 = −1 と合わせて
PAIR-UW の証明が閉じる）。

追加で元の C14（κ 因子込みの積形式）も再検証し、
対レップ不変式 P < y、対構造 {Q, d−Q} = {q1, q2}、
h シフトが対を対に写すこと、場合のセンサス（case 3 は不出现）
を全数確認する。

使用法: python3 verify_sigproof.py 5 7 11 13 17 19 23 [--json out.json]
extract() は vendored verify_t3cf.py（1500z 出版キット、sha256 固定）から
インポートし、census/模型から全再計算する。
"""
import json
import sys

from verify_t3cf import extract


def run(q):
    r = extract(q)
    rows = r['rows']
    pairs = r['pair_reps']
    d = r['d']
    ncls = q + 1
    h = ncls // 2
    chN = 1 if q % 4 == 1 else -1
    rd = r['rowdata']
    sig = r['sig']
    kap = {int(k): v for k, v in r['kappa'].items()}
    smap = {int(k): v for k, v in r['s_map'].items()}
    xi = {int(k): v for k, v in r['xi'].items()}
    row_by_tau = {rd[str(a)]['tau']: a for a in rows}

    def chi_fq(x):
        x %= q
        if x == 0:
            return 0
        return 1 if pow(x, (q - 1) // 2, q) == 1 else -1

    def mwrap(c):
        return 1 if c + h >= ncls else 0

    # L5 (per q)
    l5_ok = ((1 + (1 if q % 4 == 3 else 0)) % 2) == (h % 2)

    per_pair = []
    bad = dict(rep=0, pairstruct=0, hshift=0, l1=0, l2=0, l3=0, l3_exact_census=0, l4=0,
               sig_decomp=0, sig_orig=0, x1=0, x2=0, x3=0, x4=0, x5=0, x_none=0)
    case_census = {1: 0, 2: 0, 3: 0, 4: 0}
    for P in pairs:
        y = (d - P) % ncls
        q1 = (P + h) % ncls
        q2 = (d - P - h) % ncls
        Q = min(q1, q2)
        a = row_by_tau[P]
        ra = rd[str(a)]['rho']
        sa = sig[str(a)]
        c1a = rd[str(a)]['clsY1']
        c1ra = ((rd[str(a)]['clsY2'] if sa == 'swap' else c1a) + h) % ncls
        k1, k2 = kap[a]

        # structural invariants
        if not (P < y):
            bad['rep'] += 1
        if not (smap[P] == Q):
            bad['pairstruct'] += 1
        if not (sorted([Q, (d - Q) % ncls]) == sorted([q1, q2])):
            bad['pairstruct'] += 1
        # h-shift maps the pair of Q onto the pair of P
        if not (sorted([(Q + h) % ncls, ((d - Q) % ncls + h) % ncls])
                == sorted([P, y])):
            bad['hshift'] += 1

        # case census (P<y guaranteed by pair rep)
        case = (1 if (P < h and y < h) else
                2 if (P < h and y >= h) else
                3 if (P >= h and y < h) else 4)
        case_census[case] += 1

        # flips and m's exactly as in C14
        flips = {}
        ms = {}
        for c in (Q, (d - Q) % ncls):
            cp = (c + h) % ncls
            i = 2 if c == c1ra else 1
            j = 2 if cp == c1a else 1
            sgi = (2 if sa == 'swap' else 1) if i == 1 else (1 if sa == 'swap' else 2)
            flips[c] = 1 if sgi != j else 0
            ms[c] = mwrap(c)
        fQ = flips[Q]
        fdQ = flips[(d - Q) % ncls]
        msum = ms[Q] + ms[(d - Q) % ncls]

        # L1 FLIP-CANCEL
        l1_ok = (fQ == fdQ)
        # L2 WRAP-SUM (mod 2)
        l2_ok = (msum % 2) == ((1 if P >= h else 0) + (1 if y >= h else 0)) % 2
        # L3 ANTIPODE-LEMMA (mod 2; exact_eq is informational)
        l3_exact = ((1 if Q == q2 else 0)
                    == (1 if P >= h else 0) + (1 if y >= h else 0))
        l3_ok = ((1 if Q == q2 else 0)
                 == ((1 if P >= h else 0) + (1 if y >= h else 0)) % 2)
        # L4 PARITY
        l4_ok = ((P + Q) % 2) == ((h + (1 if Q == q2 else 0)) % 2)

        # SIG via decomposition
        sig_lhs = (msum + fQ + fdQ) % 2
        sig_rhs = (1 + (1 if q % 4 == 3 else 0) + P + Q) % 2
        sig_decomp_ok = (sig_lhs == sig_rhs)

        # original C14 product form (kappa factor included)
        kapch = 1
        acc = 1
        for c in (Q, (d - Q) % ncls):
            cp = (c + h) % ncls
            i = 2 if c == c1ra else 1
            j = 2 if cp == c1a else 1
            sgi = (2 if sa == 'swap' else 1) if i == 1 else (1 if sa == 'swap' else 2)
            flip = 1 if sgi != j else 0
            kap_i = (k1 if i == 1 else k2)
            kapch *= chi_fq(kap_i)
            acc *= (-1) ** (mwrap(c) + flip)
        sig_orig_ok = (kapch * acc == chN * ((-1) ** (P + Q)))

        # XI-INV section
        if xi.get(P) is None or xi.get(Q) is None:
            bad['x_none'] += 1
        else:
            # X1 closed form at P and at Q (Q is also a pair rep)
            x1_P = xi[P] == (1 if q1 < q2 else 0)
            x1_Q = xi[Q] == (1 if ((Q + h) % ncls) < ((d - Q - h) % ncls) else 0)
            if not (x1_P and x1_Q):
                bad['x1'] += 1
            # X2 XI-INV
            if xi[Q] != xi[P]:
                bad['x2'] += 1
            # X5 SAME-HALF closed form
            same_half = (P < h and y < h) or (P >= h and y >= h)
            if xi[P] != (1 if same_half else 0):
                bad['x5'] += 1
            # X3 xi[P] = [Q=q1]
            x3v = xi[P] == (1 if Q == q1 else 0)
            if not x3v:
                bad['x3'] += 1
            # X4 image order: Q=q1 -> images (P,y); Q=q2 -> images (y,P)
            if Q == q1:
                img_ok = ((Q + h) % ncls == P and (d - Q - h) % ncls == y)
                xiQ_pred = 1  # [P<y] = 1
            else:
                img_ok = ((Q + h) % ncls == y and (d - Q - h) % ncls == P)
                xiQ_pred = 0  # [y<P] = 0
            if not img_ok:
                bad['x4'] += 1
            if xi[Q] != xiQ_pred:
                bad['x4'] += 1

        if not l1_ok:
            bad['l1'] += 1
        if not l2_ok:
            bad['l2'] += 1
        if not l3_ok:
            bad['l3'] += 1
        if not l4_ok:
            bad['l4'] += 1
        if not sig_decomp_ok:
            bad['sig_decomp'] += 1
        if not sig_orig_ok:
            bad['sig_orig'] += 1

        per_pair.append(dict(
            q=q, P=P, y=y, Q=Q, q1=q1, q2=q2, case=case,
            swap=(sa == 'swap'), fQ=fQ, fdQ=fdQ,
            mQ=ms[Q], mdQ=ms[(d - Q) % ncls],
            l1=l1_ok, l2=l2_ok, l3=l3_ok, l3_exact=l3_exact, l4=l4_ok,
            xiP=xi.get(P), xiQ=xi.get(Q),
            sig=sig_decomp_ok, orig=sig_orig_ok))

    # exact-equality failures must be exactly the case-4 pairs
    l3_exact_bad = sum(0 if pp['l3_exact'] else 1 for pp in per_pair)
    if l3_exact_bad != case_census[4]:
        bad['l3_exact_census'] = 1
    return dict(q=q, d=d, ncls=ncls, h=h, chN=chN, l5=l5_ok,
                npairs=len(pairs), case_census=case_census,
                l3_exact_bad=l3_exact_bad, bad=bad, per_pair=per_pair)


def main():
    argv = sys.argv[1:]
    js = None
    qs = []
    i = 0
    while i < len(argv):
        if argv[i] == '--json':
            js = argv[i + 1]
            i += 2
        else:
            qs.append(argv[i])
            i += 1
    allout = []
    for qs_ in qs:
        q = int(qs_)
        res = run(q)
        allout.append(res)
        b = res['bad']
        print(f"q={q:3d} pairs={res['npairs']:3d} L5={res['l5']} "
              f"cases={res['case_census']} "
              f"bad(rep/struct/hshift)={b['rep']}/{b['pairstruct']}/{b['hshift']} "
              f"L1={b['l1']} L2={b['l2']} L3={b['l3']}(exact_bad={res['l3_exact_bad']}) L4={b['l4']} "
              f"SIGdecomp={b['sig_decomp']} SIGorig={b['sig_orig']} "
              f"X1={b['x1']} X2={b['x2']} X3={b['x3']} X4={b['x4']} X5={b['x5']} none={b['x_none']}")
    if js:
        with open(js, 'w') as f:
            json.dump(allout, f, indent=1)
        print("wrote", js)


if __name__ == '__main__':
    main()
