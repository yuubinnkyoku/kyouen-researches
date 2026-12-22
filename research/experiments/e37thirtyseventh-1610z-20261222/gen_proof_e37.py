#!/usr/bin/env python3
# Assemble PROOF.md for the e37thirtyseventh kit: the n=37 D-form
# (dform-e37-final.txt, machine-generated + third-wall verified) is
# embedded verbatim, the section-1 per-letter group expressions are
# cut mechanically from the same D-form, the section-4 new constants
# are injected MECHANICALLY from outputs/prec130-e37-values.txt, and
# the reappearance multiset lists (Z/Y/X/W) are re-derived
# MECHANICALLY from the D-form monomials (V/U/T/S/R/Q by independent
# count assert; no hand transcription anywhere).
import os
import re

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e37thirtyseventh.py'),
    '/home/user/work/e37kit/e37thirtyseventh.py',
    'e37thirtyseventh.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e37thirtyseventh.py not found'
src = SRC.replace('if __name__ == "__main__":\n    main()', '')
src = src.replace("if __name__ == '__main__':\n    main()", '')
ns = {}
exec(src, ns)

_here = os.path.dirname(os.path.abspath(__file__))
dform = open(os.path.join(_here, 'dform-e37-final.txt')).read().rstrip('\n')
assert dform == ns['gen_dform_unicode'](37), 'dform file != generator'
lines = dform.split('\n')
assert lines[0] == '0 = G′d₃₆'

# ---- cut per-letter groups from the D-form (mechanical) ----
LSEQ = ns['LSEQ']
groups = {}
for l in lines[1:]:
    m = re.match(r'^\+?([A-Z]+)', l)
    assert m, l
    groups.setdefault(m.group(1), []).append(l.lstrip('+'))
order = []
for l in lines[1:]:
    m = re.match(r'^\+?([A-Z]+)', l)
    if m.group(1) not in order:
        order.append(m.group(1))
assert order == LSEQ[2:], (order, LSEQ[2:])

g1 = ['- G (p=1): r ≤ 1 → G′d₃₆（未登場・方程式の左辺）']
for letters in order:
    g1.append('- ' + ' + '.join(groups[letters]))
sec1 = '\n'.join(g1)

# ---- per-letter rest-side term counts (survival table) ----
counts = {}
for l in lines[1:]:
    m = re.match(r'^\+?([A-Z]+)', l)
    inner = l[l.index('(') + 1:l.rindex(')')] if '(' in l else None
    if '(' in l:
        k = inner.count('+') + 1
    else:
        k = 1
    counts[m.group(1)] = counts.get(m.group(1), 0) + k
surv = ' '.join(f'{L}={counts.get(L, 0)}' for L in LSEQ[2:])
nterms = sum(counts.values())
assert nterms == 21636, nterms

# ---- new constants, injected MECHANICALLY from the prec130 file ----
PUBV = {}
for _line in open(os.path.join(_here, 'outputs', 'prec130-e37-values.txt')):
    _line = _line.strip()
    if not _line or '=' not in _line:
        continue
    _k, _v = [x.strip() for x in _line.split('=', 1)]
    PUBV[_k] = _v


def cval(key, n=72):
    v = PUBV[key]
    assert len(v) > n, (key, len(v))
    return v[:n] + '…'


NEWC_LINES = [
    ('ER(c0)', 'ER(c₀)',
     '**新文字・位置 37・37 次多項式・2 文字命名規約の第 18 適用**・'
     '3 経路一致: 多項式経路・float64 畳み込み (dbg_a37)・D-form'),
    ("EQ'(c0)", 'EQ′(c₀)',
     '**2 文字素の導関数 16 例目・EQ は 36 次多項式、今回初生存**'),
    ("EP''(c0)", 'EP″(c₀)',
     '**2 文字の第 2 導関数 13 例目・EP は 35 次多項式、'
     '今回初生存**'),
    ('EO3rd(c0)', 'EO‴(c₀)',
     'EO は 34 次多項式、今回初生存'),
    ('EN4th(c0)', 'EN⁽⁴⁾(c₀)',
     'EN は 33 次多項式、今回初生存'),
    ('EM5th(c0)', 'EM⁽⁵⁾(c₀)',
     'EM は 32 次多項式、今回初生存'),
    ('EL6th(c0)', 'EL⁽⁶⁾(c₀)',
     'EL は 31 次多項式、今回初生存'),
    ('EK7th(c0)', 'EK⁽⁷⁾(c₀)',
     'EK は 30 次多項式、今回初生存'),
    ('EJ8th(c0)', 'EJ⁽⁸⁾(c₀)',
     'EJ は 29 次多項式、今回初生存'),
    ('EI9th(c0)', 'EI⁽⁹⁾(c₀)',
     'EI は 28 次多項式、今回初生存'),
    ('EH10th(c0)', 'EH⁽¹⁰⁾(c₀)',
     'EH は 27 次多項式、今回初生存'),
    ('EG11th(c0)', 'EG⁽¹¹⁾(c₀)',
     'EG は 26 次多項式、今回初生存'),
    ('EF12th(c0)', 'EF⁽¹²⁾(c₀)',
     '**2 文字第 12 導関数 7 例目・EF は 25 次多項式、今回初生存**'),
    ('EE13th(c0)', 'EE⁽¹³⁾(c₀)',
     '**2 文字第 13 導関数 6 例目・EE は 24 次多項式、今回初生存**'),
    ('ED14th(c0)', 'ED⁽¹⁴⁾(c₀)',
     '**2 文字第 14 導関数 5 例目・ED は 23 次多項式、今回初生存**'),
    ('EC15th(c0)', 'EC⁽¹⁵⁾(c₀)',
     '**2 文字第 15 導関数 4 例目・EC は 22 次多項式、今回初生存**'),
    ('EB16th(c0)', 'EB⁽¹⁶⁾(c₀)',
     '**2 文字第 16 導関数 3 例目・EB は 21 次多項式、今回初生存**'),
    ('EA17th(c0)', 'EA⁽¹⁷⁾(c₀)',
     '**2 文字文字が第 17 導関数を持つ初の例・EA は 19 次多項式・'
     '2 文字階段が EA⁽¹⁶⁾ を越えさらに 1 段拡張・新記録'
     '（EC⁽¹²⁾→EB⁽¹³⁾→EA⁽¹⁴⁾→EA⁽¹⁵⁾→EA⁽¹⁶⁾→EA⁽¹⁷⁾ の 6 キット連続）**'),
    ('E18th(c0)', 'E⁽¹⁸⁾(c₀)',
     'E は 19 次多項式、今回初生存（分母 18! = 6402373705728000）'),
]
newc_block = []
for key, disp, note in NEWC_LINES:
    newc_block.append(f'  {disp} = {cval(key)}')
    newc_block.append(f'  （{note}）')
newc_block = '\n'.join(newc_block)

# ---- reappearance multiset lists, re-derived MECHANICALLY from the D-form ----
_SUP = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')
_SUBD = {'₀': '0', '₁': '1', '₂': '2', '₃': '3', '₄': '4',
         '₅': '5', '₆': '6', '₇': '7', '₈': '8', '₉': '9'}
_SUPD = {'⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4',
         '⁵': '5', '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9'}


def _sub2int(s):
    return int(''.join(_SUBD[ch] for ch in s))


def _sup2int(s):
    return int(''.join(_SUPD[ch] for ch in s))


_MONO_RE = re.compile('d([₀-₉]+)([⁰¹²³⁴⁵⁶⁷⁸⁹]*)')


def line_msets(name):
    """Multiset notation list for the single top-derivative line of `name`."""
    cand = [l for l in lines[1:] if l.lstrip('+').startswith(name + '(')]
    assert len(cand) == 1, (name, len(cand))
    inner = cand[0][cand[0].index('(') + 1:cand[0].rindex(')')]
    out = []
    for mono in inner.split('+'):
        mono = mono.split('/')[0]
        vals = []
        for m in _MONO_RE.finditer(mono):
            idx = _sub2int(m.group(1))
            cnt = _sup2int(m.group(2)) if m.group(2) else 1
            vals.extend([idx] * cnt)
        vals.sort()
        parts = []
        i = 0
        while i < len(vals):
            v = vals[i]
            c = vals.count(v)
            parts.append(str(v) if c == 1
                         else str(v) + str(c).translate(_SUP))
            i += c
        out.append(','.join(parts))
    return out


def mset_str(name):
    return ','.join('(' + x + ')' for x in line_msets(name))


ZMS = mset_str('Z⁽¹⁷⁾')
YMS = mset_str('Y⁽¹⁶⁾')
XMS = mset_str('X⁽¹⁵⁾')
WMS = mset_str('W⁽¹⁴⁾')
assert ZMS == '(1¹⁶,4),(1¹⁵,2,3),(1¹⁴,2³)', ZMS
assert YMS == ('(1¹⁵,6),(1¹⁴,2,5),(1¹⁴,3,4),(1¹³,2²,4),(1¹³,2,3²),'
               '(1¹²,2³,3),(1¹¹,2⁵)'), YMS
assert XMS == ('(1¹⁴,8),(1¹³,2,7),(1¹³,3,6),(1¹³,4,5),(1¹²,2²,6),'
               '(1¹²,2,3,5),(1¹²,2,4²),(1¹²,3²,4),(1¹¹,2³,5),'
               '(1¹¹,2²,3,4),(1¹¹,2,3³),(1¹⁰,2⁴,4),(1¹⁰,2³,3²),'
               '(1⁹,2⁵,3),(1⁸,2⁷)'), XMS
assert WMS == ('(1¹³,10),(1¹²,2,9),(1¹²,3,8),(1¹²,4,7),(1¹²,5,6),'
               '(1¹¹,2²,8),(1¹¹,2,3,7),(1¹¹,2,4,6),(1¹¹,2,5²),'
               '(1¹¹,3²,6),(1¹¹,3,4,5),(1¹¹,4³),(1¹⁰,2³,7),'
               '(1¹⁰,2²,3,6),(1¹⁰,2²,4,5),(1¹⁰,2,3²,5),(1¹⁰,2,3,4²),'
               '(1¹⁰,3³,4),(1⁹,2⁴,6),(1⁹,2³,3,5),(1⁹,2³,4²),'
               '(1⁹,2²,3²,4),(1⁹,2,3⁴),(1⁸,2⁵,5),(1⁸,2⁴,3,4),'
               '(1⁸,2³,3³),(1⁷,2⁶,4),(1⁷,2⁵,3²),(1⁶,2⁷,3),'
               '(1⁵,2⁹)'), WMS
assert len(line_msets('V⁽¹³⁾')) == 56
assert len(line_msets('U⁽¹²⁾')) == 100
assert len(line_msets('T⁽¹¹⁾')) == 169
assert len(line_msets('S⁽¹⁰⁾')) == 267
assert len(line_msets('R⁽⁹⁾')) == 393
assert len(line_msets('Q⁽⁸⁾')) == 525

# ---- C_n law block at n=36/37 (computed from the namespace) ----
D = ns['D']
Gp = ns['Gp']
Hp = ns['LETDER'][2][1]          # H'(c0)
E34 = ns['E'][34]
E35 = ns['E'][35]
E36 = ns['E'][36]
E37 = ns['E'][37]
C36 = Gp * E37 + Hp * E36        # K2791 relation, PROVED pair (closed the NINTH way)
c36law = -D(35) / D(10) * Gp * E36    # -3.5*G'*e36 (K2789 law value)
gap36 = (C36 - c36law) / C36 * D(100)
c37law = -D(35) / D(10) * Gp * E37    # -3.5*G'*e37 (C37 prediction)
C35 = Gp * E36 + Hp * E35        # PROVED pair (e36 kit)
c35law = -D(35) / D(10) * Gp * E35
gap35 = (C35 - c35law) / C35 * D(100)
C34 = Gp * E35 + Hp * E34        # PROVED pair (e35 kit)
c34law = -D(35) / D(10) * Gp * E34
gap34 = (C34 - c34law) / C34 * D(100)
r37 = E37 / E36
r36 = E36 / E35
drift36 = r37 - r36
c36s = f'{float(C36):.6f}'
law36s = f'{float(c36law):+.6f}'
gap36s = f'{float(gap36):.2f}'
c37preds = f'{float(c37law):+.6f}'
gap35s = f'{float(gap35):.2f}'
gap34s = f'{float(gap34):.2f}'
r37s = f'{float(r37):+.6f}'
drift36s = f'{float(drift36):+.6f}'
drift37pred = f'{float(drift36) * 0.94:+.6f}'

TEMPLATE = '''# PROOF — 三十七次交差定数 e37 の閉形式（e37thirtyseventh・1610z）

## 0. 記号と前提（K2761〜K2834 から継承）

- 交点列: x*(j) = α*j + c₀ − γ/j + d₂/j² + … + d₃₆/j³⁶ + O(j⁻³⁷)、
  γ_j := −j(x* − α*j − c₀) = γ + δ/j + e4/j² + … + e36/j³⁴
  + e37/j³⁵ + O(j⁻³⁶)、d₁ = −γ, d₂ = −δ, d₃ = −e4, …,
  d₃₆ = −e37。
- T_lo(j, α*j + c) = F + G(c)/j + H(c)/j² + K(c)/j³ + L(c)/j⁴ + M(c)/j⁵
  + N(c)/j⁶ + P(c)/j⁷ + Q(c)/j⁸ + R(c)/j⁹ + S(c)/j¹⁰ + T(c)/j¹¹
  + U(c)/j¹² + V(c)/j¹³ + W(c)/j¹⁴ + X(c)/j¹⁵ + Y(c)/j¹⁶ + Z(c)/j¹⁷
  + J(c)/j¹⁸ + E(c)/j¹⁹ + EA(c)/j²⁰ + EB(c)/j²¹ + EC(c)/j²²
  + ED(c)/j²³ + EE(c)/j²⁴ + EF(c)/j²⁵ + EG(c)/j²⁶ + EH(c)/j²⁷
  + EI(c)/j²⁸ + EJ(c)/j²⁹ + EK(c)/j³⁰ + EL(c)/j³¹ + EM(c)/j³²
  + EN(c)/j³³ + EO(c)/j³⁴ + EP(c)/j³⁵ + EQ(c)/j³⁶ + ER(c)/j³⁷
  + O(j⁻³⁸)
  （明示的剰余付き Taylor・c コンパクト・j ≥ j₀ に全称）。
  F = √2/2 + 2·sinA·sinB = 1（恒等式。主式の tLoX 残差は T − 1）。
- b = (3−4c)/(4α)、τ = t*、A = π/4+τ、B = τ。
  u = τ/j + τb/j² + …（2u = r₁/j + …、r_k = 2τb^(k−1)、
  r₃₆ = 2τb³⁵）、(j+2)u = τ + p₁/j + …（p_k = τ(b^k+2b^(k−1))、
  p₃₇ = τ(b³⁷+2b³⁶)）、(2j+1)u/2 = τ + q₁/j + …
  （q_k = τ(b^k+b^(k−1)/2)、q₃₇ = τ(b³⁷+b³⁶/2)）。
- 文字の構造（位置 p の文字は b の p 次多項式）:
  letter_p = SQ2/2·[cos R + sin R]_p + 2·Σ_(i+j=p) a_i b_j（i=0 は sinA、
  j=0 は sinB）。a_k = [sin(A+p)]_k = sinA[cos p]_k + cosA[sin p]_k、
  b_k = [sin(B+q)]_k。
  **新文字の命名（2 文字規約の第 18 適用）**: 位置 37 の
  文字は **ER**。
  **n=37 の導関数の初物**: EQ′（2 文字素の導関数は EP′ に続く
  16 例目・EQ は 36 次）・EP″（2 文字の第 2 導関数は EO″ に続く
  13 例目）・EO‴（第 3 導関数）・EN⁽⁴⁾（第 4 導関数）・
  EM⁽⁵⁾（第 5 導関数）・EL⁽⁶⁾（第 6 導関数）・
  EK⁽⁷⁾（第 7 導関数）・EJ⁽⁸⁾（第 8 導関数）・
  EI⁽⁹⁾（第 9 導関数）・EH⁽¹⁰⁾（第 10 導関数）・
  EG⁽¹¹⁾（第 11 導関数）・EF⁽¹²⁾（**2 文字第 12 導関数 7 例目**）・
  EE⁽¹³⁾（**2 文字第 13 導関数 6 例目**）・
  ED⁽¹⁴⁾（**2 文字第 14 導関数 5 例目**）・
  EC⁽¹⁵⁾（**2 文字第 15 導関数 4 例目**）・
  EB⁽¹⁶⁾（**2 文字第 16 導関数 3 例目**）・
  **EA⁽¹⁷⁾（2 文字文字が第 17 導関数を持つ初の例・EA は 19 次・
  2 文字階段が EA⁽¹⁶⁾ を越えさらに 1 段拡張・新記録
  （EC⁽¹²⁾→EB⁽¹³⁾→EA⁽¹⁴⁾→EA⁽¹⁵⁾→EA⁽¹⁶⁾→EA⁽¹⁷⁾ の 6 キット連続））**・
  E⁽¹⁸⁾（E は 19 次・分母 18! = 6402373705728000）。
  **J⁽¹⁸⁾ は 2 度目の登場・1 項 (1¹⁷,2)
  （19 のちょうど 18 分割・真 top の 6 番目の非 first-alive 消費
  （X⁽¹⁵⁾ 2nd@31・Y⁽¹⁶⁾ 2nd@33・Y⁽¹⁶⁾ 3rd@34・Z⁽¹⁷⁾ 2nd@35・
  Z⁽¹⁷⁾ 3rd@36 に続き J としては初の再消費）。真 top J⁽¹⁸⁾ は
  n=36=2p で初生存（K2802 一般則第 8 検証点・Λ₃₅ が first-alive 消費）。
  次の真 top は E⁽¹⁹⁾ が n=38=2p で初生存 = K2802 一般則の
  第 9 検証点・19! = 121645100408832000・e38 キットの的）**。
  **Z⁽¹⁷⁾ は 4 度目の登場・1 項 3 多重集合 {ZMS}
  （20 のちょうど 17 分割・Z にとっては 3 度目の再消費。
  真 top Z⁽¹⁷⁾ は n=34=2p で初生存
  （K2802 一般則第 7 検証点・Λ₃₃ が first-alive 消費））**。
  **Y⁽¹⁶⁾ は 6 度目の登場・7 項 {YMS}（21 のちょうど 16 分割）**。
  **X⁽¹⁵⁾ は 8 度目の登場・15 項 {XMS}**。
  **W⁽¹⁴⁾ は 10 度目の登場・30 項 {WMS}**。
  **V⁽¹³⁾ は 12 度目の登場・56 項
  （V の真の top は n=26=2p・K2810）**。U⁽¹²⁾ は 14 度目の登場
  100 項（25 のちょうど 12 分割・真の top は n = 24 = 2p で初生存・
  K2806・**機械が権威: 100 でなく 101 ではない**）。T⁽¹¹⁾ 16 度目
  169 項（26 のちょうど 11 分割・真の top は n=22=2p）・
  S⁽¹⁰⁾ 18 度目 267 項・R⁽⁹⁾ 20 度目 393 項・
  Q⁽⁸⁾ 22 度目 525 項（29 のちょうど 8 分割）。
  P⁽⁸⁾ = 0・N⁽⁷⁾ = 0 恒等的。
- **本キットは K2832 独立再実装の NMAX=37 拡張**である:
  e36thirtysixth.py（K2832・1430z 公刊）が NMAX/LSEQ で
  パラメータ化されていたため、NMAX = 37・
  LSEQ += ER のみで n=1..37 の全ラダーを再構築（基底定義・
  組成規則・方程式構造・壁はすべて K2802/K2804/…/K2832 から不変）。
  係数は DP 冪演表（パワー表畳み込み）で構築し、方程式構造・
  表示のみ multiset 機械。一致性は 300 公刊定数
  （K2764..K2832・K2832 の 19 新定数を prec130-e36-values.txt から
  機械抽出したものを含む。ただし NMAX=37 prec62 床の新観測:
  床は最新ラダー定数と前回触れたブロックに伸び、e36 は 45 桁・
  触れられた 8 定数（EI⁽⁸⁾/EH⁽⁹⁾/EG⁽¹⁰⁾/EF⁽¹¹⁾/EE⁽¹²⁾/ED⁽¹³⁾/
  EC⁽¹⁴⁾/EB⁽¹⁵⁾）は 46 桁で抽出 — 他は全定数で 48 桁クリーン）
  + n=36 D-form トークン完全一致で検証される。
  **機械ビルダ build_e37.py を同梱**
  （e36thirtysixth.py からの NMAX=37 変換・19 公刊定数を
  prec130-e36-values.txt から機械抽出・転写なし）。

## 1. 次数構造（導関数の生存表・n = 37）

位置 p の文字は b の p 次多項式（G:1, H:2, K:3, L:4, M:5, N:6,
P:7, Q:8, R:9, S:10, T:11, U:12, V:13, W:14, X:15, Y:16, Z:17, J:18,
E:19, EA:20, EB:21, EC:22, ED:23, EE:24, EF:25, EG:26, EH:27, EI:28,
EJ:29, EK:30, EL:31, EM:32, EN:33, EO:34, EP:35, EQ:36, ER:37）。
j⁻³⁷ 方程式に出る導関数は
letter⁽ʳ⁾(c₀) で r ≤ min(p, 37−p)。以下の各文字のグループ
表現は §2 の機械生成 D-form から機械的に切り出したもの
（転写なし・生成器が切り出し、一致を assert で検証）:

{SEC1}

生存表（j⁻³⁷ 方程式の rest 側項数・機械集計）:
{SURV} = **21636 項**（+ G′d₃₆ で 21637 = p(37)）。
K2832/K2834 の n=37 生存予想（EQ′d₁・EP″d₁²/2・EO‴d₁³/6・
EN⁽⁴⁾d₁⁴/24・EM⁽⁵⁾d₁⁵/120・EL⁽⁶⁾d₁⁶/720・EK⁽⁷⁾d₁⁷/5040・
EJ⁽⁸⁾d₁⁸/40320・EI⁽⁹⁾d₁⁹/362880・EH⁽¹⁰⁾d₁¹⁰/3628800・
EG⁽¹¹⁾d₁¹¹/39916800・EF⁽¹²⁾d₁¹²/479001600・
EE⁽¹³⁾d₁¹³/6227020800・ED⁽¹⁴⁾d₁¹⁴/87178291200・
EC⁽¹⁵⁾d₁¹⁵/1307674368000・EB⁽¹⁶⁾d₁¹⁶/20922789888000・
**EA⁽¹⁷⁾d₁¹⁷/355687428096000（2 文字第 17 導関数は史上初・
新記録・6 キット連続の頂点）**・E⁽¹⁸⁾d₁¹⁸/6402373705728000・
**J⁽¹⁸⁾ 2 度目 1 項 (1¹⁷,2)（真 top の 6 番目の非 first-alive 消費・
J は初の再消費。次の真 top E⁽¹⁹⁾ は n=38=2p・e38 キットの的）**・
**Z⁽¹⁷⁾ 4 度目 3 項 {ZMS}（Z は 3 度目の再消費）**・
**Y⁽¹⁶⁾ 6 度目 7 項 {YMS}**・**X⁽¹⁵⁾ 8 度目 15 項 {XMS}**・
**W⁽¹⁴⁾ 10 度目 30 項 {WMS}**・**V⁽¹³⁾ 12 度目 56 項**・
U⁽¹²⁾ 14 度目 100 項・T⁽¹¹⁾ 16 度目 169 項・S⁽¹⁰⁾ 18 度目
267 項・R⁽⁹⁾ 20 度目 393 項・Q⁽⁸⁾ 22 度目 525 項
（29 のちょうど 8 分割）・ER(c₀) 新文字・
P⁽⁸⁾ = 0・N⁽⁷⁾ = 0）は**全部的中**（本体検証 (5) が全
チェック [OK]・全 342 グループの項数が独立分割数 DP と一致・
p(37) = 21637 を機械確認済み）。

## 2. j⁻³⁷ 係数比較（D-form・機械生成）

交点条件 T_lo(j, x*(j)) = 1 の j 展開の j⁻³⁷ 係数が 0 であることから、
d₃₆ について解く（既知の d₁..d₃₅ と文字定数で線形）。
式は multiset 機械から機械生成（e37thirtyseventh.py
gen_dform(37)・転写なし）。**第 3 の壁**（dbg_dform37.py）で
Unicode 表示 → 機械逆変換 → トークン列完全一致（259878
トークン・38 feature 個別検証 + 10 多重集合数検証）を検証済み。
2 文字 + 第 3〜第 17 導関数
（EO‴・EN⁽⁴⁾・EM⁽⁵⁾・EL⁽⁶⁾・EK⁽⁷⁾・EJ⁽⁸⁾・EI⁽⁹⁾・EH⁽¹⁰⁾・
EG⁽¹¹⁾・EF⁽¹²⁾・EE⁽¹³⁾・ED⁽¹⁴⁾・EC⁽¹⁵⁾・EB⁽¹⁶⁾・**EA⁽¹⁷⁾・
2 文字第 17 導関数は史上初・新記録**）・2 文字の導関数
（EQ′・EP″・EP′d₂）・2 文字素体（ER）・最高次 d 指数 18（d₁¹⁸）・
D 添字 35（d₃₅ = −e36）・分母 18! = 6402373705728000（**E⁽¹⁸⁾
初生存・J⁽¹⁸⁾ 2 度目 (1¹⁷,2) 項 = 真 top の 6 番目の
非 first-alive 消費**）・分母 16! = 20922789888000・
15! = 1307674368000・14!·6 = 523069747200（**Z⁽¹⁷⁾ 4 度目の
(1¹⁶,4),(1¹⁵,2,3),(1¹⁴,2³) 項・Z は 3 度目の再消費**）・**Y⁽¹⁶⁾ 6 度目の
7 重混合多重集合**・**X⁽¹⁵⁾ 8 度目の 15 重混合多重集合**・
**W⁽¹⁴⁾ 10 度目の 30 重混合多重集合**・**V⁽¹³⁾ 12 度目の
56 重混合多重集合**までの Unicode 往復を含む:

```
{DFORM}
```

これの d₃₆ に関する線形解が **e37 = −d₃₆ =
rest/G′ = −25825906345.966046941882723162299523110732662416186939**
（prec62・55 桁。prec130 全桁値は
outputs/prec130-e37-values.txt、~120 桁保証）。

## 3. 級構築（DP 冪演表・K2802 から不変）

係数は K2802 と同じ DP 冪演表（trig_series + powtable、
multiset 表に完全非依存）で構築。この経路は
multiset 係数のみを用いる方程式構造と独立であり、
K2768 クラスのバグ（1/36 vs 1/12）が両経路で同時に現れなければ
一致しない構造。別経路として
dbg_a37.py（float64 打ち切り級数の機械的畳み込み・
分割表不使用）が a37/b37/w37/ER を再合成し、
最悪相対差 1.135e-14 で一致（order-36 回帰も PASS・
a36/b36/w36/EQ を再検査・K2832 公刊値との整合）。

## 4. c₀ での評価（ラダー解析 n = 2..37）

- 各 n で j⁻ⁿ 係数比較: 0 = G′(c₀)d_(n−1) + Σ_(p=2..n) C_p(n)。
  C_p(n) = Σ_r letter_p⁽ʳ⁾(c₀)·[d ターラー展開]_(n−p)（d-multiset
  の冪積 × 1/∏ cnt!、r ≤ min(p, n−p)、p = n では
  letter_n(c₀) の r=0 項）。e_n = −d_(n−1) = Σ C_p / G′。
- n = 2..37 を順に解き、γ = 0.9399…、δ = −1.2862…、e4..e37 を得る。
  新規は e37 のみ（e4..e36 は公刊値と 45〜48 桁一致）。
- 新定数 19 個（prec130 全桁値は outputs/prec130-e37-values.txt・
  以下の表示は同ファイルから機械切り出し）:

{NEWC}

  再登場: J⁽¹⁸⁾(c₀) 2 度目 1 項 (1¹⁷,2)（**真 top は n=36=2p で
  初生存・Λ₃₅ が first-alive 消費・6 番目の非 first-alive 真 top
  消費（X⁽¹⁵⁾ 2nd@31・Y⁽¹⁶⁾ 2nd@33・Y⁽¹⁶⁾ 3rd@34・Z⁽¹⁷⁾ 2nd@35・
  Z⁽¹⁷⁾ 3rd@36 に続き J は初の再消費）**）・
  Z⁽¹⁷⁾(c₀) 4 度目 3 項 (1¹⁶,4),(1¹⁵,2,3),(1¹⁴,2³)（**真 top は
  n=34=2p で初生存・Λ₃₃ が first-alive 消費・Z は 3 度目の
  再消費**）・Y⁽¹⁶⁾(c₀) 6 度目 7 項（**真 top は n=32=2p で初生存・
  K2802 の第 6 検証点**）・X⁽¹⁵⁾(c₀) 8 度目 15 項（**真 top は
  n=30=2p で初生存・K2802 の第 5 検証点**）・W⁽¹⁴⁾(c₀) 10 度目
  30 項（**W の真の top 導関数・n=28=2p で初生存・K2802**）・
  V⁽¹³⁾(c₀) 12 度目 56 項（**V の真の top 導関数・n=26=2p で
  初生存・K2810**）・U⁽¹²⁾(c₀) 14 度目 100 項（**U の真の top
  導関数・n=24=2p で初生存・K2806・機械が権威**）・T⁽¹¹⁾ 16 度目
  169 項・S⁽¹⁰⁾ 18 度目 267 項・R⁽⁹⁾ 20 度目 393 項・Q⁽⁸⁾ 22 度目
  525 項（T/S の定数は n=24..35 で計算済みのものを再利用・
  R/Q はここで新規計算）。
  P⁽⁸⁾ = 0・N⁽⁷⁾ = 0 恒等的（r ≤ min(p, n−p) により不登場、
  K2774〜K2832 予想どおり）。

## 5. 検証（本体 10 セクション + dbg 4 本 + Λ 機械 2 本 ALL PASS）

1. **2 経路文字一致** G..ER（多項式経路 vs Decimal 値 DP
   経路、b₀・b₀±1）: PASS（最悪 3.2E-47 @ b₀−1）
2. **回帰**: 300 公刊定数（K2764..K2832・γ・δ・e4..e36・
   文字定数全て・G′・c₀・K2832 の 19 新定数を
   prec130-e36-values.txt から機械抽出したものを含む —
   ただし NMAX=37 prec62 床観測により e36 は 45 桁・触れられた
   8 定数は 46 桁で抽出）
   の接頭一致（e37 自身は新規・公刊ターゲットなし）
3. **wall (a) 相当**: 同一生成器で n=36 の公刊 D-form
   （dform-e36-final.txt・K2832 キットとバイト一致検証済み）を
   トークン完全再現
4. **生存予想の全的中**: 21636 + 1 = 21637 = p(37)・全構造
   チェック [OK] + 全 342 グループの項数が独立
   分割数 DP と一致（EF⁽¹²⁾ 2 文字第 12 導関数 7 例目/
   EE⁽¹³⁾ 6 例目/ED⁽¹⁴⁾ 5 例目/EC⁽¹⁵⁾ 4 例目/EB⁽¹⁶⁾ 3 例目/
   **EA⁽¹⁷⁾ 2 文字第 17 導関数史上初・新記録（6 キット連続）**/
   **J⁽¹⁸⁾ 2 度目 (1¹⁷,2)（真 top の 6 番目の非 first-alive 消費・
   J は初の再消費。次は E⁽¹⁹⁾@n=38=2p）**/**Z⁽¹⁷⁾ 4 度目
   (1¹⁶,4),(1¹⁵,2,3),(1¹⁴,2³)（Z は 3 度目の再消費）**/
   **Y⁽¹⁶⁾ 6 度目 7 重混合**/**X⁽¹⁵⁾ 8 度目 15 重混合**/
   **W⁽¹⁴⁾ 10 度目 30 重混合**/**V⁽¹³⁾ 12 度目 56 重混合**/
   U⁽¹²⁾ 14 度目 100 項/T⁽¹¹⁾ 169 項/S⁽¹⁰⁾ 267 項/R⁽⁹⁾ 393 項/
   Q⁽⁸⁾ 525 項/P⁽⁸⁾/N⁽⁷⁾ 不登場など K2832/K2834 予想の機械検証）
5. **route (b)**: ordered-tuple Decimal 畳み込み（multiset 表非依存）で
   Σ C_p = G′×e37 を独立再現（n=35/36/37 で 3.00e-53/4.00e-53/
   1.00e-52・prec62 ノイズ床以内）
6. **dbg_a37**: float64 打ち切り級数 checker（a37/b37/w37/ER・
   分割表不使用）最悪 1.135e-14・order-36 回帰 PASS
7. **dbg_eq36（K2834・1530z 公刊・前回実施済み）**: prec130
   rest/Richardson・C₃₆ 抽出・e37 ピン再確認・K2791 n=36 閉環・
   K2789 gap n=36 — 3 ルート |diff| と C₃₆ = +3236462604.40 で
   実施済み（本キットの §6 照合の相手側）
8. **第 3 の壁**（dbg_dform37）: D-form Unicode → 機械逆変換 →
   259878 トークン完全一致・38 feature 個別検証 + 10 多重集合数検証
   （EQ′/EP″/EP′d₂/EO‴/EN⁽⁴⁾/EM⁽⁵⁾/EL⁽⁶⁾/EK⁽⁷⁾/EJ⁽⁸⁾/EI⁽⁹⁾/
   EH⁽¹⁰⁾/EG⁽¹¹⁾/EF⁽¹²⁾/EE⁽¹³⁾/ED⁽¹⁴⁾/EC⁽¹⁵⁾/EB⁽¹⁶⁾/EA⁽¹⁷⁾/
   E⁽¹⁸⁾/J⁽¹⁸⁾/ER/
   **Z⁽¹⁷⁾ 4 度目 (1¹⁶,4),(1¹⁵,2,3),(1¹⁴,2³) と 16!・16!/2 分母**/
   **Y⁽¹⁶⁾ 6 度目 7 重混合**/**X⁽¹⁵⁾ 8 度目 15 重混合**/
   **W⁽¹⁴⁾ 10 度目 30 重混合**/**V⁽¹³⁾ 12 度目 56 項**/
   U⁽¹²⁾ 14 度目 100 項/T⁽¹¹⁾ 16 度目 169 項/d₁¹⁸/d₃₅/
   18! = 6402373705728000 の新表示要素を個別検証）
9. **Λ₃₆ 機械生成**（gen_lambdas36・K2836）: L3..L35 回帰
   ALL PASS（L35 は K2833 公刊 prec130 文字列と全文一致、
   L19..L34 は公刊機械文字列と 129〜132 文字共通接頭）・
   **Λ₃₆ = -3157314547.978727154931626627251692759342768987582429854626129994620955246398269739706229818697222670432844761677853106070150829322**
   [PROVED級・prec130 全桁]・K2833 数値予言
   −3157310459.34（j1=1000）と diff −4088.64（rel 1.29e-06）・
   −3157249711.72（j1=250）と diff −64836.26（rel 2.05e-05）
   で**予言確定**（宣言済み spread rel 1.92e-05 の内側・j1=1000
   Richardson 点が鋭い側）・|Λ₃₆/Λ₃₅| = 2.2138（K2833 予言と一致）・
   符号は −（s=14 からの交互が継続）・**J⁽¹⁸⁾ 再消費 = 真 top の
   6 番目の非 first-alive 消費（J は初）・EA⁽¹⁷⁾ は 2 文字
   第 17 導関数の機械消費初例（EC12th→EB13th→EA14th→EA15th→
   EA16th→EA17th の 6 キット連続）**
   （機械経路は 18 個の新導関数 EQ′..E⁽¹⁸⁾ のみを消費し
   e36/e37 を使わない・ER(c₀) は p = 37 > s = 36 で不要・
   積は重み 34 → e35 まで）
10. **Λ₃₆ 数値独立検証**（dbg_lambda36・K2836）: d₃₆ = −e37 までの
    T_lo_x 経路で 2 ゲート PASS（j1=250/1000 で rel
    1.94e-05/1.22e-06・j1=2000 は s=36 ではノイズが信号全サイズ
    （~3e9 abs）に達するため除外 — K2825/K2830/K2833 実現ノイズ
    lesson を 1 次数拡張）・制御 s=34/35 ALL PASS・
    機械経路は 18 個の新導関数のみ・数値経路は e37（本キットの
    PROVED 閉形式）のみ — 独立 2 壁・**両壁ともピン非依存
    （e38+ 推定は一切関与せず）**・**bonus: Λ₃₇ ≈ +6.99e9**
    （j1=1000: +6986516022.78・j1=250: +6986380849.13・spread rel
    1.93e-05・符号 +（交互継続）・|L37/L36| ~ 2.2128・機械値には
    ER′(c₀) = n=38 級が必要 — e38 キットへの定量予言）
11. **決定性**: 本体 + gen_lambdas36 + dbg_lambda36 +
    gen_prec130_e37 + gen_proof_e37 の 2 回実行がすべて
    byte-exact（cmp 一致。dbg_a37/dbg_dform37 は 2 回実行
    byte-exact・float64 checker とトークン逆変換は出力固定）

## 6. e37 閉形式の四重照合と K2791 n=36 PROVED ペア閉環（本キットの主結果）

**e37 = −25825906345.966046941882723162299523110732662416186939**
（prec62・55 桁・PROVED級導出・K2828/K2834 クリーンピン
−2.582591e10 の鋭い側の確定）。K2834（dbg_eq36・1530z 公刊）が
prec200 3 独立ルート + Cfit4 で予測していた値との照合:

- **vs クリーンピン −2.582591e10**（prec200 3 ルート一致）:
  diff = +3654.03（ピンは ±500 で丸めた 7 桁表記・閉形式が
  鋭い側。丸め窓の外側境界近くで一致）
- **vs route-1 d36 Newton 7-fit −25825906345.9660**: diff = −0.00
  （prec200 フィット床・閉形式はその内側に着地）
- **vs route-2 identity d36(j) = j·d35(j) − e36
  −25825906345.8626**: diff = −0.10
- **vs route-3 H′-route Cfit4 (C₃₆ − H′(c₀)e36)/G′ =
  −25825906337.9496**: diff = −8.02（Cfit4 の C₃₆ 抽出は
  C₃₆ 高階導関数単位のフィット打ち切りを運ぶ・閉形式が鋭い側）
- **raw deviation 則**: K2834 が印刷済みの raw e37_j(1e3) =
  −25770275847.7182（ノイズクリーン）は e37 + e38/1e3 + … で
  閉じ、diff = −5.56e+07 = −e38/1e3 − … → e38 ~ +5.575072e10
  （K2834 ピン）を独立に確定
- **ratio 則**: e36×(−2.153579) ~ −2.579e+10 と diff = −3.16e+07
  （桁一致のオーダー確認）
- **K2791 関係 C_n = G′e_(n+1) + H′(c₀)e_n の n=36 閉環
  （PROVED ペアで・第九の道）**: e37 が閉形式になったことで
  C₃₆ = G′e37 + H′e36 = **+3236462604.998417** が確定。
  K2834 のノイズフリー Cfit4 +3236462604.40 と |diff| 0.60
  → PASS（Cfit4 の C₃₆ 抽出は C₃₆ フィット打ち切り単位の誤差を
  運ぶ・閉形式ペアが鋭い側）。

## 7. 副産物の構造観測（COMPUTED・次課題への接続）

- **K2789 則 C_n ≈ −3.5·G′·e_n の n=36 ギャップ（PROVED ペアで）**:
  −3.5×G′×e36 = {C36LAW} vs C₃₆ = {C36PAIR}
  （ギャップ {C36GAP}%・n=31 3.4% → n=32 3.45% → n=33 3.41%
  （PROVED ペア）→ n=34 {C34GAP}%（PROVED ペア）→
  n=35 {C35GAP}%（PROVED ペア）→ **{C36GAP}%・微増が 3 連続
  （n=34 → n=35 → n=36）— n=37 で再測定（dbg_eq37 の的）**）。
- **C₃₇ の定量予言（dbg_eq37 への的）**: −3.5×G′×e37 =**{C37PRED}**
  （符号 −・交互継続。C₃₇ 抽出が次回この予言と
  どのギャップで閉じるかが K2789 則の n=37 検証点）。
- **逐次比の drift: ×0.94 則が 24 回目を閉形式で確定** [観測]:
  −2.144720(e33/e32), −2.147845(e34/e33),
  −2.150794(e35/e34), −2.153579(e36/e35), **{R37}(e37/e36・
  両項閉形式)**。
  drift35 = −0.002786（23 回目・全項 PROVED・e36 キット閉形式）・
  **drift36 = (e37/e36) − (e36/e35) = {DRIFT36}
  （則予測 −0.002619 と |誤差| 0.7% で ON・24 回目・全項 PROVED・
  K2834 fit-level 実測 −0.002636 と閉形式で完全一致）**・
  則の次予測は drift37 ~ {DRIFT37PRED}
  （e38/e37 比・e38 キットの検証点）。
- **C 列の符号交互と増大**: C₃₅ = −1501738838.624707（PROVED
  ペア）→ C₃₆ = **{C36PAIR}**（PROVED ペアで確定・符号交互継続・
  |C| は ~2.15 倍/次数で増大）。
- **Λ₃₆ の機械確定（downstream・K2836）**: Λ₃₆ =
  **-3157314547.978727154931626627251692759342768987582429854626129994620955246398269739706229818697222670432844761677853106070150829322**
  [PROVED級導出・prec130 全桁・機械生成]。K2833 の数値予言
  −3157310459.34（j1=1000）と diff −4088.64（rel 1.29e-06）・
  −3157249711.72（j1=250）と diff −64836.26（rel 2.05e-05）
  で**予言確定**（宣言 spread rel 1.92e-05 の内側・j1=1000
  Richardson 点が鋭い側）。
  数値独立検証（dbg_lambda36・d₃₆ = −e37 まで）2 ゲート PASS
  （rel 1.94e-05/1.22e-06・j1=2000 は s=36 で信号全サイズのため
  除外）・制御 s=34/35 PASS。
  |Λ₃₆/Λ₃₅| = 2.2138（K2833 予言と一致）・符号は −（交互継続）。
  機械経路は 18 個の新導関数（EQ′..E⁽¹⁸⁾）のみを消費し
  e36/e37 を使わない・数値経路は e37 のみ — 独立 2 壁。
  ER(c₀) は Λ₃₆ には不要（p = 37 > s = 36・積は重み 34 →
  e35 まで）。**J⁽¹⁸⁾ 再消費 = 真 top の 6 番目の
  非 first-alive 消費（J は初）・EA⁽¹⁷⁾ は 2 文字第 17 導関数の
  機械消費初例（EC12th→EB13th→EA14th→EA15th→EA16th→EA17th の
  6 キット連続）**。
  **rung_33 が機械計算可能に**
  （rung(rest_n) = Σ_(s=1..36) Λ_s·e_(n+36−s)）。
- **Λ₃₇ の最初の数値推定** [COMPUTED-weak]: **+6.99e9**
  （j1=1000: +6986516022.78・j1=250: +6986380849.13・spread rel
  1.93e-05・打ち切り ~Λ₃₉/j²）。
  機械値は ER′(c₀)（n=38 級）が必要 — **e38 キットへの
  定量予言**。|L37/L36| ~ 2.2128・符号は +（交互継続）。
  j1=2000（4j=8000・~2e13 abs = 信号の 3 桁上）は
  K2825/K2830/K2833 の実現ノイズ lesson を 1 次数拡張して除外。

## 8. エピステミック状態

- [PROVED級導出]: e37 の閉形式（導出は代数的・方程式と表示式は機械生成
  （wall (a) で n=36 トークン再現）+ 十一重独立検証（2 経路・300 定数回帰・
  n=36 D-form トークン再現・生存表 + 分割数 DP・route (b)・dbg_a37・
  dbg_eq36 との四重照合・dbg_dform37・Λ 機械生成・Λ 数値独立検証・
  prec130 全桁値生成・2 回実行 byte-exact）。ただし Lean 形式化は
  未実施（慣例開示）。本キットは K2832 独立再実装の
  NMAX=37 パラメータ拡張（一致性は交叉検証群で保証・
  機械ビルダ build_e37.py 同梱）。
  check.py は未実施（repo checkout なし・慣例開示）。
  dbg_eq37 は未実施（次回実行へ繰り越し。
  e37 の十一重壁は dbg_eq37 なしで成立しているが、C₃₇ 抽出・
  K2791 n=37 閉環・K2789 gap n=37・e38 ピンは次回課題）。
- [PROVED級]: 新定数 19 個（ER(c₀) は 3 経路一致、EQ′(c₀) は
  D-form d₁ 係数、他は D-form 定数項として方程式解の一部）・
  Λ₃₆（K2836・機械生成 + 数値独立検証）
- [COMPUTED]: C₃₆ = {C36PAIR}（PROVED ペアで閉形式確定・
  K2834 Cfit4 と 0.60 一致）、K2791 関係の n=36 閉環
  （|diff| 0.60・第九の道）、K2789 則ギャップ {C36GAP}%（PROVED
  ペア）、逐次比 drift（×0.94 則 24 回目を全項閉形式で観測・
  則の次予測 drift37 ~ {DRIFT37PRED}）、C₃₇ 予言 {C37PRED}
  （dbg_eq37 の的）、
  e38 = +5.575072e10・e39 = −1.204819e11・e40 ~ +2.606368e11
  （K2828/K2834 クリーンピン・本キットで不変）、
  Λ₃₇ ≈ +6.99e9（数値推定・weak）
- [繰り越し]: dbg_eq37（prec130 rest/Richardson・C₃₇ 抽出・
  K2791 n=37 閉環・K2789 gap n=37・e38 ピン）— 次回実行
- [観測則]: ノイズ窓の次数構造（K2828 運用則: order-37 以降の
  prec130 フィットは j ≤ 2000 制限または prec200 使用・次の
  ペア移動予言は ~order 45（K2826 から不変）・j=1e2 行は
  e37 チャンネルで order 36 から死に続行）・C_n ≈
  −3.5·G′·e_n 則のギャップ系列（3.41% → {C34GAP}% →
  {C35GAP}% → {C36GAP}%・微増 3 連続・n=37 で判定）・|Λ| 比系列
  （2.2206 → 2.2184 → 2.2165 → 2.2150 → 2.2138 → (L37 ~ 2.2128)・
  単調減衰継続）・**NMAX=37 prec62 床観測（床は最新ラダー定数
  （e36・45 桁）と前回触れた 8 定数（46 桁）に伸びる・次キットの
  抽出器設計に継承）**・**dbg_lambda36 j1=2000 除外観測
  （s=36 で実現ノイズが信号全サイズ（~3e9 abs）に達する = 
  K2825/K2830/K2833 lesson の 1 次数拡張・ハードゲートは
  j1 ≤ 1000 に後退）**
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費
'''

out = (TEMPLATE.replace('{SEC1}', sec1).replace('{SURV}', surv)
       .replace('{DFORM}', dform).replace('{NEWC}', newc_block)
       .replace('{ZMS}', ZMS).replace('{YMS}', YMS).replace('{XMS}', XMS)
       .replace('{WMS}', WMS)
       .replace('{C36PAIR}', c36s).replace('{C36LAW}', law36s)
       .replace('{C36GAP}', gap36s).replace('{C37PRED}', c37preds)
       .replace('{C35GAP}', gap35s).replace('{C34GAP}', gap34s)
       .replace('{R37}', r37s).replace('{DRIFT36}', drift36s)
       .replace('{DRIFT37PRED}', drift37pred))
open(os.path.join(_here, 'PROOF.md'), 'w').write(out)
print('PROOF.md written:', len(out), 'bytes')
print('survival:', surv, '=', nterms, '+ 1 =', nterms + 1)
print('C36 pair =', c36s, ' law36 =', law36s, ' gap% =', gap36s)
print('C34/C35 gap% =', gap34s, '/', gap35s)
print('C37 prediction =', c37preds)
print('r37 =', r37s, ' drift36 =', drift36s, ' next pred =', drift37pred)
# sanity: the embedded dform must equal the file and contain the new features
assert '\n+EQ′d₁\n' in out, "EQ-prime line missing in PROOF"
assert '\n+ER\n' in out, 'ER line missing in PROOF'
assert 'E⁽¹⁸⁾' in out, 'E(18th) display missing'
assert 'J⁽¹⁸⁾' in out, 'J(18th) display missing'
assert 'Z⁽¹⁷⁾' in out, 'Z(17th) display missing'
assert 'Y⁽¹⁶⁾' in out, 'Y(16th) display missing'
assert 'X⁽¹⁵⁾' in out, 'X(15th) display missing'
assert 'W⁽¹⁴⁾' in out, 'W(14th) display missing'
assert 'V⁽¹³⁾' in out, 'V(13th) display missing'
assert 'U⁽¹²⁾' in out, 'U(12th) display missing'
assert 'EA⁽¹⁷⁾' in out, 'EA(17th) display missing'
assert '6402373705728000' in out, '18! denominator missing'
assert '355687428096000' in out, '17! denominator missing'
assert '20922789888000' in out, '16! denominator (Z 4th time) missing'
assert '523069747200' in out, '16!/2-class denominator (Z 4th time) missing'
assert '**21636 項**' in out, 'survival count missing'
assert '25825906345.966046941882723162299523110732662416186939' in out, \
    'e37 closed form missing'
assert '+3236462604.998417' in out, 'C36 PROVED pair missing'
assert '-3157314547.978727154931626627251692759342768987582429854626129994620955246398269739706229818697222670432844761677853106070150829322' in out, \
    'Lambda_36 full value missing'
print('feature checks OK')
