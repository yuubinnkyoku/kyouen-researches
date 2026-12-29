# 2026-12-29 cm7 fastlane col0merge (0115z)

session: 高速レーン (毎時)。engine pin 447f639d
(git blob 447f639ded0c0a9e3857518bf643b5657862094d)。

## 経緯

前セッション (0040-0050z) は K3732 次課題「反対角線転写の証明」で
T パッケージ (T1-T6: Ψ-law, col-0 identification, uniformity,
frontier) を導出・検証済みで出版前だった。今回はその続行。

開始時に最新 main を取り直したところ、並走レーンが同じ課題領域を
高速で進めていた:

- 5282b7b8 (00:46Z): K3733 転写ゲート分析 (j>=1 無条件ステップは
  構造定理、j=0 ゲートは経験閉形式) + cm7-transfer キット。
- ac8b1ba6 (00:56Z): K3734 単一パイル (n,1) 完全閉形式 (対角座標
  w=R-z、飽和有限ケース検証 + R 帰納で machine-proved) + K3733
  ゲート閉形式の全称化 (系 G)。
- e67d1468 (00:26Z): Research レーンが K3732/K3733/K3734 を別内容
  (empty-circle, fourier, guarded-anchor) で取得済み。

結果として main には K3732/K3733/K3734 の ID 衝突 (2 系統ずつ) が
存在する。本セッションは修正せず記録のみ (renumber は各所有者の
判断)。push 直前の再取得で K3735 も並走レーン (c58db5d7, (n,1,1)
完全マップ) に取得済みと検出したため、本パッケージは K3735 から
K3736 に付け替えた (K3736-K3740 の空きは items コミット走査で確認)。
K3735 定理 F の (B) w<=0 枝は C* の (n,1,1) 特殊例と解析的に一致
(S=n+2, B(n)=S+[S奇]) — 独立手法による第 3 の相互検証として関係付
けた。

## 重複の切り分けと本セッションの成果

K3733/K3734 を精査し、「参照行 (k-1,1) への転写」「単一パイル/(n,1)
の対角閉形式」は先行された一方、「**単一パイルへの併合**」(任意の
パイル形状が総石数に崩壊する方向) が未開拓と判定。前セッションの
T2 (col-0 identification) を R <= z で帰納法により証明 (定理 C)、
さらに任意パイル数・1 パイル尾込みに拡張 (定理 C*)。C を一段下で
使って uniformity U (R<=z+1)、frontier class W (b>=delta) を証明。
strict zone 転写 T は K3733 の j>=1 ステップ + 本項の C で j=0 を
閉じて定理化 (K3734-系G ルートとは独立の第 2 ルート、一致で相互検証)。

補題 SAT (飽和単一パイル) は K3734 定理 D の w<=0 枝の独立導出と
一致、C* の (n,1) 特殊例は K3734 定理 E の飽和枝と解析的同一
(28,080 セルで engine==CxD==E 三者一致を検証)。

経験的観測: C の失敗地図 ((dw,t) z 閾値族)、frontier 偏差の一致
census (delta=2, R 偶の構造、R=2,z=0 崩壊は補題として証明)、
遠方安定化の形状崩壊の反証。

## 検証

全 BAD=0: C-THM 182,520 / C-FORM 182,520 / E-CONS 28,080 / C* 89,355
(全分割形状) / SAT 3,744 / U 26,544 / W 5,236 / TRANS 780,450 /
C3+C4+J1 79,185 / predC 健全性 0 違反。
キット: research/experiments/cm7-col0merge-0115z-20261229/

## 出版

- K3736 (items/K3736-col0-pile-merge-theorems.md): 定理 C/C*/U/W/T
  + 補題 SAT (kind: proposition, status: proved) + 失敗地図の経験的
  観測。
- K3732 への addendum: strict zone 値転写の定理化 (2 ルート) と
  深部値プロファイルの閉形式化を次課題欄に追記。
- 11×11 長期レーン (n11-*) には影響なし。ただし C* により
  「局面の飽和領域での形状崩壊」という枝刈りが一般化された:
  z >= R の局面は総石数のみで値が決まる。11×11 探索がこの領域を
  通る場合は全形状の値が O(1) で書ける (chain-owner 判断に委ねる)。

## エピステミック定型

pinned engine model 447f639d セマンティクス内。定理は証明付き、
失敗地図等は有限窓の経験的観測。11×11 空盤は管轄外 (UNKNOWN 不変)。
verdicts 不消費。adoption-pending scratch。WIN/LOSS 判定は
chain-owner 専権。check.py / build.py 未実行 (PC 到達不可・
scheduled task)。
