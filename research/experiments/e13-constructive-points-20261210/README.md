# e13: 構成的ゲーム点 + 独立CF principal機械 — neither 7類の明示座標と realized×hardness クロス集計

date: 2026-12-10
lane: 高速レーン (s11)
status: 完了 (2 回実行・byte-identical, E11_TOTAL_BAD=0, E13_TOTAL_BAD=0)

## 概要

e12 (K2036) の直接の後続。2 つの独立成果:

1. **独立 CF (連分数) principal 機械**: e12 の Gauss/Zagier 簡約による principal
   判定を、手法を共有しない連分数実装で再構築し、57 分岐 36,920 クラスの
   全列 (principal-live 1,060 / neither 412 / census 301/301/46/412 /
   unrealized-live 11,912 / DEAD-principal 580 / nolock 89 / j2t 0) を
   pinned e12.log と照合 — **ALL MATCH, unresolved 0**。
2. **構成的ゲーム点**: Theorem B (K2035) の (⟸) を実点に落とす。
   6 目標分岐の全 56 principal-live 類のうち **50 類に明示整数点**
   (方程式・gcd・合同・(E)・gcd(X,r)=g・z 契約・点 cls=census の全機械検証)。
   **neither 7 類に明示座標** (neg(377,197) 3 類は w,r 最大 1,828 桁の新座標、
   pos(89,17) 4 類)。neg(3809,3137) の 8 類すべてに構成的点
   (最大 64,069 桁、e3 window を大きく超える)。

さらに realized × hardness クロス集計 (S9) で
**principal-live 上 hardF=154 / hardFprime=288 / hardFpp=412 (すべて MIXED)**、
K2012 系 (realized non-neither ⟹ ¬hardFprime) の機械検証 violations 0。

## CF 法の数学 (S7a で数値較正、証明概略)

x₀ = (√Δ′ − z)/N (P₀=−z, Q₀=N, N 符号付き, M=|N|, z²≡Δ′ mod M) の
収束分数 p_i/q_i は恒等式

  (N·p_i + z·q_i)² − Δ′·q_i² = (−1)^{i+1}·N·Q_{i+1}

を満たす。**hit** (Q_{i+1} = (−1)^{i+1}) ⟺ 方程式 α²−Δ′γ²=N
(α=N·p_i+z·q_i, γ=q_i>0) の整数解の存在 (α≡zγ mod M は自動)。
**原始性**は gcd(α,γ)=gcd(N,q_i) なので ℓ²|N の素数のみ
q_i mod ℓ を追跡すればよい (np=0 なら全 hit 原始的)。
principal ⟹ 深い正要素の単位軌道 ⟹ Legendre |x₀−p/q|<1/(2q²) ⟹
収束分数 ⟹ hit、位相は周期 λ で再帰するので窓 [0, swIdx+μ+cycles·λ+128)
で完全 (奇数 λ のパリティまで覆う)。逆に hit ⟹ 解の存在 (構成的)。
判定は「hit あり」(原始性不問)、構成には第一原始 hit を使う。

**v3 周期構造 (Galois)**: reduced ⟹ 純周期 (Galois 定理) により
μ = 最初の reduced 状態の index r、λ = S_r への最初の戻り。
reduced 条件 (Q>0 座標系): 1≤Q≤2s+1, P+Q≥s+1, P≤s, P+s≥Q
(最後の P+s≥Q は x>1 の条件、index≥1 の状態では自動)。
窓検出は λ≤256 なら直接歩行、**λ>256 は周期代数**: 1 周期分の
|Q|=1 イベント表 (p,σ) と周期転送行列 T により
**v_{p+kλ} = W_p·T^k·v_r (mod ℓ)** (2×2 行列、pass-2 再歩行で T/W_p を構築)
で遠方出現の原始性を O(窓/λ + λ) で判定。発火判定 (k≥1 出現の
hit 計数) は qm 不要 (符号 σ と index 偶奇のみ)。
これにより λ=1,273,422 (pos(12385,109)) までの全クラスが
全体 ~100-130 秒に収まる (旧実装の窓歩行は ~320 秒超で 300 秒 bash 上限に収まらず、
e13 用に再設計した直接的な動機)。

## 較正 (S7a)

合成 81 非平方 Δ′∈[2,90] × N=±1..±40: 6,480 ペア、5,372 z-class。

- CF-principal 判定 1,901、brute 実現 (|γ|≤6,000) 1,889、
  **brute 実現は全て CF-principal (偽陰性 0)**。
- CF-principal 1,901 は**全て構成検証 PASS** (方程式・gcd・合同、偽陽性 0)。
  brute cap 超過 12、no-primitive-hit 0、最大 cycle 12。

## 独立再現 (S7b/S7c)

- 57/95 分岐 (4Δ′<2^53 の全候補)、36,920 クラス全判定、unresolved 0。
- pinned e12.log の 57 分岐行と**全列照合: ALL MATCH**
  (pl=1060, neither=412, census main/flip/both/neither=301/301/46/412,
  unrealized-live=11912, live=12972, DEAD-principal=580, nolock-principal=89,
  j2t-principal=0)。
- sweep 構成的検証 (firstPrimHit≤25000): 570 件、skip 434 (意味論等価、下記限界参照)。

## 構成的ゲーム点 (S8)

6 目標分岐 (neg(949,493), neg(377,197), neg(3809,3137), pos(89,17),
neg(5317,2965), neg(1097,593)) の全 56 principal-live 類:

- **50/56 完全検証** [EQ+GCD+CONG+E+GCDX+ZC+CLS OK]
  (方程式 (E)、gcd(X,r)=g、z 契約、点 cls=census の全機械検証)。
- SKIP 6 類は firstPrimHit が −1 (窓内に原始 hit なし) または
  cap 400,000 超過。**principal 判定自体は全 56 類で確定済み**であり、
  skip は「明示点の未構成」であって非実現ではない。
- **neither 7 類の明示座標** (e3 window 外の到達点、または既知点との一致):
  - neg(377,197): z=1697857983 (w 1,828 桁 / r 1,827 桁),
    z=4541758505 (1,096/1,096 桁), z=2981854383 (723/722 桁) — いずれも新座標。
    z=3257762105 は skip (firstPrimHit=−1)。
  - pos(89,17): z=10225605 は既知点 pt(55,219) と一致 (e10 realizedHardFpp 列)、
    z=17405115 は pt(55,-219) と同類 (明示点は 118/119 桁)、
    z=6771765 (14/15 桁) と z=135915 (106/107 桁) は新座標。
- neg(3809,3137) の 8 類すべてに構成的点 (最大 64,069 桁。
  g=151, z=19473507395 は rep(-78369,75349) と同類だが明示点は 64,069 桁)。
- 既知点との一致: neg(949,493) z=259925 = rep(-2163,721)、
  neg(1097,593) z=13565380267 = rep(-14247495,-6668045)、
  neg(5317,2965) z=159851401291 = rep(-9885387,5398183) と同類、
  pos(89,17) z=2665 = rep(225492,-897804) と同類。

## realized × hardness (S9) と K2012 系

principal-live 1,060 類のクロス集計: **PURE 系 (PURE0/PURE+1/PURE−1) は
hardF/hardFprime/hardFpp すべて 0**、MIXED は hardF=154 / hardFprime=288 /
hardFpp=412。pl∧hardFprime∧hardFpp=288 (⊆ neither 412)。
**realized non-neither で hardFprime は 0 件** — これは K2012 の
系 F′⊂F″ (hardFprime ⟹ hardFpp) と K2022 trichotomy の系として
機械確認したものであり (violations 0)、新定理ではない。

## 実装ノート (方法論的発見)

- **旧 Brent 実装の overshoot**: 旧実装は衝突点 (~2(μ+λ)) まで歩くため
  窓を超えて hit を数えていた。新実装はドキュメントされた厳密窓 semantics。
  差分テスト (scripts/test_diff2.js): 1,680 ケース (λ>256 が 900)、
  新旧の μ/λ/swIdx/window 構造的不一致 0、新 vs 厳密窓参照実装の
  全フィールド不一致 0、旧の窓超過 40 件は良性 (窓内は参照と完全一致)、
  wantFarPrim=false パスの cap 意味論不一致 0。
- **qm 初期化のオフバイワン**: q_i mod ℓ の漸化式ペア (q_i, q_{i−1}) の
  初期化と hit index (Q_{i+1}=±1 を与える i) の対応は 1 つずれを起こしやすく、
  開発中に実際に入った。厳密窓参照実装との差分テストで検出・修正した。
  CF 系の index 整合は全フィールド差分でしか保証できない、という教訓。
- wantFarPrim=false かつ λ>25,000 の非目標クラスは遠方原始性を省略
  (firstPrimHit>25,000 は sweep cap で constrSkip になるだけなので意味論等価)。
- JS BigInt の % は被除数の符号。floor 除算は自前 (e13Floordiv)。
  double 演算はスコープ内 (4Δ′<2^53) で整数厳密。

## 入力 (sha256 ピン・S0/S7pre で照合、e11 と同一 8 ファイル + e12.log)

| ファイル | sha256 |
|---|---|
| branches_110.txt | e9935149…08dcbc6 |
| e10.log | b464a9b9…cc2ea2f8 |
| e3_analysis.log | 92a3d66c…a3b430 |
| e3_search-1..5.log | e11 MANIFEST 参照 |
| e12.log | f13a903a…955b37d |

e11_corelock.js (S0-S6 を verbatim 再実行) は make_e13.py が sha256 ピン検証
(41291ee2…) の上で e13_block.js と連結し e13_constructive_points.js を生成する。

実行: `node scripts/e13_constructive_points.js [input_dir]` (input_dir 省略時 ../input)。
出力は決定論的 (2 回実行で byte-identical、run1/run2 参照)。

## 検証の限界・免責

- 本 kit は repo checkout 上ではなくサンドボックスで実行したため、
  check.py / build.py は未実行 (慣例開示)。
- K2037 は仮番号 (AGENTS 規約・統合時に再採番可)。
- SKIP 6 類は明示点未構成であって非実現ではない (principal 判定は確定済み)。
  cap を上げれば構成可能だが本 run の範囲外。
- 「neither 7 類の明示座標」は類レベルの実現 (K1975 系T5 により軌道レベルと
  読める)。それ以上の全称主張はしない。
- 11×11 空盤は UNKNOWN・verdicts 不消費。WIN/LOSS 判定は chain owner 専限。
