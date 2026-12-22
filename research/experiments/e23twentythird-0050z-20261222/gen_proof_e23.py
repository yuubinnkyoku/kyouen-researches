#!/usr/bin/env python3
# Assemble PROOF.md for the e23twentythird kit: the n=23 D-form
# (dform-e23-final.txt, machine-generated + third-wall verified) is
# embedded verbatim, and the section-1 per-letter group expressions are
# cut mechanically from the same D-form (no hand transcription anywhere).
import os
import re

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e23twentythird.py'),
    '/home/user/work/e23kit/e23twentythird.py',
    'e23twentythird.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e23twentythird.py not found'
src = SRC.replace('if __name__ == "__main__":\n    main()', '')
src = src.replace("if __name__ == '__main__':\n    main()", '')
ns = {}
exec(src, ns)

_here = os.path.dirname(os.path.abspath(__file__))
dform = open(os.path.join(_here, 'dform-e23-final.txt')).read().rstrip('\n')
assert dform == ns['gen_dform_unicode'](23), 'dform file != generator'
lines = dform.split('\n')
assert lines[0] == '0 = G\u2032d\u2082\u2082'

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

g1 = ['- G (p=1): r \u2264 1 \u2192 G\u2032d\u2082\u2082\uff08\u672a\u77fb\u30fb\u65b9\u7a0b\u5f0f\u306e\u5de6\u8fba\uff09']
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
assert nterms == 1254, nterms

TEMPLATE = '''# PROOF — 二十三次交差定数 e23 の閉形式（K2804・e23twentythird-0050z）

## 0. 記号と前提（K2761〜K2802 から継承）

- 交点列: x*(j) = α*j + c₀ − γ/j + d₂/j² + … + d₂₂/j²² + O(j⁻²³)、
  γ_j := −j(x* − α*j − c₀) = γ + δ/j + e4/j² + … + e22/j²⁰
  + e23/j²¹ + O(j⁻²²)、d₁ = −γ, d₂ = −δ, d₃ = −e4, …,
  d₂₂ = −e23。
- T_lo(j, α*j + c) = F + G(c)/j + H(c)/j² + K(c)/j³ + L(c)/j⁴ + M(c)/j⁵
  + N(c)/j⁶ + P(c)/j⁷ + Q(c)/j⁸ + R(c)/j⁹ + S(c)/j¹⁰ + T(c)/j¹¹
  + U(c)/j¹² + V(c)/j¹³ + W(c)/j¹⁴ + X(c)/j¹⁵ + Y(c)/j¹⁶ + Z(c)/j¹⁷
  + J(c)/j¹⁸ + E(c)/j¹⁹ + EA(c)/j²⁰ + EB(c)/j²¹ + EC(c)/j²²
  + ED(c)/j²³ + O(j⁻²⁴)
  （明示的剰余付き Taylor・c コンパクト・j ≥ j₀ に全称）。
  F = √2/2 + 2·sinA·sinB = 1（恒等式。主式の
  tLoX 残差は T − 1）。
- b = (3−4c)/(4α)、τ = t*、A = π/4+τ、B = τ。
  u = τ/j + τb/j² + …（2u = r₁/j + …、r_k = 2τb^{k−1}、
  r₂₂ = 2τb²¹）、(j+2)u = τ + p₁/j + …（p_k = τ(b^k+2b^{k−1})、
  p₂₃ = τ(b²³+2b²²)）、(2j+1)u/2 = τ + q₁/j + …（q_k = τ(b^k+b^{k−1}/2)、
  q₂₃ = τ(b²³+b²²/2)）。
- 文字の構造（位置 p の文字は b の p 次多項式）:
  letter_p = SQ2/2·[cos R + sin R]_p + 2·Σ_{i+j=p} a_i b_j（i=0 は sinA、
  j=0 は sinB）。a_k = [sin(A+p)]_k = sinA[cos p]_k + cosA[sin p]_k、
  b_k = [sin(B+q)]_k。
  **新文字の命名（2 文字規約の第 4 適用）**: 位置 23 の
  文字は **ED**（e22twentysecond.py 本体での機械的検索で
  識別子としては無衝突）。
  **n=23 は 2 文字文字が第 3 導関数を持つ**次数（EA‴ —
  位置 20 の EA の 3 階導関数が d₁³/6 で初生存）であり、
  **2 文字素の導関数（EC′）も初出**（EB′ に続く 2 例目）。
  **単一文字の 4 重プリム表示（E⁗）と括弧付き上付き ^(5) 表示
  （J⁽⁵⁾）がともに初出**。
  **U⁽¹¹⁾ が n=23 で最高位の生存導関数（依然として U の top ではない:
  U は 12 次なので top の U⁽¹²⁾ は n=24 = 2p で初生存。
  **一般則: 位置 p の文字（p 次）が新導関数を受けるのは n = p+1..2p
  のみ（r = n−p 次）・最後の新導関数は top の p⁽ᵖ⁾ で n = 2p**）。
  **T⁽¹¹⁾ は 2 度目の出現**（真の top 導関数は n = 22 = 2p で初登場済み・
  K2804 では (1¹⁰,2) の 1 項で再登場）。
- **本キットは K2802 キットの NMAX=23 拡張**である:
  e22twentysecond.py（38.8KB・K2802・取得可能）は NMAX/LSEQ で
  パラメータ化されていたため、NMAX = 23・LSEQ += ED のみで
  n=1..23 の全ラダーを再構築（基底定義・組成規則・方程式構造・
  壁はすべて K2802 から不変）。係數は DP 冪演表
  （パワー表畳み込み）で構築し、方程式構造・表示のみ
  multiset 機械。一致性は 69 公刊定数
  （48〜50 桁接頭・e22 と n=22 新定数 12 個を含む）+ 35 公刊 prec130 定数
  （100 桁接頭）+ n=22 D-form バイト完全一致
  （dform-e22-published.txt・K2802 キットの dform-e22-final.txt と
  blob SHA 一致の転写）+ 2320z セッション末尾 NMAX=23 スモークテストの
  in-run 値との prefix-49 一致で検証される。

## 1. 次数構造（導関数の生存表・n = 23）

位置 p の文字は b の p 次多項式（G:1, H:2, K:3, L:4, M:5, N:6,
P:7, Q:8, R:9, S:10, T:11, U:12, V:13, W:14, X:15, Y:16, Z:17, J:18,
E:19, EA:20, EB:21, EC:22, ED:23）。j⁻²³ 方程式に出る導関数は
letter⁽ʳ⁾(c₀) で r ≤ min(p, 23−p)。以下の各文字のグループ
表現は §2 の機械生成 D-form から機械的に切り出したもの
（転写なし・生成器が切り出し、一致を assert で検証）:

{SEC1}

生存表（j⁻²³ 方程式の rest 側項数・機械集計）:
{SURV} = **1254 項**（+ G′d₂₂ で 1255 = p(23)）。
生存則からの機械予想（ED(c₀)・EC′d₁・EB″d₁²/2・EA‴d₁³/6・
E⁗d₁⁴/24・J⁽⁵⁾d₁⁵/120・Z⁽⁶⁾d₁⁶/720・Y⁽⁷⁾d₁⁷/5040・
X⁽⁸⁾d₁⁸/40320・W⁽⁹⁾d₁⁹/362880・V⁽¹⁰⁾d₁¹⁰/3628800・
U⁽¹¹⁾d₁¹¹/11!・T⁽¹¹⁾ 2 度目 1 項 (1¹⁰,2)・U⁽¹⁰⁾ 2 度目 1 項
(1⁹,2)・T⁽¹⁰⁾ 3 度目・S⁽¹⁰⁾ 4 度目・R⁽⁹⁾ 6 度目 7 項・
Q⁽⁸⁾ 8 度目 15 項・P⁽⁸⁾ = 0・N⁽⁷⁾ = 0）は**全部的中**
（本体 section (5) の 24 チェック全 OK）。
23 素数 → DP 冪演表が p1_23 の役割を担う。

## 2. j⁻²³ 係数比較（D-form・機械生成）

交点条件 T_lo(j, x*(j)) = 1 の j 展開の j⁻²³ 係数が 0 であることから、
d₂₂ について解く（既知の d₁..d₂₁ と文字定数で線形）。
式は multiset 機械から機械生成（e23twentythird.py
gen_dform(23)・転写なし）。**第 3 の壁**（dbg_dform23.py）で
Unicode 表示 → 機械逆変換 → トークン列完全一致（11528
トークン）を検証済み。2 文字 + 第 3 導関数（EA‴）・
2 文字素の導関数（EC′）・2 文字の第 2 導関数（EB″）・
4 重プリム（E⁗）・括弧付き上付き（J⁽⁵⁾）・2 文字素体（ED）・
最高次 d 指数 11（d₁¹¹）・D 添字 21・分母 11! = 39916800
までの Unicode 往復を含む:

```
{DFORM}
```

これの d₂₂ に関する線形解が **e23 = −d₂₂ =
rest/G′ = −636176.1480189479610905417490224698316122068431550**
（prec62・60 桁。prec130 全桁値は
outputs/prec130-e23-values.txt、~120 桁保証）。

## 3. 級数構築（DP 冪演表・K2802 から不変）

係數は K2802 と同じ DP 冪演表（trig_series + powtable、
multiset 表に完全非依存）で構築。この経路は
multiset 係数のみを用いる方程式構造と独立であり、
K2768 クラスのバグ（1/36 vs 1/12）が両経路で同時に現れなければ
一致しない構造。別経路として
dbg_a23.py（float64 打ち切り級数の機械的畳み込み・
分割表不使用）が a23/b23/w23/ED_poly を再合成し、
最悪相対差 2.019e-14 で一致（order-22 回帰も PASS、
公刊 EC(c₀) = −1053.405425817048 再現・b0−1 での
23 次多項式増幅 (2.444/1.444)²³ ~ 3e5 を反映）。

## 4. c₀ での評価（ラダー解析 n = 2..23）

- 各 n で j⁻ⁿ 係数比較: 0 = G′(c₀)d_{n−1} + Σ_{p=2..n} C_p(n)。
  C_p(n) = Σ_r letter_p⁽ʳ⁾(c₀)·[d ターラー展開]_{n−p}（d-multiset
  の冪積 × 1/∏ cnt!、r ≤ min(p, n−p)、p = n では
  letter_n(c₀) の r=0 項）。e_n = −d_{n−1} = Σ C_p / G′。
- n = 2..23 を順に解き、γ = 0.9399…、δ = −1.2862…、e4..e23 を得る。
  新規は e23 のみ（e4..e22 は公刊値と 48〜50 桁一致）。
- 新定数 12 個（prec130 全桁値は outputs/prec130-e23-values.txt）:
  ED(c₀) = +1466.2425196207948284384189177096527268974921862139…
  （**新文字・位置 23・b の 23 次多項式・2 文字命名
  規約の第 4 適用**・3 経路一致: 多項式経路・float64
  畳み込み (dbg_a23)・D-form）
  EC′(c₀) = −3387.4238734394224674983380007335475182313924577890…
  （**EB′ に続く 2 文字素の導関数・EC は 22 次多項式**
  ・**Λ₂₂ 機械値の解放に必須の定数**〔lambda21 キットの
  予言 Λ₂₂ ≈ −40455.27 の検証は downstream lambda22 キット〕）
  EB″(c₀) = +6415.7464801135630771166516546445056065895424270033…
  （**EA″ に続く 2 文字の第 2 導関数・EB は 21 次多項式**）
  EA‴(c₀) = −9687.6293050008441902397685786550315981679802338610…
  （**2 文字文字が第 3 導関数を持つ初の例**・EA は 20 次多項式）
  E⁗(c₀) = +11113.557393704937969753632716841020042673024329607…
  （**単一文字の 4 重プリム表示の初出**・E は 19 次多項式）
  J⁽⁵⁾(c₀) = −8791.2517308223044047903178000722477231754093368417…
  （**括弧付き上付き ^(5) 表示の初出**・J は 18 次多項式）
  Z⁽⁶⁾(c₀) = +3525.4603763120450014102346570278185506383788776875…
  Y⁽⁷⁾(c₀) = +1016.0150883775990943574775406627633738323898892920…
  X⁽⁸⁾(c₀) = −2179.1108588496360194312221924624925134201400225432…
  W⁽⁹⁾(c₀) = +1129.8055811915710476939612436286949346249277105334…
  V⁽¹⁰⁾(c₀) = −233.89447842670530101753885568357477464094919151848…
  U⁽¹¹⁾(c₀) = +13.535126544937482222009092253180309304914984561966…
  （**n=23 で最高位の生存導関数・依然として U の top ではない**
  （U は 12 次）: top の U⁽¹²⁾ は n=24 = 2p で
  初生存 — 一般則「文字 p の最後の新導関数は n = 2p の top p⁽ᵖ⁾」）
  再登場: T⁽¹¹⁾(c₀) 2 度目 1 項 (1¹⁰,2)・U⁽¹⁰⁾ 2 度目 1 項
  (1⁹,2)・T⁽¹⁰⁾ 3 度目・S⁽¹⁰⁾ 4 度目・R⁽⁹⁾ 6 度目・Q⁽⁸⁾ 8 度目・
  P⁽⁷⁾ 深層出現。
  P⁽⁸⁾ = 0・N⁽⁷⁾ = 0 恒等的（r ≤ min(p, n−p) により不登場）。

## 5. 検証（本体 6 PASS / 0 FAIL + dbg 3 本 ALL PASS）

1. **2 経路文字一致** G..ED（多項式経路 vs Decimal 値 DP
   経路、b₀・b₀±1）: 閾値は増幅モデル化
   （係數ノイズ ~1e-58 × (|b|/|b₀|)²³ — 観測比
   2.3e-52 とモデル (2.444/1.444)²³ ~ 3e5 一致）
2. **回帰**: 69 公刊定数（K2764〜K2803・γ・δ・e4..e22・
   文字定数全て・G′・c₀）の接頭一致（R⁽⁹⁾/Q⁽⁸⁾ は
   K2798 の丸め表示に対しては数値丸め一致で判定）
3. **wall (a) 相当**: 同一生成器で n=22 の公刊 D-form
   （dform-e22-published.txt・17397 バイト・K2802 キットの
   dform-e22-final.txt と blob SHA 一致検証済みの転写）を
   バイト完全再現（122 行）
4. **生存予想の全的中**: 1254 + 1 = 1255 = p(23)・全文字の
   初生存 d 項・P⁽⁸⁾/N⁽⁷⁾ 不登場など生存則機械予想 24 項の
   機械検証（EA″ 2 度目の予想は (1,2) に訂正 — 3 の 2 分割は
   1 通り）
5. **route (b)**: ordered-tuple Decimal 畳み込み（multiset 表非依存）で
   Σ C_p = G′×e23 を独立再現（n=21/22/23 すべて 1e-57 以内）
6. **dbg_a23**: float64 打ち切り級数 checker（a23/b23/w23/ED・
   分割表不使用）最悪 2.019e-14・order-22 回帰 PASS
7. **dbg_eq23**: prec130 rest 法 Richardson 主ペア (3e4,3e5) が閉形式と
   1.1e-5 相対一致（ノイズ床と打ち切り床の交差・下記 §6）・
   Newton e23_j end-to-end（偏差 = e24/j が +13.39@1e5・
   +10.89@3e5 で定量的に一致・1e6 ノイズゴミ）・
   35 公刊 prec130 定数 prefix-100 一致・K2791 関係 n=22
   Richardson 再抽出 rel 6.60e-6・route (b) prec62 畳み込み 6.92e-58
8. **第 3 の壁**（dbg_dform23）: D-form Unicode → 機械逆変換 →
   11528 トークン完全一致・EC′/EB″/EA‴/E⁗/J⁽⁵⁾/ED/U⁽¹¹⁾/
   d₁¹¹/d₂₁/11! の新表示要素 13 項を個別検証
9. **決定性**: 本体 + dbg 3 本 + prec130 生成の 2 回実行が
   すべて byte-exact（cmp 一致）
10. **スモークテスト一致**: 2320z セッション末尾の NMAX=23
    in-run 値 −636176.1480189479610905417490224698316122068431550
    と prefix-49 一致（差 −2.41e-44・prec62 演算ノイズ内）

## 6. ノイズ窓の次数構造（23 次での定量確認・9・10 回目）

rest 法のノイズ則 rest-noise ≈ 9.7e−126·j²³（e23 単位・
prec130）。主ペア (3e4,3e5) は 23 次でも主ペアのまま
（rel 1.1e-5・実測 −636169.006）。**今回の新観測は
「床の交差」**: 3e5 でのノイズ床が ~9.7 絶対値（22 次では
0.97）に上昇し、~1e-5 の打ち切り床と同水準に到達 —
主ペアは初めて「ノイズ制限でもある」。（1e5,1e6) は
22 次で死亡済み・ゴミ継続。(1e4,1e5) は打ち切りスケーリングの
証人（主ペアの ~9 倍・j⁻² 則の継続）。
「各次数ごとにノイズ窓が 1 べきずつ狭まる」則の
**9 回目の定量確認（主ペアでの床交差として観測）**。
さらに **10 回目（初の C 経路での観測）**: C23 抽出
（rest − G′e23)×j の窓は 3e5 でノイズ死（ノイズ ~2e5 vs
信号 1.7e5・実測 −312926 は系統から ~1.4e5 離脱）し、
**j=1e5 で終端**（22 次の C22 抽出は 3e5 でまだ clean
〔ノイズ ~0.7〕）。ノイズ死した C23(3e5) と e24_j(3e5) は
同一の tLoX ノイズ実現を共有し、互いに ~+3.267e6 で一致
（両ゴミ経路の一致自体がノイズ実現の独立性確認）。

## 7. 副産物の構造観測（COMPUTED・次課題への接続）

- **K2791 関係 C_n = G′e_{n+1} + H′(c₀)e_n の n=22 閉環**:
  e23 が閉形式になったことで C₂₂ = G′e23 + H′e22 =
  **+80611.640378** が確定。K2802 の raw 抽出値 +80610.43（j=3e5）
  との差 −1.21 は raw 抽出の C₂₂′/j 打ち切り（C₂₂′ ≈ −3.6e5・
  テール係数の正しいオーダー G′e24 + H′e23 ~ −1.7e5 と同形）で
  完全に説明され、**Richardson 再抽出（dbg_eq23・prec130）は
  +80611.108501 で閉形式と rel 6.60e-6 一致**（K2802 が
  この関係で e23 を予言していたルートの全精度検証・確定）。
- **e24 の最初の鋭い推定** [COMPUTED・三重一致]:
  (i) H′ルート予言 e24 = (C₂₃(1e5) − H′e23)/G′ = **+1339113.59**
  （C₂₃ 抽出 −169435.13/−169465.92/−169476.70@
  j=1e4/3e4/1e5・3e5 はノイズ死〔上記 §6〕）、(ii) Newton e24_j
  **+1339147.41@1e5**（+1338893.06/+1339081.46/+1339147.41・
  3e5 はノイズ支配、1e6 ゴミ）、(iii) drift 則予想
  e24 ≈ e23·(−2.1048) ≈ +1.339e6。(i)−(ii) = 33.8
  （C₂₃′/j 打ち切り ~ −22 と e25/j 偏差 ~ −28 の合計と整合）。
  **e24 ≈ +1.339e6**。
- **逐次比の drift 継続**: −2.045939, −2.057113, −2.067145,
  −2.076200, −2.084415, −2.091901,
  **−2.098749(e23/e22・今回閉形式で確定)**。差分
  −0.0082→−0.0075→**−0.0068**（~×0.89/step が 10 step 連続・
  K2802 の外挿予想 −0.0067 と一致）。次の外挿:
  e25/e24 ≈ −2.112 → e25 ≈ −2.83e6。
- **C 列の符号交互と増大**: C₂₁ = −38461.29 → C₂₂ = +80611.64 →
  C₂₃ ≈ −169477（j=1e5 抽出値・符号交互継続）。K2789 の
  C_n ≈ −3.5·G′·e_n 則は継続: −3.5×(−0.0744)×(−636176) =
  −1.657e5 ≈ −169477（2.6% 以内・K2802 の C₂₂ 検証
  〔−3.5·G′·e22 = +7.90e4 ≈ +8.06e4・2%〕と同じ係数位置で連続）。
- **Λ₂₂ 機械値の解放条件成立**: Λ₂₂ は EC′(c₀)（n=23 級）を
  必要とし、本キットがそれを出版した（EC′(c₀) =
  −3387.4238734394224674983380007335475182313924577890…）。
  lambda21 キットの予言 Λ₂₂ ≈ −40455.27〔COMPUTED-weak〕の
  検証は downstream lambda22 キットで実施可能。

## 8. エピステミック状態

- [PROVED級導出]: e23 の閉形式（導出は代数的・方程式と表示式は機械生成
  （wall (a) で n=22 バイト再現）+ 10 重独立検証。ただし Lean 形式化は
  未実施（慣例開示））。本キットは K2802 キットの
  NMAX=23 パラメータ拡張（一致性は交叉検証群で保証）。
  check.py/build.py は未実施（repo checkout なし・慣例開示）。
- [PROVED級]: 新定数 12 個（ED(c₀) は 3 経路一致、
  EC′(c₀) は D-form 定数項として方程式解の一部）
- [COMPUTED]: e24 ≈ +1.339e6（三重一致・~3e-5 相対）、
  C₂₃ ≈ −169477（j=1e5 抽出・ノイズ窓 1e5 で終端）、
  K2791 関係の n=22 閉環（Richardson rel 6.60e-6）、
  逐次比 drift（観測・10 step 連続）
- [観測則]: ノイズ窓の次数構造（9 回目: 主ペア床交差・
  10 回目: C 経路のノイズ死〔3e5〕として観測）
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費
'''

out = TEMPLATE.replace('{SEC1}', sec1).replace('{SURV}', surv).replace('{DFORM}', dform)
open(os.path.join(_here, 'PROOF.md'), 'w').write(out)
print('PROOF.md written:', len(out), 'bytes')
print('survival:', surv, '=', nterms, '+ 1 =', nterms + 1)
# sanity: the embedded dform must equal the file and contain the new features
assert '\n+EC\u2032d\u2081\n' in out, 'EC-prime line missing in PROOF'
assert '\n+ED\n' in out, 'ED line missing in PROOF'
assert 'U\u207d\u00b9\u00b9\u207e' in out, 'U(11th) display missing'
assert 'J\u207d\u2075\u207e' in out, 'J(5th) display missing'
assert 'E\u2057' in out, 'E(4th) quadruple-prime display missing'
print('feature checks OK')
