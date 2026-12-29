---
id: K3765
title: "準タワー (n,m,1^j) の d 閉形式 d = min(2(j−⌊(n−m−1)/2⌋)⁺, 4⌊(n−m+1)/4⌋+1) (1 ≤ m ≤ n−3; 2,557セル・s≤46・反例ゼロ; m=1 で K3764 R4 タロー法則に厳密帰着)。ℓ≥2 マルチパート rest (n, rest, 1^j) では行が対 (2k−1,2k) 単位で all-σ になり閾値に delay が挿入 ((2,2)系: 対2後1, (3,3)系: 2, (2,2,3,3): 3, (4,4)/(5,5): 2+1)、cap は 4⌊(n−shift)/4⌋+1 (shift = m−1 (ℓ=1), 0 ((m,m) m≥3), (2^a) は a mod 2 など) — delay/cap アトラスは有限観察"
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
  - pair-threshold delay structure
  - delay atlas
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
    note: 階段の t 座標表示 d = min((ρ−t)⁺, cap) における t = 2n−B は角行パラメータそのもの。階段の実効パラメータは n−m−1、cap の実効パラメータは n−m+1 とちょうど 2 異なる (タワーでは両方 n)
artifacts:
  - path: research/experiments/neartower-0840z-20261229/verify_nt1.py
    role: verifier
    note: R5 の全グリッド検証 (2,557セル, 0 bad, 0 capped)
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

# K3765: 準タワー d-law (ℓ≤1 閉形式) と マルチパート rest の delay アトラス

**スコープ**: pinned engine model 447f639d セマンティクス内。
d(X) = 先頭から連続する all-σ 行の本数 (Row_c(X,y) = H(y+B(X)−c, X, y), σ = s mod 2)。
空組成は退化 (d=∞) として除外。11×11 空盤は管轄外 (UNKNOWN 不変)。
all-σ 判定は K3759 の証明済み境界により有限窓 y ∈ [0, 2s+1] で厳密。

記法: t = 2n − B(X) (B = s+k−1, n = 最大部分)、τ₂ = s − k − 2n + 4。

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
  タワー (m=1) では両者は n と n+... ではなく n, n で一致する点が非自明。
- 境界 m ≥ n−2: τ₂ = m−n+2 ≥ 0 なので K3763 の証明済み閾値により d ≥ 2 は不可。
  d = 1 ⟺ t < 0。R5 の有効域 1 ≤ m ≤ n−3 は τ₂ < 0 と正確に一致する。
- 飽和: j ≥ ⌊(n−m−1)/2⌋ + 2⌊(n−m+1)/4⌋ + 1 で d∞ = 4⌊(n−m+1)/4⌋+1。
  階段は偶数刻み、cap は 1 (mod 4) ⇒ この族も d ≡ 3 (mod 4) を生成しない
  (K3764 U1 と整合)。
- 非タワー witness の説明: (9,2,1^8) は R5 で min(2·(8−3), 4⌊8/4⌋+1) = min(10,9) = 9 ✓。

## R6 (観察, 法則主張なし): マルチパート rest の delay と cap シフト

rest を n 未満の 2 以上の部分の多重集合 (要素数 ℓ、和 r)、σ = r+ℓ、
t = (n−σ)−2j とすると、ℓ ≥ 2 の族 (n, rest, 1^j) では:

1. **行は対 (2k−1, 2k) 単位で all-σ になる** (t が 2 刻みなので対構造自体は
   ℓ≤1 でも同じ)。ℓ≥2 では対の閾値に**遅れ (delay)** が挿入される:
   対 k の閾値は ρ−2k−2·(以前の累積 delay)。
2. delay アトラス (対2の後 / 対3の後): (2,2): 1/0、(2,3): 1/0、(4,2): 1/0、
   (3,2,2): 1/0、(2,2,2): 1/0、(2,2,2,2): 1/0、(3,3): 2/0、(4,4): 2/1、
   (5,5): 2/1、(2,2,3,3): 3/0。
3. cap は 4⌊(n−shift)/4⌋+1: ℓ=1 では shift = m−1 (m=2..7 で確定)、
   (2,2): 0、(2,2,2): 1、(2,2,2,2): 0、(2,3): 1、(4,2): 2、(3,2,2): 2、
   (3,3): 0、(4,4): 0、(5,5): 0。
4. delay も shift も (t, τ₂) の関数では決まらない (同じ (s,k) の (4,4) と
   (3,2,2) で異なる)。K3764 で既知の「τ₅ は (t,τ₂) で決まらない」と同根の
   深行パラメータ構造の現れと解釈する。

例 ((2,2) 族, n=12): d(t) = 2,4,4,6,8,10,12,13 (t = −2,−4,−6,−8,…)。
対 (5,6) の閾値が −8 に遅れるぶん d=4 の台地が 1 段伸びる。
((8,2,2,1^7) の d=9 はこの族の cap 4⌊8/4⌋+1=9 で説明される。)

## 予想 (全称・未証明)

- **U4**: R5 はレジーム 1 ≤ m ≤ n−3 の全 (n,m,j) で成立。
- **U5**: R6 の delay/cap 構造は rest の多重集合の閉形式で書ける。
  最初の未確認点: (m,m) 系の delay は m=4,5 で同じ 2+1 に見えるが
  (6,6) 以降で飽和するか成長するか。

## 検証層 (すべて PASS)

X0 pin (engine.py sha256 952fcdae…) / X1' rowengine vs 生engine 新 22,048 セル
(準タワー標本 + s=17..19 センサスから 37 番目ごとの組成、c≤8, y≤26) 不一致ゼロ /
X2 センサス s=17..19 (2プロセス byte-identical、p(s) と一致、witness 和チェック) /
X3 R5 全グリッド 2,557 セル 0 bad / X4 R2/R3 s≤19 (336 C組成) 反例ゼロ
(K3764 kit class_d2.py smax=19) / X5 族グリッド・アトラス出力。

## エピステミック状態

pinned engine model 447f639d セマンティクス内のみ。11×11 空盤は管轄外
(UNKNOWN 不変)。verdicts 不消費・n11 全行 adoption-pending scratch・
WIN/LOSS 判定は chain owner 専権。check.py/build.py 未実行 (PC 到達不可)。
R5 は証明済み決定窓による有限全称の機械検証 (2,557 セル) であり全称定理ではない
(全称版は予想 U4)。R6 は有限観察の整理であり、delay/shift の読み取りは
人手による (famgrid.txt / famdisc.txt の数表に基づく)。R5 の証明の道筋は
K3762/K3763/K3764 と同じ窓/尾分解帰納が候補 (子の t は {t−1,t+1,t+2} に
留まるため C∪{τ₂=0} 境界の行分類で閉じる見込み) が、多セッション規模。
