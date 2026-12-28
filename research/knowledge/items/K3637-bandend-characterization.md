---
id: K3637
title: band-end 特徴付け — 形状定理の完全証明 (単一セル値を除く) と BND-OD の1点帰着
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases: [band-end characterization, shape theorem, ±1 law, BE3 reduction]
relations:
- type: depends_on
  target: K3636
  note: DC (対角線特徴付け)・C2・CB・F1 を above-band 安定化と再帰の証明に使用する
- type: depends_on
  target: K3633
  note: 域内有界性 (アンカー値 ≤ 2) を使用する
- type: extends
  target: K3635
  note: BND-OD の残ギャップを L-NSA (全偏差セル) から BE3 (band-end の単一セル値) に縮小する
- type: extends
  target: K3636
  note: L-framework の再帰・Lipschitz を L定義 (最初のchild-S高さ) から直接証明し、±1法則の両側を定理化する
artifacts:
- path: research/experiments/grandchild-c2-1100z-20261228/PROOF3.md
  role: proof
  note: band-end特徴付けの完全証明パッケージ (BE1/BE2/BE4/BE6/BE7証明・BE5帰着・L再帰・±1法則の両界証明)
- path: research/experiments/grandchild-c2-1100z-20261228/bandend.py
  role: verifier
  note: BE1-BE7 監査器 (s<=11, delta -6..6, h<=12 全BAD=0: anchor-u 428・anchor-2 375・anchor-p 1719)
- path: research/experiments/grandchild-c2-1100z-20261228/Leq.py
  role: verifier
  note: ±1法則検査 (s<=10): A子 {−1:146, +1:102}・BD {−1:34, +1:40}・BZ {−1:48, +1:7}・中央値0件
- path: research/experiments/grandchild-c2-1100z-20261228/output/bandend_s11.txt
  role: data
  note: bandend.py 出力 (全BAD=0)
- path: research/experiments/grandchild-c2-1100z-20261228/output/Leq_s10.txt
  role: data
  note: Leq.py 出力 (ヒストグラム±1のみ・中央0)
---

# K3637: band-end 特徴付け — 形状定理の完全証明 (単一セル値を除く) と BND-OD の1点帰着

## 主結果

対角線 δ = d−z (型D: δ≤0・アンカー(0,−δ)・高さ=d / 型Z: δ≥1・アンカー(δ,0)・高さ=z) 上で、
anchor-u 対角線の **band L を「最初の child-S 高さ」と定義**すると:

- **BE1 (証明済み)**: 高さ 1..L−1 の値は u(X)。mex + C-entry のみで証明 (DC 不要)。
- **BE2 (証明済み)**: 高さ L は band-end: child-S 存在・Cval = u・C-entry = p ∈ S・u ∈ S (child-S 経由)。
  よって v(L) ∈ {2} ∪ {≥3} で、v(L) = 2 ⟺ ¬child-T。
- **BE4 (証明済み)**: 高さ > L はすべて p(X)。L+1 は DC (Cval = v(L) ≠ u ⟹ ¬偏差)、
  L+2 以降は CB 連鎖。**BE3 に依存しない** (v(L) ≥ 3 でも Cval ≠ u なら同じ)。
- **BE6 (証明済み)**: anchor-2: 高さ0が2、以上すべて p (C2 + CB)。
- **BE7 (証明済み)**: anchor-p: すべて p (CB 連鎖)。
- **BE3 (未解決・唯一の開いたセル)**: v(L) = 2 (⟺ band-end で ¬child-T)。

**定理 (BE5帰着)**: **BND-OD ⟺ BE3**。v ≥ 3 は band-end で child-T が発生する場合にしか
起こり得ない (他の全セルの値は BE1/BE2/BE4/BE6/BE7 で {p, u, 2} に確定)。
域外有界性の問題は**各 anchor-u 対角線の最初の child-S 高さの1つの mex 値**に帰着した。

## L再帰の直接証明

child-S at h ⟺ 子が高さ h で stable ⟺ h > L_child (子の形状、v(L_child) ≠ p は
2でも≥3でも成立)。A子は同じ対角線δ・高さh、B子は対角線δ−1・高さh (型D) / h+1 (型Z)。
よって L_X = 1 + min(min_A L_Y(δ), min_B L_Y(δ−1) − (δ≥1?1:0))。型Zの−1オフセットは
B子の高さシフトから直接導かれる。

## ±1法則 (両界証明済み・中央未解決)

**法則 (s≤10 で0例外)**: anchor-u 対角線上のA子は L_Y(δ) ∈ {L_X−1, L_X+1} のみ。
B子 (型D): L_Y(δ−1) ∈ {L_X, L_X+2}、(型Z): L_Y(δ−1) ∈ {L_X, L_X+2}。

- **下界 (証明済み)**: L_Y ≥ L_X − 1 (再帰の min)。
- **上界 (証明済み)**: L_Y ≤ L_X + 1。L_Y ≥ L_X+2 なら子は高さ L+1 で in-band、
  値 u(Y) = p(X): Xの高さ L+1 での child-U。BE4 で v(L+1) = p なので p ∉ S: 矛盾。
- **中央排除 (未解決)**: L_Y = L_X は丁度 child-T-at-band-end 構成 (子の高さ L での値2)。
  **中央排除 ⟺ BE3 ⟺ BND-OD**。

## 機械検証

- bandend.py: s≤11, δ∈[−6,6], h≤12 で BE1-BE7 全BAD=0
  (anchor-u 428本・うち band-end 428・anchor-2 375・anchor-p 1719)。
- Leq.py: s≤10 で ±1法則: A子 {−1:146, +1:102}・BD {−1:34, +1:40}・BZ {−1:48, +1:7}、
  **中央値 (T構成) 0件**。

## 残課題

- **BE3 (中央排除)**: なぜ A子の L が親の L と一致できないか。共通孫スクイーズ
  (L_Z = L−1) では矛盾に至らない。次の攻め方: (1) binding chain (X → W₀ → ... と
  Y → V₀ → ...) の二本の階段のアンカーの関係 (和が1違い・同じ対角線)、
  (2) BE3 を直接 mex 計算で示す (band-end の S の完全決定)、
  (3) 最小反例で BE3 違反を仮定したときの子孫構造の完全展開。

## 運用注記

- 11×11 探索・verdicts は本 item で不消費。WIN/LOSS 判定は chain-owner 専権。
- check.py / build.py は本セッションでは未実行 (PC 到達不可)。
