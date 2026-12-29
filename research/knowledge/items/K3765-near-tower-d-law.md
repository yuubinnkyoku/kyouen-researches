---
id: K3765
title: "準タワー (n,m,1^j) の d 閉形式 d = min(2(j−⌊(n−m−1)/2⌋)⁺, 4⌊(n−m+1)/4⌋+1) (1 ≤ m ≤ n−3; 2,557セル・s≤46・反例ゼロ; m=1 で K3764 R4 タワー法則に厳密帰着)。ℓ≥2 マルチパート rest (n, rest, 1^j) では Δ(rest,c) = (base−(c−1))/2 (base = 最小 P-form t での τ−t オフセット) が n 非依存 (D1) で、奇数行 c < cap は t ≤ ρ−c−2Δ で all-σ (D2, 14,399検査・違反ゼロ)、d = min(2·#{t ≤ ρ−c−2Δ の奇数行}, cap) で完全再構成 (D3, 不一致ゼロ)。Δ の閉形式: Δ(1)=Δ(3)=0、Δ(5)=Σ_pairs min(貢献,2)、Δ(c≥7)=pairsum(rest)=Σ(min(a,b)−1) (隣接降順ペア、31族で反例ゼロ)。cap = 4⌊(n−shift)/4⌋+1 で shift = Σ_pairs |a−b| + Σ_singletons (m−1) = (r−ℓ)−2·pairsum (25族の機械抽出で確定、判別テスト (3,3,2)→1 で隣接ペアリングを確認)。Δ・cap 両閉形式からの d エンドツーエンド再現 3,885 セル・不一致ゼロ"
kind: proposition
status: computed
date: 2026-12-29
topics:
  - grundy
  - stabilization
  - closed-form
  - diagonal-coordinates
  - tower-families
aliases:
  - near-tower d-law
  - delta law
  - pair-threshold delay structure
  - pairsum closed form
relations:
  - type: extends
    target: K3764
    note: K3764 R4 のタワー閉形式 d(n,1^j) = min(2(j−⌊n/2⌋)⁺, 4⌊n/4⌋+1) を単一第二部分を持つ全族 (n,m,1^j) に厳密一般化 (m=1 で J=j+1 として R4 と一致)。d センサス s≤19 拡張 (非タワー d=8/9 witness の出現) も本項の実験キットで実施し K3764 R1/R2/R3 の検証範囲を延伸した
  - type: depends_on
    target: K3759
    note: all-σ 判定の有限窓 y ∈ [0,2s+1] の厳密性は K3759 の証明済み境界に基づく (K3764 と同一手続き)
  - type: depends_on
    target: K3763
    note: R5 の有効域 1 ≤ m ≤ n−3 は τ₂ = m−n+2 < 0 と同値。m ≥ n−2 では τ₂ ≥ 0 により d ∈ {0,1} が証明済み閾値 (d≥2 ⟺ t<0 ∧ τ₂<0) から従い、族法則は階段レジームのみを主張する
  - type: related
    target: K3762
    note: 階段の t 座標表示における t = 2n−B は角行パラメータそのもの。階段の実効パラメータは n−m−1、cap の実効パラメータは n−m+1 とちょうど 2 異なる (タワーでは両方 n)
artifacts:
  - path: research/experiments/neartower-0840z-20261229/verify_nt1.py
    role: verifier
    note: R5 の全グリッド検証 (2,557セル, 0 bad, 0 capped)
  - path: research/experiments/neartower-0840z-20261229/verify_delta.py
    role: verifier
    note: R6/R7 の Δ-法則検証 (D1 n非依存・D2 閾値・D3 d再構成・D4 ℓ≤1 帰着、14,399検査)
  - path: research/experiments/neartower-0840z-20261229/probe_fam.py
    role: explorer
    note: U5''' 閉形式の族ごと Δ プローブ (族ごと独立プロセス実行)
  - path: research/experiments/neartower-0840z-20261229/extract_shift.py
    role: verifier
    note: cap shift 機械抽出 (17族、飽和フィルタ・候補共通部分・公式検証)
  - path: research/experiments/neartower-0840z-20261229/extract_shift2.py
    role: explorer
    note: 追加族の shift 抽出 (引数指定、判別テスト含む)
  - path: research/experiments/neartower-0840z-20261229/verify_full.py
    role: verifier
    note: Δ・cap 両閉形式からの d エンドツーエンド検証 (29族・3,885セル・0不一致)
  - path: research/experiments/neartower-0840z-20261229/xcheck_nt.py
    role: verifier
    note: rowengine vs 生 engine クロスチェック 22,048 新セル (K3764 X1 の 10,842セルと合わせ累計 32,890)
  - path: research/experiments/neartower-0840z-20261229/census_ext.py
    role: verifier
    note: d センサス s=17,18,19 (1,172組成, 2プロセス byte-identical)
  - path: research/experiments/neartower-0840z-20261229/famgrid.py
    role: explorer
  - path: research/experiments/neartower-0840z-20261229/famdisc.py
    role: explorer
    note: delay/cap アトラス (s≤36, cmax=20, 族ごとに memo clear)
  - path: research/experiments/neartower-0840z-20261229/NOTES.md
    role: notes
  - path: research/experiments/neartower-0840z-20261229/output/census_ext.txt
    role: output
  - path: research/experiments/neartower-0840z-20261229/output/verify_nt1.txt
    role: output
  - path: research/experiments/neartower-0840z-20261229/output/verify_delta.txt
    role: output
    note: D1-D4 検証結果 + Δ アトラス (14,399検査, bad 119 はすべて cap 行早期ON)
  - path: research/experiments/neartower-0840z-20261229/output/probe_fams.txt
    role: output
    note: U5''' ペアリング規則プローブ 15族 + 判別ケース
  - path: research/experiments/neartower-0840z-20261229/output/extract_shift.txt
    role: output
    note: shift 抽出全ラン (main 17 + probe 15) と U6 公式照合サマリ
  - path: research/experiments/neartower-0840z-20261229/output/verify_full.txt
    role: output
    note: エンドツーエンド検証結果 (3,885 セル・0 不一致)
  - path: research/experiments/neartower-0840z-20261229/output/famgrid.txt
    role: output
  - path: research/experiments/neartower-0840z-20261229/output/famdisc.txt
    role: output
  - path: research/experiments/neartower-0840z-20261229/output/xcheck_nt.txt
    role: output
  - path: research/experiments/neartower-0840z-20261229/engine.py
    role: engine
  - path: research/experiments/neartower-0840z-20261229/rowengine.py
    role: engine
  - path: research/experiments/neartower-0840z-20261229/MANIFEST-sha256
    role: manifest
experiment: research/experiments/neartower-0840z-20261229/
---

# K3765: 準タワー d-law (ℓ≤1 閉形式) と マルチパート rest の Δ-法則 (機械検証)

**スコープ**: pinned engine model 447f639d セマンティクス内。
d(X) = 先頭から連続する all-σ 行の本数 (Row_c(X,y) = H(y+B(X)−c, X, y), σ = s mod 2)。
空組成は退化 (d=∞) として除外。11×11 空盤は管轄外 (UNKNOWN 不変)。
all-σ 判定は K3759 の証明済み境界により有限窓 y ∈ [0, 2s+1] で厳密。

記法: t = 2n − B(X) (B = s+k−1, n = 最大部分)、τ₂ = s − k − 2n + 4。
族 (n, rest, 1^j): rest = n 未満の 2 以上の部分の降順多重集合 (要素数 ℓ、和 r)、
σ = r+ℓ、t = (n−σ)−2j、ρ = (n−σ) mod 2。

## 動機: d センサス s≤19 の非タワー深 d witness

K3764 R1 のセンサスを s=17,18,19 に拡張 (全 1,172 組成、2プロセス byte-identical、
d=3/d=7 引き続き不在) すると、s≥18 で**タワーでない d=8/9 witness** が初出現する:
(9,2,1^7), (8,2,2,1^6), (10,2,1^7), (9,2,2,1^6) (d=8)、
(9,2,1^8), (8,2,2,1^7) (d=9)。これらはすべて「n + 小さい固定 rest + 1 の列」
(準タワー) の形であり、族としての閉形式の探索が本項の主結果 R5 に至った。

## R5 (主結果, 有限全称の機械検証): 準タワー d-law

X = (n, m, 1^j): 最大部分 n、単一の第二部分 m (1 ≤ m ≤ n−3)、j 個の 1:

**d(X) = min( 2·(j − ⌊(n−m−1)/2⌋)⁺, 4·⌊(n−m+1)/4⌋ + 1 )**

検証: 2,557 セル (m ∈ 1..12, n ∈ m+3..m+15, j ∈ 0..16, s ≤ 46, cmax=20)、
反例ゼロ・cap 到達ゼロ (全 d 値が窓認証済み正確値)。

性質:
- **m=1 で K3764 R4 に厳密帰着**: (n,1,1^j) = (n,1^{j+1}) に対し
  2(j−⌊(n−2)/2⌋)⁺ = 2(J−⌊n/2⌋)⁺ (J=j+1)、cap 4⌊n/4⌋+1 も一致。
  R5 は R4 の厳密一般化である。
- t 座標: t = (n−m−1)−2j、ρ = (n−m−1) mod 2 として d = min((ρ−t)⁺, 4⌊(n−m+1)/4⌋+1)。
  **階段の実効パラメータは n−m−1、cap の実効パラメータは n−m+1 (2 の差)**。
- 境界 m ≥ n−2: τ₂ = m−n+2 ≥ 0 なので K3763 の証明済み閾値により d ≥ 2 は不可。
  d = 1 ⟺ t < 0。R5 の有効域 1 ≤ m ≤ n−3 は τ₂ < 0 と正確に一致する。
- 飽和: j ≥ ⌊(n−m−1)/2⌋ + 2⌊(n−m+1)/4⌋ + 1 で d∞ = 4⌊(n−m+1)/4⌋+1。
  階段は偶数刻み、cap は 1 (mod 4) ⇒ この族も d ≡ 3 (mod 4) を生成しない
  (K3764 U1 と整合)。
- 非タワー witness の説明: (9,2,1^8) は R5 で min(2·(8−3), 4⌊8/4⌋+1) = min(10,9) = 9 ✓。

## R6 (機械検証, 第2セッションで格上げ): Δ-法則と d の完全再構成

前版では人手による数表読み取りの「観察」としていた delay 構造を、
オフセット抽出の機械検証に格上げした (verify_delta.py, 14,399 検査)。

**定義**: 族 (n, rest, 1^j) の奇数行 c (c ≤ cap) について、行 c が P(τ) 形を
取る最小の t におけるオフセット base = τ−t は常に c−1 以上の奇数パリティを持ち、
**Δ(rest, c) := (base − (c−1)) / 2** (非負整数) と定義できる。

**機械検証済み主張** (16 族 × n ∈ [σ+2, σ+13) × j ∈ [0,16) × s ≤ 36、
cmax-hit 族は除外、計 14,399 検査):

- **D1 (Δ の n 非依存)**: すべての (rest, c) で Δ は n に依らず単一の値
  (族内の全 feasible n で一致)。delay は rest のみで決まる。
- **D2 (閾値法則)**: 奇数行 c < cap は **t ≤ ρ − c − 2Δ(rest,c)** で all-σ、
  それ以外の t では all-σ でない (違反ゼロ)。Δ=0 で R5 の階段 (ρ−t)⁺ に帰着。
- **D3 (d の完全再構成)**: **d(X) = min( 2·#{奇数行 c ≤ cap : t ≤ ρ−c−2Δ(rest,c)}, cap )**
  (不一致ゼロ)。d は Δ アトラスと cap だけで決まる。偶数行は d の計算に
  不要 (奇数行の閾値列だけで再構成できる)。
- **D4 (ℓ≤1 帰着)**: rest が空または 1 部分のとき Δ ≡ 0 → D3 は R5 を厳密に含む。
- **D5 (cap 行の早期 ON, 観察)**: cap 行 (= cap が奇数のときその行) は
  θ_cap = ρ−cap−2Δ より上の t でも all-σ になることがある (119 セルで観測、
  すべて j ≥ 1)。on-set は行番号について下位集合ではない (prefix でない
  行が ON になり得る) が、d は先頭連続のみを数えるので D3 に影響しない。

**Δ アトラス (機械読み取り, verify_delta.txt)**: Δ(rest, c) は c=1,3 で常に 0。
c ≥ 5 の値: (2,2)=1、(2,3)=1、(3,2)=1、(4,2)=1、(5,2)=1、(6,2)=1、
(3,3)=2、(4,3)=2、(5,3)=2、(4,4): c=5 で 2・c≥7 で 3、(5,5): c=5 で 2・c≥7 で 4、
(2,2,2)=1、(3,2,2)=1、(4,2,2)=1、(5,2,2)=1、(6,2,2)=1、(2,2,2,2)=2、
(2,2,3,3)=3、(3,3,2)=2、(4,3,2)=2、(5,3,2)=2、(4,3,3)=2、(4,4,2): c=5 で 2・c≥7 で 3。

**前版の訂正** (人手読み取りの誤り、機械検証で発見):
- (5,5) の delay は 2/1 でなく **2/2** (Δ(5)=2, Δ(7)=4)。
- (2,2,2,2) の delay は 1 でなく **2** (Δ ≡ 2)。
- (4,4) の 2/1 は正しい (Δ(5)=2, Δ(7)=3)。
人手の数表読み取りは 2 箇所誤っていた。数表は必ずスクリプトで検証すること
(K3764 セッションの教訓の再確認)。

**cap の実効シフト** (第3セッションで機械検証済み、閉形式は R8):
cap = 4⌊(n−shift)/4⌋+1。手読み値はすべて機械確認され誤りなし。
shift の閉形式は R8 で解決 (機械抽出・検証済み)。

## R7 (閉形式の機械検証, U5 の部分的解決): Δ の pairsum 公式

**pairsum(rest)** := rest を降順ソートして隣接ペアを作り
Σ min(a,b) − 1 (余った要素は 0)。等価的に Σ(min−1) を最大化するペアリング。

**Δ の閉形式 (31 族で反例ゼロ、29 族は全行検証)**:
- Δ(rest, 1) = Δ(rest, 3) = 0
- **Δ(rest, 5) = Σ_pairs min(貢献, 2)** (貢献 = min(a,b)−1 のペアごとの cap)
- **Δ(rest, c) = pairsum(rest) for c ≥ 7** (検証済み範囲 c ≤ 17)
- Δ は c について非減少

検証 (probe_fam.py, 族ごと独立プロセス, s ≤ 36): 完全検証 29 族
((), (2), (3), (4), (5), (6), (2,2), (2,3), (3,2), (4,2), (5,2), (6,2), (3,3),
(4,3), (5,3), (4,4), (5,5), (2,2,2), (3,2,2), (4,2,2), (5,2,2), (6,2,2),
(2,2,2,2), (2,2,3,3), (3,3,2), (4,3,2), (5,3,2), (4,3,3), (4,4,2)) +
部分検証 2 族 ((6,6), (5,5,2): Δ(5)=2 のみ、Δ(7+) は s≤36 で到達不能)。

**ペアリング規則の判別実験**:
- (4,3,2): 観測 2。隣接ペア (4,3)+(2)=2 vs 交互 (3,2)+(4)=1 → 隣接が正しい。
- (5,3,2): 観測 2。(5,3)+(2)=2 vs (5,2)+(3)=1, (3,2)+(5)=1 → 隣接が正しい。
- (3,3,2): 観測 2。(3,3)+(2)=2 vs (3,2)+(3)=1 → 等しい部分同士が先にペアを組む。
- (4,4,2): Δ(7+)=3。(4,4)+(2)=3 vs (4,2)+(4)=1 → 同上。

**Δ(5) の per-pair cap**: (4,4): pairsum 3 → Δ(5)=2、(5,5): 4 → 2、
(6,6): 5 → 2、(4,4,2): 3 → 2、(5,5,2): 4 → 2。複数ペア族は cap の和:
(2,2,3,3): 1+2 = 3 = Δ(5) ✓。単一ペア (m,m) のみ cap が効く。

**帰結**: テストしたクラス (n, rest, 1^j) の d は、Δ 閉形式 (R7) と D3 により
**残る未知は cap の shift(rest) のみ** で計算可能になった。
例: (n,4,4,1^j): Δ(5)=2, Δ(c≥7)=3 → 奇数行閾値は ρ−5−4, ρ−7−6, ρ−9−6, …
d = min(2·#{t ≤ 閾値}, 4⌊n/4⌋+1)。

## R8 (第3セッション, 機械検証): cap の shift 閉形式と d の完全閉形式

**shift(rest) = Σ_pairs |a−b| + Σ_singletons (m−1) = (r − ℓ) − 2·pairsum(rest)**
(ペアリングは R7 と同じ降順隣接)。よって **cap(rest, n) = 4⌊(n−shift)/4⌋+1**。

機械抽出 (extract_shift.py / extract_shift2.py): 各族の各 n で d-グリッドの
dmax から cap を読み、飽和フィルタ (D3 の帰結: dmax が奇数 ⟺ cap 到達、
打ち切りグリッドは偶数 d で止まる) を通した n のみで shift を特定
(1 n あたり候補区間 [n−cap−2, n−cap+1]、全 n で共通部分を取ってから公式検証)。

- **固有抽出 25 族すべて公式と一致**: (): 0、(m): m−1 (m=2..7)、
  {2,2}: 0、{2,3}/{3,2}: 1、{3,3}: 0、{4,2}: 2、{4,3}: 1、{5,2}: 3、{5,3}: 2、
  {6,2}: 4、{2,2,2}: 1、{2,2,3}/{3,2,2}: 2、{2,2,4}/{4,2,2}: 3、{2,2,5}/{5,2,2}: 4、
  {3,3,2}: 1、{4,4}: 0。手読みアトラス (前々版) の値はすべて機械確認され、
  誤りなし (delay アトラスと対照的)。
- **判別テスト**: {3,3,2} → 1。隣接ペア (3,3)+(2): 0+1 = 1、
  交互ペア (3,2)+(3): 1+2 = 3 は棄却。Δ と同じペアリング規則が cap 側でも作動。
- 曖昧 (飽和 n が少なく候補が絞りきれない) だが公式と矛盾なし:
  {2,2,2,2}: 0 ∈ [0,1,2]、{5,5}: 0 ∈ [0,1,2]、{4,4,2}: 1 ∈ [0..3]、
  {4,3,2}: 2 ∈ [1,2]、{5,3,2}: 3 ∈ [1,2,3]、{4,3,3}: 3 ∈ [1,2,3]。
- 未テスト予測 (s≤36 で飽和 n なし): {2,2,3,3}: 0、{6,6}: 0、{5,5,2}: 1。

**エンドツーエンド検証 (verify_full.py, 29 族・3,885 セル・不一致ゼロ)**:
Δ (R7 閉形式) と cap (R8 閉形式) の**両方を閉形式のみ**から計算し
d = min(2·#{奇数行 c ≤ cap: t ≤ ρ−c−2Δ(rest,c)}, cap) を直接 engine 値と照合。
族の多重集合 rest と (n, j) だけから d が完全に再現される。
ℓ≤1 では R5 に、タワーでは R4 に帰着することも閉形式レベルで確認済み
(shift = m−1、Δ = 0 を代入すれば R5/R4 の式が現れる)。

**残る理論課題**: なぜ Δ は min(a,b)−1 のペア和で、shift は |a−b| のペア和か。
Σ(m_i−1) = pairsum + (pairsum + shift) という分解、すなわち
「各ペアの過剰 (m_i−1) が Δ 側 (min−1) と shift 側 (差) に分割される」
構造の力学的導出が U4/U5 全称化の核心になると推定する。


## 予想 (全称・未証明)

- **U4**: R5 はレジーム 1 ≤ m ≤ n−3 の全 (n,m,j) で成立。
- **U5 (R7 の全称化)**: Δ の pairsum 公式は全 rest で成立。未確認点:
  (m,m) m ≥ 6 の Δ(7) が pairsum = m−1 に達するか (s≤36 では到達不能、
  (6,6) の Δ(7) が最初の未確認セル)。Δ(5) の per-pair cap 2 の由来。
- **U6 (R8 の全称化)**: shift = Σ_pairs |a−b| + Σ_singles (m−1) は全 rest で
  成立。テスト済み: 固有 25 族 + 整合 6 族。未確認: {2,2,3,3}, {6,6},
  {5,5,2} (s≤36 で飽和 n なし)、(m,m) m≥6、5 部分以上の族。

## 検証層 (すべて PASS)

X0 pin (engine.py sha256 952fcdae…) / X1' rowengine vs 生engine 新 22,048 セル
(準タワー標本 + s=17..19 センサスから 37 番目ごとの組成、c≤8, y≤26) 不一致ゼロ /
X2 センサス s=17..19 (2プロセス byte-identical、p(s) と一致、witness 和チェック) /
X3 R5 全グリッド 2,557 セル 0 bad / X4 R2/R3 s≤19 (336 C組成) 反例ゼロ
(K3764 kit class_d2.py smax=19) / X5 族グリッド・アトラス出力 /
X6 Δ-法則 D1-D4 14,399 検査 (bad 119 はすべて D5 cap 行早期ON、D1-D4 は違反ゼロ) /
X7 U5''' 閉形式 31 族プローブ反例ゼロ /
X8 shift 機械抽出 (固有 25 族すべて公式と一致、判別 {3,3,2}→1 で隣接ペアリング確認) /
X9 エンドツーエンド d 再現 29 族 3,885 セル 0 不一致 (Δ・cap 両閉形式のみ使用)。

## エピステミック状態

pinned engine model 447f639d セマンティクス内のみ。11×11 空盤は管轄外
(UNKNOWN 不変)。verdicts 不消費・n11 全行 adoption-pending scratch・
WIN/LOSS 判定は chain owner 専権。check.py/build.py 未実行 (PC 到達不可)。
R5 は証明済み決定窓による有限全称の機械検証 (2,557 セル) であり全称定理ではない
(全称版は予想 U4)。R6 (D1-D4) は 16 族 × 有限グリッドの機械検証であり、
D2/D3 の全称版は未証明 (ただし ℓ≤1 では D4 経由で R5 の検証範囲と一致)。
R7 (Δ) は 31 族、R8 (shift) は固有 25 + 整合 6 族の有限検証であり、
全称公式の主張はそれぞれ U5/U6 予想。エンドツーエンド再現 (X9) も
29 族 × 有限グリッドの機械検証である。
D5 は観察 (119 セル、j ≥ 1)。
R5 の証明の道筋は K3762/K3763/K3764 と同じ窓/尾分解帰納が候補 (子の t は
{t−1,t+1,t+2} に留まるため C∪{τ₂=0} 境界の行分類で閉じる見込み) が、多セッション規模。
R6 の Δ が「なぜ pairsum になるか」の力学的説明は未着手 (D2 の閾値法則と
ペアリング構造の接続が次の理論課題)。
