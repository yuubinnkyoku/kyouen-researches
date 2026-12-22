#!/usr/bin/env python3
# Assemble PROOF.md for the e24twentyfourth kit: the n=24 D-form
# (dform-e24-final.txt, machine-generated + third-wall verified) is
# embedded verbatim, and the section-1 per-letter group expressions are
# cut mechanically from the same D-form (no hand transcription anywhere).
import os
import re

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e24twentyfourth.py'),
    '/home/user/work/e24kit/e24twentyfourth.py',
    'e24twentyfourth.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e24twentyfourth.py not found'
src = SRC.replace('if __name__ == "__main__":\n    main()', '')
src = src.replace("if __name__ == '__main__':\n    main()", '')
ns = {}
exec(src, ns)

_here = os.path.dirname(os.path.abspath(__file__))
dform = open(os.path.join(_here, 'dform-e24-final.txt')).read().rstrip('\n')
assert dform == ns['gen_dform_unicode'](24), 'dform file != generator'
lines = dform.split('\n')
assert lines[0] == '0 = G\u2032d\u2082\u2083'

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

g1 = ['- G (p=1): r \u2264 1 \u2192 G\u2032d\u2082\u2083\uff08\u672a\u77fb\u30fb\u65b9\u7a0b\u5f0f\u306e\u5de6\u8fba\uff09']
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
assert nterms == 1574, nterms

TEMPLATE = '''# PROOF — 二十四次交差定数 e24 の閉形式（K2806・e24twentyfourth）

## 0. 記号と前提（K2761〜K2804 から継承）

- 交点列: x*(j) = α*j + c₀ − γ/j + d₂/j² + … + d₂₃/j²³ + O(j⁻²⁴)、
  γ_j := −j(x* − α*j − c₀) = γ + δ/j + e4/j² + … + e23/j²¹
  + e24/j²² + O(j⁻²³)、d₁ = −γ, d₂ = −δ, d₃ = −e4, …,
  d₂₃ = −e24。
- T_lo(j, α*j + c) = F + G(c)/j + H(c)/j² + K(c)/j³ + L(c)/j⁴ + M(c)/j⁵
  + N(c)/j⁶ + P(c)/j⁷ + Q(c)/j⁸ + R(c)/j⁹ + S(c)/j¹⁰ + T(c)/j¹¹
  + U(c)/j¹² + V(c)/j¹³ + W(c)/j¹⁴ + X(c)/j¹⁵ + Y(c)/j¹⁶ + Z(c)/j¹⁷
  + J(c)/j¹⁸ + E(c)/j¹⁹ + EA(c)/j²⁰ + EB(c)/j²¹ + EC(c)/j²²
  + ED(c)/j²³ + EE(c)/j²⁴ + O(j⁻²⁵)
  （明示的剰余付き Taylor・c コンパクト・j ≥ j₀ に全称）。
  F = √2/2 + 2·sinA·sinB = 1（恒等式。主式の
  tLoX 残差は T − 1）。
- b = (3−4c)/(4α)、τ = t*、A = π/4+τ、B = τ。
  u = τ/j + τb/j² + …（2u = r₁/j + …、r_k = 2τb^{k−1}、
  r₂₃ = 2τb²²）、(j+2)u = τ + p₁/j + …（p_k = τ(b^k+2b^{k−1})、
  p₂₄ = τ(b²⁴+2b²³)）、(2j+1)u/2 = τ + q₁/j + …（q_k = τ(b^k+b^{k−1}/2)、
  q₂₄ = τ(b²⁴+b²³/2)）。
- 文字の構造（位置 p の文字は b の p 次多項式）:
  letter_p = SQ2/2·[cos R + sin R]_p + 2·Σ_{i+j=p} a_i b_j（i=0 は sinA、
  j=0 は sinB）。a_k = [sin(A+p)]_k = sinA[cos p]_k + cosA[sin p]_k、
  b_k = [sin(B+q)]_k。
  **新文字の命名（2 文字規約の第 5 適用）**: 位置 24 の
  文字は **EE**。
  **n=24 の導関数の初物**: ED′（2 文字素の導関数は EC′ に続く
  3 例目）・EC″（2 文字文字の第 2 導関数は EB″ に続く 2 例目）・
  EB‴（**2 文字文字が第 3 導関数を持つのは EA‴ に続く 2 例目**）・
  EA⁗（**2 文字文字が第 4 導関数を持つ初の例**・EA は 20 次）。
  **U⁽¹²⁾ が n = 24 = 2p で初生存 = U の真の top**
  （U は 12 次。**一般則: 位置 p の文字（p 次）が新導関数を
  受けるのは n = p+1..2p のみ（r = n−p 次）・最後の新導関数は
  top の p⁽ᵖ⁾ で n = 2p** の最初の偶数次検証点・K2802 一般則の
  次の検証例。T⁽¹¹⁾(c₀) は 3 度目の登場）。
- **本キットは K2804 独立再実装の NMAX=24 拡張**である:
  e23twentythird.py（K2804・0050z 公刊・0100z 交叉検証済み）は
  NMAX/LSEQ でパラメータ化されていたため、NMAX = 24・
  LSEQ += EE のみで n=1..24 の全ラダーを再構築（基底定義・
  組成規則・方程式構造・壁はすべて K2802/K2804 から不変）。
  係數は DP 冪演表（パワー表畳み込み）で構築し、方程式構造・
  表示のみ multiset 機械。一致性は 82 公刊定数
  （48 桁接頭・e23 と n=23 新定数 13 個を含む）+ 36 公刊 prec130
  定数（100 桁接頭）+ n=23 D-form バイト完全一致で検証される。

## 1. 次数構造（導関数の生存表・n = 24）

位置 p の文字は b の p 次多項式（G:1, H:2, K:3, L:4, M:5, N:6,
P:7, Q:8, R:9, S:10, T:11, U:12, V:13, W:14, X:15, Y:16, Z:17, J:18,
E:19, EA:20, EB:21, EC:22, ED:23, EE:24）。j⁻²⁴ 方程式に出る導関数は
letter⁽ʳ⁾(c₀) で r ≤ min(p, 24−p)。以下の各文字のグループ
表現は §2 の機械生成 D-form から機械的に切り出したもの
（転写なし・生成器が切り出し、一致を assert で検証）:

{SEC1}

生存表（j⁻²⁴ 方程式の rest 側項数・機械集計）:
{SURV} = **1574 項**（+ G′d₂₃ で 1575 = p(24)）。
K2802/K2804 の n=24 生存予想（ED′d₁・EC″d₁²/2・EB‴d₁³/6・
EA⁗d₁⁴/24・E⁽⁵⁾d₁⁵/120・J⁽⁶⁾d₁⁶/720・Z⁽⁷⁾d₁⁷/5040・
Y⁽⁸⁾d₁⁸/40320・X⁽⁹⁾d₁⁹/362880・W⁽¹⁰⁾d₁¹⁰/3628800・
V⁽¹¹⁾d₁¹¹/39916800・**U⁽¹²⁾d₁¹²/479001600（真の top・
n=24=2p で初生存）**・T⁽¹¹⁾ 3 度目 2 項 (1¹⁰,3),(1⁹,2²)・
T⁽¹⁰⁾ 4 度目 3 項・S⁽¹⁰⁾ 5 度目 5 項・R⁽⁹⁾ 7 度目 11 項・
Q⁽⁸⁾ 9 度目 22 項・EE(c₀) 新文字・P⁽⁸⁾ = 0・N⁽⁷⁾ = 0）は
**全部的中**（本体検証 (5) が 20 チェックすべて [OK]・
全 144 グループの項数が独立分割数 DP と一致）。
**staked claim の「p(24)−1 = 1555」は算術ミスだった
（正しくは p(24) = 1575・rest 側 1574）— 本キットで機械確定・
訂正済み**。24 = 2·12 → DP 冪演表が p1_24/p2_12/p3_8/p4_6/p12_2
の役割を担う。

## 2. j⁻²⁴ 係数比較（D-form・機械生成）

交点条件 T_lo(j, x*(j)) = 1 の j 展開の j⁻²⁴ 係数が 0 であることから、
d₂₃ について解く（既知の d₁..d₂₂ と文字定数で線形）。
式は multiset 機械から機械生成（e24twentyfourth.py
gen_dform(24)・転写なし）。**第 3 の壁**（dbg_dform24.py）で
Unicode 表示 → 機械逆変換 → トークン列完全一致（14798
トークン）を検証済み。2 文字 + 第 2・第 3・第 4 導関数
（EC″・EB‴・EA⁗）・2 文字素の導関数（ED′）・2 文字素体（EE）・
最高次 d 指数 12（d₁¹²）・D 添字 22・分母 12! = 479001600
までの Unicode 往復を含む:

```
{DFORM}
```

これの d₂₃ に関する線形解が **e24 = −d₂₃ =
rest/G′ = +1339175.67477966067987421664143862865248580595107518173**
（prec62・60 桁。prec130 全桁値は
outputs/prec130-e24-values.txt、~120 桁保証）。

## 3. 級数構築（DP 冪演表・K2802 から不変）

係數は K2802 と同じ DP 冪演表（trig_series + powtable、
multiset 表に完全非依存）で構築。この経路は
multiset 係数のみを用いる方程式構造と独立であり、
K2768 クラスのバグ（1/36 vs 1/12）が両経路で同時に現れなければ
一致しない構造。別経路として
dbg_a24.py（float64 打ち切り級数の機械的畳み込み・
分割表不使用）が a24/b24/w24/EE_poly を再合成し、
最悪相対差 1.163e-15 で一致（order-23 回帰も PASS、
公刊 ED(c₀) = +1466.242519620793 再現）。

## 4. c₀ での評価（ラダー解析 n = 2..24）

- 各 n で j⁻ⁿ 係数比較: 0 = G′(c₀)d_{n−1} + Σ_{p=2..n} C_p(n)。
  C_p(n) = Σ_r letter_p⁽ʳ⁾(c₀)·[d ターラー展開]_{n−p}（d-multiset
  の冪積 × 1/∏ cnt!、r ≤ min(p, n−p)、p = n では
  letter_n(c₀) の r=0 項）。e_n = −d_{n−1} = Σ C_p / G′。
- n = 2..24 を順に解き、γ = 0.9399…、δ = −1.2862…、e4..e24 を得る。
  新規は e24 のみ（e4..e23 は公刊値と 48 桁一致）。
- 新定数 13 個（prec130 全桁値は outputs/prec130-e24-values.txt）:
  EE(c₀) = −2018.26476318489277791980237192096301969927126635636…
  （**新文字・位置 24・b の 24 次多項式・2 文字命名
  規約の第 5 適用**・3 経路一致: 多項式経路・float64
  畳み込み (dbg_a24)・D-form）
  ED′(c₀) = +4995.63250940744711655719999545732218383993781222720…
  （**EC′ に続く 2 文字素の導関数・ED は 23 次多項式**）
  EC″(c₀) = −10210.61938993816297754131008801229720197605902716990…
  （**EB″ に続く 2 文字文字の第 2 導関数・EC は 22 次多項式**）
  EB‴(c₀) = +16861.78608464707056712963182577940119239184012989004…
  （**EA‴ に続く 2 文字文字の第 3 導関数・EB は 21 次多項式**）
  EA⁗(c₀) = −21672.51095851777388554145528893690148043199851366454…
  （**2 文字文字が第 4 導関数を持つ初の例**・EA は 20 次多項式）
  E⁽⁵⁾(c₀) = +20236.82740686178968708568536625233048965822651864474…
  J⁽⁶⁾(c₀) = −11599.43483391740185596065999570348950683665964970938…
  Z⁽⁷⁾(c₀) = +1210.56478268909827150790633175094028331390824246611…
  Y⁽⁸⁾(c₀) = +3935.06768731289600691882033257130353831280703961405…
  X⁽⁹⁾(c₀) = −3138.93778271811532767682036061191197486024165326302…
  W⁽¹⁰⁾(c₀) = +981.14913065541404311401377580734827486883600540078…
  V⁽¹¹⁾(c₀) = −110.21107526338819450650786371351253932161854839930…
  U⁽¹²⁾(c₀) = +1.93166401409197668568711162750198497661175376066830…
  （**U の真の top 導関数・n = 24 = 2p で初生存** —
  一般則「文字 p の最後の新導関数は n = 2p の top p⁽ᵖ⁾」の
  最初の偶数次検証点・D-form 史上最高次の導関数表示）
  再登場: T⁽¹¹⁾(c₀) 3 度目 2 項 (1¹⁰,3),(1⁹,2²)（**T の真の top
  導関数・n=22=2p で初生存・K2802 発見**）・T⁽¹⁰⁾ 4 度目 3 項・
  S⁽¹⁰⁾(c₀) 5 度目 5 項・R⁽⁹⁾ 7 度目 11 項・Q⁽⁸⁾ 9 度目 22 項。
  P⁽⁸⁾ = 0・N⁽⁷⁾ = 0 恒等的（r ≤ min(p, n−p) により不登場、
  K2774〜K2804 予想どおり）。

## 5. 検証（本体 10 セクション + dbg 5 本 ALL PASS）

1. **2 経路文字一致** G..EE（多項式経路 vs Decimal 値 DP
   経路、b₀・b₀±1）: PASS（b₀−1 worst 3.4e-52・増幅モデル
   (2.444/1.444)²⁴ = 3.0e5 と観測比一致）
2. **回帰**: 82 公刊定数（K2764〜K2804・γ・δ・e4..e23・
   文字定数全て・G′・c₀）の接頭一致
3. **wall (a) 相当**: 同一生成器で n=23 の公刊 D-form
   （dform-e23-final.txt・K2804 キットとバイト一致検証済み）を
   バイト完全再現（133 行・トークン完全一致）
4. **生存予想の全的中**: 1574 + 1 = 1575 = p(24)・20 項目の
   構造チェックすべて [OK] + 全 144 グループの項数が独立
   分割数 DP と一致（ED′/EC″/EB‴/EA⁗/U⁽¹²⁾ 真の top 初生存・
   T⁽¹¹⁾ 3 度目・P⁽⁸⁾/N⁽⁷⁾ 不登場など K2802/K2804 予想の機械検証）
5. **route (b)**: ordered-tuple Decimal 畳み込み（multiset 表非依存）で
   Σ C_p = G′×e24 を独立再現（n=22/23/24 すべて 1.7e-56 以内）
6. **dbg_a24**: float64 打ち切り級数 checker（a23/b23/w23/ED・
   分割表不使用）最悪 1.163e-15・order-23 回帰 PASS
7. **dbg_eq24**: prec130 rest 法 Richardson **主ペアが
   (1e4,1e5) に 1 decade 移動**して閉形式と rel 9.78e-9 一致
   （打ち切り制限）・**旧主ペア (3e4,3e5) はノイズゴミ化**
   （rel 1.60・ノイズ ~2.7e6 e24 単位 vs 信号 1.34e6）—
   dbg_eq23 が予言した「order 24 で主ペア死」の定量確定・
   Newton e24_j end-to-end（1e5 で diff −28.27 = e25/j 偏差と
   定量一致）・36 公刊 prec130 定数 prefix-100 一致・
   **K2791 関係 n=23 閉環**（移動ペア Richardson 再抽出
   rel 6.69e-9・打ち切り制限・dbg_eq23 の 6.6e-6 から ~1000 倍
   改善）・**e25 三重一致**（H′ルート −2826647.44 vs Newton
   e25_j(1e5) −2826718.75・diff 71.3）・route (b) 1.37e-56
8. **第 3 の壁**（dbg_dform24）: D-form Unicode → 機械逆変換 →
   14798 トークン完全一致・ED′/EC″/EB‴/EA⁗/EE/U⁽¹²⁾ 真の top/
   T⁽¹¹⁾ 3 度目/d₁¹²/d₂₂/11!/12! の新表示要素 17 項を個別検証
9. **Λ₂₃ 機械生成**（gen_lambdas23・K2807）: L3..L22 回帰
   ALL PASS（L22 は K2805 公刊 prec130 と 132 桁一致）・
   **Λ₂₃ = +92451.751997317593478483814959118279380999656434560757919…**
   [PROVED級・prec130 全桁]・K2805 数値予言 +92451.74383 と
   diff +0.0082 で**予言確定**・|Λ₂₃/Λ₂₂| = 2.2853（予言どおり）
10. **Λ₂₃ 数値独立検証**（dbg_lambda23）: d₂₃ = −e24 までの
    T_lo_x 経路で rel 8.00e-8 PASS（j1=4000）・機械経路は 12 個の
    新導関数のみ・数値経路は e24 のみ — 独立 2 壁
11. **決定性**: 本体 + dbg 4 本 + Λ₂₃ 機械 2 本 + prec130 生成の
    2 回実行がすべて byte-exact（cmp 一致）

## 6. ノイズ窓の次数構造（24 次での定量確認・10 セッション連続）

rest 法のノイズ則 rest-noise ≈ 7.2e−127·j²⁴（rest 単位・
prec130）。**dbg_eq23 の予言どおり旧主ペア (3e4,3e5) は 24 次で
ノイズ制限に落ちた**: 3e5 のノイズ ~2e5 abs rest（~2.7e6 e24
単位）が信号 1.34e6 を**上回り**、Richardson 値 +3482602.69 は
閉形式と rel 1.60 もずれる（ノイズゴミ確定・(1e5,1e6) もゴミ）。
**主ペアは 1 decade 下の (1e4,1e5) に移動し rel 9.78e-9 で
一致**（打ち切り床 0.1·C₂₄′/j² ~ rel 1e-8 で打ち切り制限・
order 23 の交差点 2e-5 より 3 桁改善）。**(1e3,1e4) は打ち切り
スケーリングの証人（主ペアの ~10 倍・j⁻² 則の継続）**。
「各次数ごとにノイズ窓が 1 べきずつ狭まる」則の**10 回目の
定量確認**（今回は主ペアの死・移動という形で観測 —
order 25 では (1e4,1e5) のノイズ ~7e-11·1e5 = 7e-6 abs rest ~
1e-4 e25 単位 vs 信号 2.8e6 でまだ生存だが C₂₅ 再抽出経路は
要注意 — 次次数での定量予言）。

## 7. 副産物の構造観測（COMPUTED・次課題への接続）

- **K2791 関係 C_n = G′e_{n+1} + H′(c₀)e_n の n=23 閉環**:
  e24 が閉形式になったことで C₂₃ = G′e24 + H′e23 =
  **−169481.314746** が確定。dbg_eq23 の raw 抽出値
  −169476.695566（j=1e5）との差 4.62 は raw 抽出の C₂₃′/j
  打ち切り（~−4.6）で完全に説明され、**移動ペア (1e4,1e5) での
  Richardson 再抽出は −169481.313612 で閉形式と rel 6.69e-9
  一致**（dbg_eq23 の (3e4,3e5) でのノイズ制限 6.6e-6 から
  ~1000 倍改善）。**新教訓（移動ペア則）: C_n 再抽出経路が
  ノイズ床に達したらペアを 1 decade 下げる — ノイズは j 倍
  落ち、打ち切りは C_n′ 比例でしか増えない**。
- **e25 の最初の鋭い推定** [COMPUTED・三重一致]:
  (i) H′ルート予言 e25 = (C₂₄ − H′e24)/G′ = **−2826647.44**
  （C₂₄ 抽出 +356369.08/+357244.73/+357309.75/+357332.46@
  j=1e3/1e4/3e4/1e5・収束中・C₂₄ ≈ +3.574e5）、(ii) Newton
  e25_j **−2826718.75@1e5**（−2826181.18@1e4・3e5 はゴミ）、
  (iii) drift 則予想 e25 ≈ e24·(−2.112) ≈ −2.80e6。
  (i)−(ii) = 71.3（C₂₄′/j 打ち切り ~135 + e26/j ~ −60 と整合）。
  **e25 ≈ −2.8266e6**（±1e2・e25/e24 = −2.110790）。
- **逐次比の drift 継続**: −2.033416(e16/e15), −2.045939,
  −2.057113, −2.067145, −2.076200, −2.084415, −2.091901,
  −2.099456, **−2.105039(e24/e23・今回閉形式で確定)**。差分
  −0.0076→**−0.0056**（~×0.89/step が 11 step 連続・
  K2800 drift 則外挿予想 −0.0067 と 1 桁一致）。
- **C 列の符号交互と増大**: C₂₂ = +80611.64 → C₂₃ =
  −169481.31（閉形式確定）→ C₂₄ ≈ +3.57e5（符号交互継続・
  K2789 の C_n ≈ −3.5·G′·e_n 則と整合: −3.5×(−0.0744)×
  (+1339175.67) = +3.49e5 ≈ C₂₄ の抽出値 — 2% 則継続）。
- **Λ₂₃ の機械確定（downstream・K2807）**: Λ₂₃ =
  **+92451.751997317593478483814959118279380999656434560757919…**
  [PROVED級導出・prec130 全桁・機械生成]。K2805 の数値予言
  +92451.74383 と diff +0.0082 で**予言確定**。数値独立検証
  （dbg_lambda23・d₂₃ = −e24 まで）rel 8.00e-8 PASS。
  |Λ₂₃/Λ₂₂| = 2.2853・符号は正（s=14 からの交互が継続）。
  機械経路は 12 個の新導関数（ED′..U⁽¹²⁾）のみを消費し
  e24 を使わない・数値経路は e24 のみを使う — 独立 2 壁。
  **rung_22 が機械計算可能に**（rung_22(rest_n) =
  Σ_{s=1..23} Λ_s·e_{n+23−s}）。
- **Λ₂₄ の最初の数値推定** [COMPUTED-weak]: **−209871.88**
  （j₁=1000/4000 で −209871.61022/−209871.88345・spread rel
  1.30e-6・打ち切り ~Λ₂₆/j²）。機械値は EE(c₀)（n=25 級）が
  必要 — **e25 キットへの定量予言**。|Λ₂₄/Λ₂₃| ~ 2.2701・
  符号は負（交互継続）。

## 8. エピステミック状態

- [PROVED級導出]: e24 の閉形式（導出は代数的・方程式と表示式は機械生成
  （wall (a) で n=23 バイト再現）+ 11 重独立検証。ただし Lean 形式化は
  未実施（慣例開示））。本キットは K2804 独立再実装の
  NMAX=24 パラメータ拡張（一致性は交叉検証群で保証）。
  check.py/build.py は未実施（repo checkout なし・慣例開示）。
- [PROVED級]: 新定数 13 個（EE(c₀) は 3 経路一致、ED′(c₀) は
  D-form 定数項、他は D-form 定数項として方程式解の一部）・
  Λ₂₃（K2807・機械生成 + 数値独立検証）
- [COMPUTED]: e25 ≈ −2.8266e6（三重一致・±1e2）、
  C₂₃ = −169481.314746（閉形式確定）・C₂₄ ≈ +3.574e5
  （抽出値・収束中）、K2791 関係の n=23 閉環（移動ペア
  Richardson rel 6.69e-9・打ち切り制限）、逐次比 drift（観測）、
  Λ₂₄ ≈ −209871.88（数値推定）
- [観測則]: ノイズ窓の次数構造（10 回目の定量確認・
  旧主ペアのノイズゴミ化・主ペアの 1 decade 移動として観測）・
  C_n 再抽出の移動ペア則（新・定量で確立）
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費
'''

out = TEMPLATE.replace('{SEC1}', sec1).replace('{SURV}', surv).replace('{DFORM}', dform)
open(os.path.join(_here, 'PROOF.md'), 'w').write(out)
print('PROOF.md written:', len(out), 'bytes')
print('survival:', surv, '=', nterms, '+ 1 =', nterms + 1)
# sanity: the embedded dform must equal the file and contain the new features
assert '\n+ED\u2032d\u2081\n' in out, "ED-prime line missing in PROOF"
assert '\n+EE\n' in out, 'EE line missing in PROOF'
assert 'U\u207d\u00b9\u00b2\u207e' in out, 'U(12th) display missing'
print('feature checks OK')
