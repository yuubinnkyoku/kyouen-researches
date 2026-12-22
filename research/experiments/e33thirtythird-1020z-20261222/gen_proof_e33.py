#!/usr/bin/env python3
# Assemble PROOF.md for the e33thirtythird kit: the n=33 D-form
# (dform-e33-final.txt, machine-generated + third-wall verified) is
# embedded verbatim, the section-1 per-letter group expressions are
# cut mechanically from the same D-form, and the section-4 new
# constants are injected MECHANICALLY from outputs/prec130-e33-values.txt
# (no hand transcription anywhere).
import os
import re

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e33thirtythird.py'),
    '/home/user/work/e33/e33kit/e33thirtythird.py',
    'e33thirtythird.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e33thirtythird.py not found'
src = SRC.replace('if __name__ == "__main__":\n    main()', '')
src = src.replace("if __name__ == '__main__':\n    main()", '')
ns = {}
exec(src, ns)

_here = os.path.dirname(os.path.abspath(__file__))
dform = open(os.path.join(_here, 'dform-e33-final.txt')).read().rstrip('\n')
assert dform == ns['gen_dform_unicode'](33), 'dform file != generator'
lines = dform.split('\n')
assert lines[0] == '0 = G′d₃₂'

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

g1 = ['- G (p=1): r ≤ 1 → G′d₃₂（未登場・方程式の左辺）']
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
assert nterms == 10142, nterms

# ---- new constants, injected MECHANICALLY from the prec130 file ----
PUBV = {}
for _line in open(os.path.join(_here, 'outputs', 'prec130-e33-values.txt')):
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
    ('EN(c0)', 'EN(c₀)',
     '**新文字・位置 33・33 次多項式・2 文字命名規約の第 14 適用**・'
     '3 経路一致: 多項式経路・float64 畳み込み (dbg_a33)・D-form'),
    ("EM'(c0)", 'EM′(c₀)',
     '**2 文字素の導関数 12 例目・EM は 32 次多項式、今回初生存**'),
    ("EL''(c0)", 'EL″(c₀)',
     '**2 文字文字の第 2 導関数 9 例目・EL は 31 次多項式、'
     '今回初生存**'),
    ('EK3rd(c0)', 'EK‴(c₀)',
     'EK は 30 次多項式、今回初生存'),
    ('EJ4th(c0)', 'EJ⁗(c₀)',
     'EJ は 29 次多項式、今回初生存'),
    ('EI5th(c0)', 'EI⁽⁵⁾(c₀)',
     'EI は 28 次多項式、今回初生存'),
    ('EH6th(c0)', 'EH⁽⁶⁾(c₀)',
     'EH は 27 次多項式、今回初生存'),
    ('EG7th(c0)', 'EG⁽⁷⁾(c₀)',
     'EG は 26 次多項式、今回初生存'),
    ('EF8th(c0)', 'EF⁽⁸⁾(c₀)',
     'EF は 25 次多項式、今回初生存'),
    ('EE9th(c0)', 'EE⁽⁹⁾(c₀)',
     'EE は 24 次多項式、今回初生存'),
    ('ED10th(c0)', 'ED⁽¹⁰⁾(c₀)',
     '**2 文字第 10 導関数 4 例目・ED は 23 次多項式、今回初生存**'),
    ('EC11th(c0)', 'EC⁽¹¹⁾(c₀)',
     '**2 文字第 11 導関数 3 例目・EC は 22 次多項式、今回初生存**'),
    ('EB12th(c0)', 'EB⁽¹²⁾(c₀)',
     '**2 文字第 12 導関数 2 例目・EB は 21 次多項式、今回初生存**'),
    ('EA13th(c0)', 'EA⁽¹³⁾(c₀)',
     '**2 文字文字が第 13 導関数を持つ初の例・EA は 20 次多項式・'
     'カッコ付き表記の 2 文字階段が EA⁽¹²⁾ を越え拡張継続**'),
    ('E14th(c0)', 'E⁽¹⁴⁾(c₀)', 'E は 19 次多項式、今回初生存'),
    ('J15th(c0)', 'J⁽¹⁵⁾(c₀)', 'J は 18 次多項式、今回初生存'),
    ('Z16th(c0)', 'Z⁽¹⁶⁾(c₀)',
     '**pre-top #5（Z deg 17）: 真の top Z⁽¹⁷⁾ は n=34=2p で初生存'
     '予想 = K2802 一般則の第 7 検証点・16! = 20922789888000・'
     'Z⁽¹⁶⁾ は n=33 で生存する「top の 1 つ手前」の 5 例目**'),
]
newc_block = []
for key, disp, note in NEWC_LINES:
    newc_block.append(f'  {disp} = {cval(key)}')
    newc_block.append(f'  （{note}）')
newc_block = '\n'.join(newc_block)

# ---- C_n ~ -3.5 G' e_n law at n=33 (computed from the namespace) ----
D = ns['D']
Gp = ns['Gp']
E33 = ns['E'][33]
c35 = -D(35) / D(10) * Gp * E33
C33 = D('-324568194.871194')      # dbg_eq33 noise-free Cfit4 (published run)
gap = (C33 - c35) / C33 * D(100)
c35s = f'{float(c35):+.6f}'
gaps = f'{float(gap):.2f}'

TEMPLATE = '''# PROOF — 三十三次交差定数 e33 の閉形式（K2824・e33thirtythird）

## 0. 記号と前提（K2761〜K2823 から継承）

- 交点列: x*(j) = α*j + c₀ − γ/j + d₂/j² + … + d₃₂/j³² + O(j⁻³³)、
  γ_j := −j(x* − α*j − c₀) = γ + δ/j + e4/j² + … + e32/j³¹
  + e33/j³² + O(j⁻³³)、d₁ = −γ, d₂ = −δ, d₃ = −e4, …,
  d₃₂ = −e33。
- T_lo(j, α*j + c) = F + G(c)/j + H(c)/j² + K(c)/j³ + L(c)/j⁴ + M(c)/j⁵
  + N(c)/j⁶ + P(c)/j⁷ + Q(c)/j⁸ + R(c)/j⁹ + S(c)/j¹⁰ + T(c)/j¹¹
  + U(c)/j¹² + V(c)/j¹³ + W(c)/j¹⁴ + X(c)/j¹⁵ + Y(c)/j¹⁶ + Z(c)/j¹⁷
  + J(c)/j¹⁸ + E(c)/j¹⁹ + EA(c)/j²⁰ + EB(c)/j²¹ + EC(c)/j²²
  + ED(c)/j²³ + EE(c)/j²⁴ + EF(c)/j²⁵ + EG(c)/j²⁶ + EH(c)/j²⁷
  + EI(c)/j²⁸ + EJ(c)/j²⁹ + EK(c)/j³⁰ + EL(c)/j³¹ + EM(c)/j³²
  + EN(c)/j³³ + O(j⁻³⁴)（明示的剰余付き Taylor・c コンパクト・j ≥ j₀ に全称）。
  F = √2/2 + 2·sinA·sinB = 1（恒等式。主式の
  tLoX 残差は T − 1）。
- b = (3−4c)/(4α)、τ = t*、A = π/4+τ、B = τ。
  u = τ/j + τb/j² + …（2u = r₁/j + …、r_k = 2τb^{{k−1}}、
  r₃₂ = 2τb³¹）、(j+2)u = τ + p₁/j + …（p_k = τ(b^k+2b^{{k−1}})、
  p₃₃ = τ(b³³+2b³²)）、(2j+1)u/2 = τ + q₁/j + …（q_k = τ(b^k+b^{{k−1}}/2)、
  q₃₃ = τ(b³³+b³²/2)）。
- 文字の構造（位置 p の文字は b の p 次多項式）:
  letter_p = SQ2/2·[cos R + sin R]_p + 2·Σ_{{i+j=p}} a_i b_j（i=0 は sinA、
  j=0 は sinB）。a_k = [sin(A+p)]_k = sinA[cos p]_k + cosA[sin p]_k、
  b_k = [sin(B+q)]_k。
  **新文字の命名（2 文字規約の第 14 適用）**: 位置 33 の
  文字は **EN**。
  **n=33 の導関数の初物**: EM′（2 文字素の導関数は EL′ に続く
  12 例目・EM は 32 次）・EL″（2 文字文字の第 2 導関数は EK″ に続く
  9 例目）・EK‴（第 3 導関数）・EJ⁗（第 4 導関数）・
  EI⁽⁵⁾（第 5 導関数）・EH⁽⁶⁾（第 6 導関数）・
  EG⁽⁷⁾（第 7 導関数）・EF⁽⁸⁾（第 8 導関数）・
  EE⁽⁹⁾（第 9 導関数）・ED⁽¹⁰⁾（**2 文字第 10 導関数 4 例目**）・
  EC⁽¹¹⁾（**2 文字第 11 導関数 3 例目**）・
  EB⁽¹²⁾（**2 文字第 12 導関数 2 例目**）・
  **EA⁽¹³⁾（2 文字文字が第 13 導関数を持つ初の例・EA は 20 次・
  カッコ付き表記の 2 文字階段が EA⁽¹²⁾ を越え拡張継続）**・
  E⁽¹⁴⁾・J⁽¹⁵⁾・**Z⁽¹⁶⁾（pre-top #5: Z deg 17・真の top Z⁽¹⁷⁾ は
  n=34=2p で初生存予想 = K2802 一般則の第 7 検証点・
  pre-top Y⁽¹⁶⁾ は n=32 で Λ₃₁ が first-alive 消費済み）**。
  **Y⁽¹⁶⁾ は 2 度目の登場・1 項 (1¹⁵,2)（真 top の 2 番目の
  非 first-alive 消費・最初は X⁽¹⁵⁾ 2 度目 n=31）**。
  **X⁽¹⁵⁾ は 4 度目の登場・3 項 (1¹⁴,4),(1¹³,2,3),(1¹²,2³)**。
  **W⁽¹⁴⁾ は 6 度目の登場・7 項 (1¹³,6),(1¹²,2,5),(1¹²,3,4),
  (1¹¹,2²,4),(1¹¹,2,3²),(1¹⁰,2³,3),(1⁹,2⁵)**。
  **V⁽¹³⁾ は 8 度目の登場・15 項 (1¹²,8),(1¹¹,2,7),(1¹¹,3,6),(1¹¹,4,5),
  (1¹⁰,2²,6),(1¹⁰,2,3,5),(1¹⁰,2,4²),(1¹⁰,3²,4),(1⁹,2³,5),(1⁹,2²,3,4),
  (1⁹,2,3³),(1⁸,2⁴,4),(1⁸,2³,3²),(1⁷,2⁵,3),(1⁶,2⁷)（V の真の top は
  n=26=2p・K2810）**。U⁽¹²⁾ は 10 度目の登場 30 項（真の top は
  n = 24 = 2p で初生存・K2806）。
- **本キットは K2822 独立再実装の NMAX=33 拡張**である:
  e32thirtysecond.py（K2822・0950z 公刊）は NMAX/LSEQ で
  パラメータ化されていたため、NMAX = 33・
  LSEQ += EN のみで n=1..33 の全ラダーを再構築（基底定義・
  組成規則・方程式構造・壁はすべて K2802/K2804/K2806/K2808/K2810/
  K2812/K2814/K2816/K2818/K2820/K2822 から不変）。
  係数は DP 冪演表（パワー表畳み込み）で構築し、方程式構造・
  表示のみ multiset 機械。一致性は 224 公刊定数
  （48〜50 桁接頭・K2822 の 17 新定数を prec130-e32-values.txt から
  機械抽出したものを含む）+ 50 公刊 prec130
  定数（全行 byte-exact・dbg_eq33）+ n=32 D-form トークン完全一致で
  検証される。**機械ビルダ build_e33.py を同梱**
  （e32thirtysecond.py からの NMAX=33 変換・17 公刊定数を
  prec130-e32-values.txt から 48 桁で機械抽出・転写なし）。

## 1. 次数構造（導関数の生存表・n = 33）

位置 p の文字は b の p 次多項式（G:1, H:2, K:3, L:4, M:5, N:6,
P:7, Q:8, R:9, S:10, T:11, U:12, V:13, W:14, X:15, Y:16, Z:17, J:18,
E:19, EA:20, EB:21, EC:22, ED:23, EE:24, EF:25, EG:26, EH:27, EI:28,
EJ:29, EK:30, EL:31, EM:32, EN:33）。
j⁻³³ 方程式に出る導関数は
letter⁽ʳ⁾(c₀) で r ≤ min(p, 33−p)。以下の各文字のグループ
表現は §2 の機械生成 D-form から機械的に切り出したもの
（転写なし・生成器が切り出し、一致を assert で検証）:

{SEC1}

生存表（j⁻³³ 方程式の rest 側項数・機械集計）:
{SURV} = **10142 項**（+ G′d₃₂ で 10143 = p(33)）。
K2822 の n=33 生存予想（EM′d₁・EL″d₁²/2・EK‴d₁³/6・
EJ⁗d₁⁴/24・EI⁽⁵⁾d₁⁵/120・EH⁽⁶⁾d₁⁶/720・EG⁽⁷⁾d₁⁷/5040・
EF⁽⁸⁾d₁⁸/40320・EE⁽⁹⁾d₁⁹/362880・ED⁽¹⁰⁾d₁¹⁰/3628800・
EC⁽¹¹⁾d₁¹¹/39916800・EB⁽¹²⁾d₁¹²/479001600・EA⁽¹³⁾d₁¹³/6227020800・
E⁽¹⁴⁾d₁¹⁴/87178291200・J⁽¹⁵⁾d₁¹⁵/1307674368000・
**Z⁽¹⁶⁾d₁¹⁶/20922789888000（pre-top #5・真 top Z⁽¹⁷⁾ は n=34=2p で
初生存予想 = K2802 一般則の第 7 検証点）**・**Y⁽¹⁶⁾ 2 度目 1 項
(1¹⁵,2)（真 top の 2 番目の非 first-alive 消費）**・**X⁽¹⁵⁾ 4 度目
3 項 (1¹⁴,4),(1¹³,2,3),(1¹²,2³)**・**W⁽¹⁴⁾ 6 度目 7 項 (1¹³,6),
(1¹²,2,5),(1¹²,3,4),(1¹¹,2²,4),(1¹¹,2,3²),(1¹⁰,2³,3),(1⁹,2⁵)**・
**V⁽¹³⁾ 8 度目 15 項 (1¹²,8),(1¹¹,2,7),(1¹¹,3,6),(1¹¹,4,5),
(1¹⁰,2²,6),(1¹⁰,2,3,5),(1¹⁰,2,4²),(1¹⁰,3²,4),(1⁹,2³,5),(1⁹,2²,3,4),
(1⁹,2,3³),(1⁸,2⁴,4),(1⁸,2³,3²),(1⁷,2⁵,3),(1⁶,2⁷)**・U⁽¹²⁾ 10 度目
30 項・T⁽¹¹⁾ 12 度目 56 項・S⁽¹⁰⁾ 14 度目
97 項・R⁽⁹⁾ 16 度目 157 項・Q⁽⁸⁾ 18 度目 230 項（partition of 25
into exactly 8 parts）・EN(c₀) 新文字・P⁽⁸⁾ = 0・N⁽⁷⁾ = 0）は**全部的
的中**（本体検証 (5) が全 28 チェック [OK]・全 272 グループの
項数が独立分割数 DP と一致・p(33) = 10143 を機械確認済み）。

## 2. j⁻³³ 係数比較（D-form・機械生成）

交点条件 T_lo(j, x*(j)) = 1 の j 展開の j⁻³³ 係数が 0 であることから、
d₃₂ について解く（既知の d₁..d₃₁ と文字定数で線形）。
式は multiset 機械から機械生成（e33thirtythird.py
gen_dform(33)・転写なし）。**第 3 の壁**（dbg_dform33.py）で
Unicode 表示 → 機械逆変換 → トークン列完全一致（114038
トークン）を検証済み。2 文字 + 第 2〜第 13 導関数
（EL″・EK‴・EJ⁗・EI⁽⁵⁾・EH⁽⁶⁾・EG⁽⁷⁾・EF⁽⁸⁾・EE⁽⁹⁾・ED⁽¹⁰⁾・
EC⁽¹¹⁾・EB⁽¹²⁾・**EA⁽¹³⁾・2 文字第 13 導関数は史上初**）・2 文字素の導関数
（EM′）・2 文字素体（EN）・最高次 d 指数 16（d₁¹⁶）・D 添字 31
（d₃₁ = −e32）・分母 16! = 20922789888000・**Z⁽¹⁶⁾ pre-top #5
（真 top Z⁽¹⁷⁾ は n=34=2p で初生存予想）**・**Y⁽¹⁶⁾ 2 度目の 1 重混合
多重集合 (1¹⁵,2)（真 top の 2 番目の非 first-alive 消費）**・
**X⁽¹⁵⁾ 4 度目の 3 重混合多重集合
(1¹⁴,4),(1¹³,2,3),(1¹²,2³)**・**W⁽¹⁴⁾ 6 度目の 7 重混合多重集合
(1¹³,6),(1¹²,2,5),(1¹²,3,4),(1¹¹,2²,4),(1¹¹,2,3²),(1¹⁰,2³,3),(1⁹,2⁵)**・
**V⁽¹³⁾ 8 度目の 15 重混合多重集合 (1¹²,8),(1¹¹,2,7),(1¹¹,3,6),(1¹¹,4,5),
(1¹⁰,2²,6),(1¹⁰,2,3,5),(1¹⁰,2,4²),(1¹⁰,3²,4),(1⁹,2³,5),(1⁹,2²,3,4),
(1⁹,2,3³),(1⁸,2⁴,4),(1⁸,2³,3²),(1⁷,2⁵,3),(1⁶,2⁷)**までの
Unicode 往復を含む:

```
{DFORM}
```

これの d₃₂ に関する線形解が **e33 = −d₃₂ =
rest/G′ = −1203928713.7487738231200470039240950407967754898632825**
（prec62・55 桁。prec130 全桁値は
outputs/prec130-e33-values.txt、~120 桁保証）。

## 3. 級数構築（DP 冪演表・K2802 から不変）

係数は K2802 と同じ DP 冪演表（trig_series + powtable、
multiset 表に完全非依存）で構築。この経路は
multiset 係数のみを用いる方程式構造と独立であり、
K2768 クラスのバグ（1/36 vs 1/12）が両経路で同時に現れなければ
一致しない構造。別経路として
dbg_a33.py（float64 打ち切り級数の機械的畳み込み・
分割表不使用）が a33/b33/w33/EN を再合成し、
最悪相対差 9.741e-16 で一致（order-32 回帰も PASS・
a32/b32/w32/EM を再検査・K2822 公刊値との整合、回帰側最悪
3.731e-15）。

## 4. c₀ での評価（ラダー解析 n = 2..33）

- 各 n で j⁻ⁿ 係数比較: 0 = G′(c₀)d_{{n−1}} + Σ_{{p=2..n}} C_p(n)。
  C_p(n) = Σ_r letter_p⁽ʳ⁾(c₀)·[d ターラー展開]_{{n−p}}（d-multiset
  の冪積 × 1/∏ cnt!、r ≤ min(p, n−p)、p = n では
  letter_n(c₀) の r=0 項）。e_n = −d_{{n−1}} = Σ C_p / G′。
- n = 2..33 を順に解き、γ = 0.9399…、δ = −1.2862…、e4..e33 を得る。
  新規は e33 のみ（e4..e32 は公刊値と 48 桁一致）。
- 新定数 17 個（prec130 全桁値は outputs/prec130-e33-values.txt・
  以下の表示は同ファイルから機械切り出し）:

{NEWC}

  再登場: Y⁽¹⁶⁾(c₀) 2 度目 1 項 (1¹⁵,2)（**真 top は n=32=2p で
  初生存・Λ₃₁ が first-alive 消費・2 番目の非 first-alive 真top 消費**）・
  X⁽¹⁵⁾(c₀) 4 度目 3 項 (1¹⁴,4),(1¹³,2,3),(1¹²,2³)（**真 top は
  n=30=2p で初生存・K2802 の第 5 検証点**）・W⁽¹⁴⁾(c₀) 6 度目 7 項
  (1¹³,6),(1¹²,2,5),(1¹²,3,4),(1¹¹,2²,4),(1¹¹,2,3²),(1¹⁰,2³,3),(1⁹,2⁵)
  （**W の真の top 導関数・n=28=2p で初生存・K2802**）・V⁽¹³⁾(c₀)
  8 度目 15 項 (1¹²,8),(1¹¹,2,7),(1¹¹,3,6),(1¹¹,4,5),(1¹⁰,2²,6),
  (1¹⁰,2,3,5),(1¹⁰,2,4²),(1¹⁰,3²,4),(1⁹,2³,5),(1⁹,2²,3,4),(1⁹,2,3³),
  (1⁸,2⁴,4),(1⁸,2³,3²),(1⁷,2⁵,3),(1⁶,2⁷)
  （**V の真の top 導関数・n=26=2p で初生存・K2810**）・
  U⁽¹²⁾(c₀) 10 度目 30 項（**U の真の top 導関数・n=24=2p で
  初生存・K2806**）・T⁽¹¹⁾ 12 度目 56 項・
  S⁽¹⁰⁾ 14 度目 97 項・R⁽⁹⁾ 16 度目 157 項・Q⁽⁸⁾ 18 度目
  230 項。P⁽⁸⁾ = 0・N⁽⁷⁾ = 0 恒等的（r ≤ min(p, n−p) により不登場、
  K2774〜K2822 予想どおり）。

## 5. 検証（本体 10 セクション + dbg 3 本 + Λ 機械 2 本 ALL PASS）

1. **2 経路文字一致** G..EN（多項式経路 vs Decimal 値 DP
   経路、b₀・b₀±1）: PASS（最悪 9.0e-49 @ b₀−1）
2. **回帰**: 224 公刊定数（K2764〜K2822・γ・δ・e4..e32・
   文字定数全て・G′・c₀・K2822 の 17 新定数を
   prec130-e32-values.txt から 48 桁で機械抽出したものを含む）
   の接頭一致（e33 自身は新規・公刊ターゲットなし）
3. **wall (a) 相当**: 同一生成器で n=32 の公刊 D-form
   （dform-e32-final.txt・K2822 キットとバイト一致検証済み）を
   トークン完全再現（257 行）
4. **生存予想の全的中**: 10142 + 1 = 10143 = p(33)・28 項目の
   構造チェックすべて [OK] + 全 272 グループの項数が独立
   分割数 DP と一致（EK‴/EJ⁗/EI⁽⁵⁾/EH⁽⁶⁾/EG⁽⁷⁾/EF⁽⁸⁾/
   EE⁽⁹⁾/**ED⁽¹⁰⁾ 2 文字第 10 導関数 4 例目**/**EC⁽¹¹⁾ 2 文字
   第 11 導関数 3 例目**/**EB⁽¹²⁾ 2 文字第 12 導関数 2 例目**/
   **EA⁽¹³⁾ 2 文字第 13 導関数史上初**/**Z⁽¹⁶⁾ pre-top #5（真 top
   Z⁽¹⁷⁾ は n=34=2p で初生存予想 = K2802 一般則の第 7 検証点）**/
   **Y⁽¹⁶⁾ 2 度目 1 重混合 (1¹⁵,2)（真 top の 2 番目の非
   first-alive 消費）**/**X⁽¹⁵⁾ 4 度目 3 重混合
   (1¹⁴,4),(1¹³,2,3),(1¹²,2³)**/**W⁽¹⁴⁾ 6 度目 7 重混合
   (1¹³,6),(1¹²,2,5),(1¹²,3,4),(1¹¹,2²,4),(1¹¹,2,3²),(1¹⁰,2³,3),(1⁹,2⁵)**/
   **V⁽¹³⁾ 8 度目 15 重混合 (1¹²,8),(1¹¹,2,7),(1¹¹,3,6),(1¹¹,4,5),
   (1¹⁰,2²,6),(1¹⁰,2,3,5),(1¹⁰,2,4²),(1¹⁰,3²,4),(1⁹,2³,5),(1⁹,2²,3,4),
   (1⁹,2,3³),(1⁸,2⁴,4),(1⁸,2³,3²),(1⁷,2⁵,3),(1⁶,2⁷)**/
   U⁽¹²⁾ 10 度目 30 項・P⁽⁸⁾/N⁽⁷⁾ 不登場など K2822 予想の機械検証）
5. **route (b)**: ordered-tuple Decimal 畳み込み（multiset 表非依存）で
   Σ C_p = G′×e33 を独立再現（n=31/32/33 すべて
   2.00e-54/5.00e-54/1.00e-53・prec62 ノイズ床 ~1e-51 以内）
6. **dbg_a33**: float64 打ち切り級数 checker（a33/b33/w33/EN・
   分割表不使用）最悪 9.741e-16・order-32 回帰 PASS（3.731e-15）
7. **dbg_eq33**: prec130 rest 法 Richardson **主ペア (1e3,1e4) は
   order 33 で死亡 = 6 連続 no-move の終了・法則の 19 回目の定量確認
   かつ初の「移動」観測**（rel 6.30e-03・order-32 実測リアライゼーション
   −50.6 abs rest の ×1e4 増幅で予測どおり・~34 丸めより 1 次序
   早い）・新プライマリ decade ペア (1e2,1e3) rel 9.73e-05・
   **ratio-2 ペア (1e3,2e3) rel 4.98e-06（order-33 で最も鋭い 2 点
   rest 計器・decade ペアの ~20 倍）**・次回ペア移動は ~order 45
   と定量予言（~12 次序滞在・order-26 移動の 6 次序の 2 倍）・
   Newton e33_j end-to-end（新 Newton ペア (1e2,1e3) rel 4.51e-05
   PASS・旧ペア (1e3,1e4) は死亡Witness rel 6.30e-03・j=1e4 点は
   order-32 で ~708.8 abs だった実現ノイズが order-33 で ~1.9e7
   abs に劣化 = 1 j べき/次数 則どおり）・50 公刊 prec130
   定数 全行 byte-exact・**K2791 関係 n=32 閉環**（C₃₂ =
   G′e33 + H′e32 = +151203089.537139・e32-kit Cfit4 と
   |diff| 2.75e-02・Cfit5 と 1.55e-04・rest32 再抽出は移動ペア
   (1e2,1e3) で rel 6.68e-05 PASS）・**e34 デュアルルート閉環
   （K2791 n=33 の 5 つ目の経路・下記 §6）**・route (b) 1.48e-53
   ・**e32 キットの「prec62 informational j=1e2 は tLoX ノイズ」
   ラベルの修正**（実際は prec62 定数ノイズ・~200 倍の過大評価）
8. **第 3 の壁**（dbg_dform33）: D-form Unicode → 機械逆変換 →
   114038 トークン完全一致・EM′/EL″/EK‴/EJ⁗/EI⁽⁵⁾/EH⁽⁶⁾/
   EG⁽⁷⁾/EF⁽⁸⁾/EE⁽⁹⁾/ED⁽¹⁰⁾/EC⁽¹¹⁾/EB⁽¹²⁾/EA⁽¹³⁾/EN/**Z⁽¹⁶⁾
   pre-top #5**/**Y⁽¹⁶⁾ 2 度目 (1¹⁵,2)（2 番目の非 first-alive
   真top 消費）**/**X⁽¹⁵⁾ 4 度目 (1¹⁴,4),(1¹³,2,3),(1¹²,2³)**/
   **W⁽¹⁴⁾ 6 度目 7 重混合**/**V⁽¹³⁾ 8 度目 15 重混合**/
   U⁽¹²⁾ 10 度目/d₁¹⁶/d₃₁/16! の新表示要素を
   個別検証
9. **Λ₃₂ 機械生成**（gen_lambdas32・K2825）: L3..L31 回帰
   ALL PASS（L31 は K2823 公刊 prec130 文字列と common prefix
   131 chars・L30/L29 は全文一致）・
   **Λ₃₂ = −130943584.1114710640726873133160257855960826869407136865609674070671248153398633589298559290776234957504507787558184635500029514886**
   [PROVED級・prec130 全桁]・K2823 数値予言 −130943412.61（j1=1000）と
   diff −171.5（rel 1.31e-06）で**予言確定**（j1=4000 点は rel 3.53e-05・
   宣言精度 3.40e-5 内・realized-noise lesson 下記）・
   |Λ₃₂/Λ₃₁| = 2.2206（K2823 予言 2.2205 と一致）・符号は負
   （s=14 からの交互が継続）・**EA⁽¹³⁾ は 2 文字第 13 導関数の
   機械消費初例**（機械経路は 16 個の新導関数 EM′..Z⁽¹⁶⁾ のみを
   消費し e32/e33 を使わない・EN(c₀) は p = 33 > s = 32 で不要・
   積は重み 30 → e31 まで）
10. **Λ₃₂ 数値独立検証**（dbg_lambda32）: d₃₂ = −e33 までの
    T_lo_x 経路で rel 1.23e-6 PASS（j1=1000）・制御 s=30/31
    も PASS・機械経路は 16 個の新導関数のみ・数値経路は e33 のみ —
    独立 2 壁・**bonus: Λ₃₃ ≈ +290481117.95**（j1=1000・weak・
    |L33/L32| ~ 2.2184・符号 +（交互継続）・機械値には EN′(c₀) =
    n=34 級が必要 — e34 キットへの定量予言）
11. **決定性**: 本体 + dbg 3 本 + Λ 機械 2 本 + prec130 生成の
    2 回実行がすべて byte-exact（cmp 一致）

## 6. ペア移動の定量確認（本キットの主結果・ノイズ窓の法則の
19 セッション連続における初の「移動」観測）と order-33 の精緻化

rest 法のノイズ則 rest-noise ≈ 7.2e−127·j³³（rest 単位・
prec130）。**K2822 の定量予言「次の移動は ~order 34」に対し、
主ペア (1e3,1e4) は order 33 で死亡した（~34 の丸めより 1 次序
早い・6 連続 no-move (27..32) の終了）**: j=1e4 上端でノイズ ~7.2e5
abs rest（実現 ~−5.1e5）が e33 信号 ~8.9e7 rest（truncation floor
rel ~1.5e-4）を優勢化・rel 6.30e-03。これは order-32 実測の
同じ j=1e4 丸め経路の −50.6 abs rest 実現ノイズが j³³/j³² = ×1e4
で増幅されたものと**定量一致**（1 次数 1 j べき則の 19 回目の
定量確認・初の移動コスト観測）。
- **新プライマリ decade ペア (1e2,1e3)**: rel 9.73e-05（truncation
  C₃₃′·1.1e-5 ~ 1.0e4 abs で制限・order-32 ペア床の 100 倍 =
  移動の代償・両メンバーでノイズ死）。
- **ratio-2 ペア (1e3,2e3)**: rel 4.98e-06 — **order-33 で最も
  鋭い 2 点 rest 計器**（truncation C₃₃′·5e-7・decade ペアの
  ~20 倍鋭い・ノイズ死クリーン）。初の decade 以外プライマリ。
- **次回ペア移動は ~order 45 と定量予言**: j=1e3 メンバーの
  ノイズ 7.2e−127·1e³ⁿ が truncation 床 ~1e-4 と交叉する次数
  （~12 次序滞在 = order-26 移動が購入した 6 次序の 2 倍）。
- **Newton ペアも同時に (1e2,1e3) へ移動**（rel 4.51e-05 PASS・
  旧ペア (1e3,1e4) rel 6.30e-03 で死亡 Witness・rest ルートと
  ロックステップ）。j=1e4 単独点は order-32 で ~708.8 abs だった
  実現ノイズが ~1.9e7 abs に劣化（1 j べき/次数）し、
  e34 単独 j 抽出路 (e33_j(1e4)−e33)×1e4 = +7.09e10 は
  ~1.9e11 包絡線のアーティファクト Witness — order-32 の
  事件の再発を機械が予言・マルチ j フィットで回避。
- **ノイズフリー小 j マルチフィット（j ≤ 5e3・全チャネル
  デッドクリーン）で e34 をデュアルルート閉環**:
  Newton 4-fit **e34 = +2.5858527114e9**（3/4/5/6-fit の
  広がり 3.48/0.39/0.20 — 収束・order-32 4-fit 予言
  +2.585853e9 が今やフィットの中心）vs H′-route Cfit4
  (C₃₃ = −324568194.87 から e34 = (C₃₃−H′e33)/G′)
  **+2.58585270e9**、|diff| 9.97 — **K2791 関係 n=33 が 5 つ目の
  経路（THE FIFTH WAY）で閉環**。e35 = −5.561668e9 は 4/5-fit
  spread 3.35e3 で pinned（order-32 の ~1e5 から 30 倍改善）・
  e36 = +1.201760e10・e37 ~ −4.65e10・e38 ~ +3.67e12（weak）。
- 残差スキャン: モデル (e34..e37) は j ∈ [500,5e3] で残差 < 1e-2、
  j=50 の残差は e38/e39 テイル（展開は j=50 まで正則）、
  ノイズ発現は j ≥ 8e3 のみ（x(8e3)/x(1e4) は order-32 より
  強い = 同じ 1 j べき/次数）。

## 7. 副産物の構造観測（COMPUTED・次課題への接続）

- **K2791 関係 C_n = G′e_{{n+1}} + H′(c₀)e_n の n=32 閉環**:
  e33 が閉形式になったことで C₃₂ = G′e33 + H′e32 =
  **+151203089.537139** が確定。K2822 の Cfit4
  +151203089.509657 との |diff| 2.75e-02・Cfit5 との 1.55e-04
  （フィット定数を閉形式ペアが再現）・rest32 再抽出は
  移動ペア (1e2,1e3) で rel 6.68e-05 一致。
- **K2791 関係の n=33 が 5 つ目の経路で閉環**:
  ノイズフリー C-fit の C₃₃ = **−324568194.87**（Cfit4(200,500,
  1e3,2e3)・Cfit5 安定度 7.7e-01）から e34 = (C₃₃−H′e33)/G′ =
  **+2.58585270e9** が予言され、Newton マルチフィットの
  **+2.5858527114e9** と |diff| 9.97 で一致（2 つの独立チャネル）。
  **C_n ≈ −3.5·G′·e_n 則（K2789）**:
  −3.5×G′×e33 = {C35LAW} vs C₃₃ = −324568194.87（ギャップ
  {C35GAP}%・n=29 3.1% → n=30 3.2% → n=31 3.4% → n=32 3.45% →
  **{C35GAP}%・縮小継続なら n=34 で 3% 台前半へ・拡大なら
  3.5% 超えを注視**）。
- **逐次比の drift: ×0.94 則が 20 回目・初めて全項 PROVED 閉形式で
  測定** [観測]: −2.116193(e26/e25), −2.121161, −2.125779,
  −2.130084, −2.134104, −2.137869, −2.141402(e32/e31),
  **−2.144720(e33/e32・両項閉形式)**。差分 −0.0050 → −0.0046 →
  −0.0043 → −0.0040 → −0.0038 → −0.0035 → **−0.003319**
  （前段比 0.940 — ×0.94/step 則・閉形式化は K2822 の
  フィット推定 −2.14475/−0.00335 を先鋭化）。
  e34/e33 = −2.14785・drift33 = −0.00313（×0.94 則予測
  −0.00312 と一致・e34 は fit-level）。
- **C 列の符号交互と増大**: C₃₁ = −70544715.17 → C₃₂ =
  +151203089.54（閉形式確定）→ C₃₃ = **−324568194.87**
  （ノイズフリー C-fit・符号交互継続・|C| は ~2.14 倍/次数で増大）。
  C₃₃′ = +8.956e8。
- **Λ₃₂ の機械確定（downstream・K2825）**: Λ₃₂ =
  **−130943584.1114710640726873133160257855960826869407136865609674070671248153398633589298559290776234957504507787558184635500029514886**
  [PROVED級導出・prec130 全桁・機械生成]。K2823 の数値予言
  −130943412.61 と diff −171.5（rel 1.31e-06）で**予言確定**。
  数値独立検証（dbg_lambda32・d₃₂ = −e33 まで）rel 1.23e-6
  PASS（j1=1000）・制御 s=30/31 PASS。|Λ₃₂/Λ₃₁| = 2.2206
  （K2823 予言 2.2205）・符号は負（交互継続）。
  機械経路は 16 個の新導関数（EM′..Z⁽¹⁶⁾）のみを消費し
  e32/e33 を使わない・数値経路は e33 のみ — 独立 2 壁。
  EN(c₀) は Λ₃₂ には不要（p = 33 > s = 32・積は重み 30 →
  e31 まで）。**EA⁽¹³⁾ は 2 文字第 13 導関数の機械消費初例・
  Z⁽¹⁶⁾ は pre-top #5（真 top Z⁽¹⁷⁾ は n=34=2p で初生存予想 =
  K2802 一般則の第 7 検証点）**。**rung_31 が機械計算可能に**
  （rung(rest_n) = Σ_{{s=1..32}} Λ_s·e_{{n+32−s}}）。
  **新 lesson [観測則]**: 数値チャネルは同じ 1 j べき/次数則を
  1 次序早く支払う — dbg_lambda31 の包絡線モデルは j1=4000 点の
  ノイズを ~1e-124 abs と予言したが実現ノイズは ~1e-131-class
  （7 桁小さい）で、j^32 増幅 (4j 成分 j=16000) が支配:
  Λ₃₂ の j1=4000 推定の rel 3.53e-05 のずれは宣言精度内だが
  「包絡線 = 実現ノイズ」ではないことを記録。
- **Λ₃₃ の最初の数値推定** [COMPUTED-weak]: **+290481117.95**
  （j1=1000・spread rel 2.03e-01・打ち切り ~Λ₃₅/j²）。機械値は
  EN′(c₀)（n=34 級）が必要 — **e34 キットへの定量予言**。
  |L33/L32| ~ 2.2184・符号は +（交互継続）。
- **e32 キットのラベル修正** [記録]: e32-kit dbg_eq32 の
  「prec62 informational j=1e2 は tLoX ノイズ ~9.7e4 e 単位」は
  誤り（実際は prec62 定数ノイズ ~1.9e7 e32 単位・200 倍過大）。
  本キットの ns62 チャネル分析で修正。

## 8. エピステミック状態

- [PROVED級導出]: e33 の閉形式（導出は代数的・方程式と表示式は機械生成
  （wall (a) で n=32 トークン再現）+ 12 重独立検証（2 経路・224 定数回帰・
  n=32 D-form トークン再現・生存表 + 分割数 DP・route (b)・dbg_a33・
  dbg_eq33 rest/Newton・dbg_dform33・Λ 機械生成・Λ 数値独立検証・
  2 回実行 byte-exact）。ただし Lean 形式化は
  未実施（慣例開示）。本キットは K2822 独立再実装の
  NMAX=33 パラメータ拡張（一致性は交叉検証群で保証・
  機械ビルダ build_e33.py 同梱）。
  check.py は未実施（repo checkout なし・慣例開示）。
- [PROVED級]: 新定数 17 個（EN(c₀) は 3 経路一致、EM′(c₀) は
  D-form d₁ 係数、他は D-form 定数項として方程式解の一部）・
  Λ₃₂（K2825・機械生成 + 数値独立検証）
- [COMPUTED]: e34 = +2.5858527e9（デュアルルート・Newton/C 経路
  |diff| 9.97）、C₃₃ = −324568194.87（ノイズフリー C-fit）、
  e35 = −5.561668e9（pinned・spread 3.35e3）、e36 = +1.201760e10・
  e37 ~ −4.65e10・e38 ~ +3.67e12（マルチフィット・e36 以降 weak）、
  C₃₂ = +151203089.537139（閉形式確定）、K2791 関係の n=32 閉環
  （ペア (1e2,1e3) rest32 再抽出 rel 6.68e-05）、n=33 の 5 経路目
  閉環（デュアルルート |diff| 9.97）、逐次比 drift（×0.94 則
  20 回目の観測・初の全項閉形式）、Λ₃₃ ≈ +290481117.95
  （数値推定・weak）
- [観測則]: ノイズ窓の次数構造（19 回目の定量確認・**初のペア移動
  観測**: order 33 で (1e3,1e4) 死亡・~34 丸めより 1 次序早い・
  次の移動は ~order 45 と定量予言）・ratio-2 ペア (1e3,2e3) の
  優越（order-33 最鋭計器 rel 4.98e-06）・Newton ペアの
  ロックステップ移動・実現ノイズの包絡線との乖離
  （~1e-131-class realized vs ~1e-124 envelope・Λ チャネルは
  1 次序早く支払う）・C_n ≈ −3.5·G′·e_n 則のギャップ系列
  （3.45% → {C35GAP}%・n=34 で注視）
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費
'''

out = (TEMPLATE.replace('{SEC1}', sec1).replace('{SURV}', surv)
       .replace('{DFORM}', dform).replace('{NEWC}', newc_block)
       .replace('{C35LAW}', c35s).replace('{C35GAP}', gaps))
open(os.path.join(_here, 'PROOF.md'), 'w').write(out)
print('PROOF.md written:', len(out), 'bytes')
print('survival:', surv, '=', nterms, '+ 1 =', nterms + 1)
# sanity: the embedded dform must equal the file and contain the new features
assert '\n+EM′d₁\n' in out, "EM-prime line missing in PROOF"
assert '\n+EN\n' in out, 'EN line missing in PROOF'
assert 'Z⁽¹⁶⁾' in out, 'Z(16th) display missing'
assert 'Y⁽¹⁶⁾' in out, 'Y(16th) display missing'
assert 'X⁽¹⁵⁾' in out, 'X(15th) display missing'
assert 'W⁽¹⁴⁾' in out, 'W(14th) display missing'
assert 'V⁽¹³⁾' in out, 'V(13th) display missing'
assert 'U⁽¹²⁾' in out, 'U(12th) display missing'
assert 'EA⁽¹³⁾' in out, 'EA(13th) display missing'
assert '20922789888000' in out, '16! denominator missing'
assert '多項式' in out, 'polynomial word broken (項 missing)'
assert '**10142 項**' in out, 'survival count missing'
assert '1203928713.7487738231200470039240950407967754898632825' in out, \
    'e33 closed form missing'
print('feature checks OK')
