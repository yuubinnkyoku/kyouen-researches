---
id: K3047
title: "一般共鳴レイ (k,t) の統一 O(1) 分類 [PROVED+COMPUTED]: 頂点側6位相境界集合 {1/4,1/3,1/2,2/3,3/4} の完全性（15対の線形タイ方程式の厳密列挙、非連続10対は (0,1) 外か既存境界でしかタイしない）+ 対角側 w=(κ−n) mod 4 ごとの有理イベント表の完全分類（μ-argmin 切替・dev-zero・dev-max、w偶7点/w奇8点、分母は {2,3,5,7}、イベント集合は w mod 2 のみ依存し zero/max ラベル反転、w=2@2/3 と w=3@1/3 は三重点、事前ドラフトの「w=0, s*=2/5 切替点」は dev-zero 専用と修正）+ タイ不可能性定理: t≥2 整数なら s*=frac(k/2−π/(2φ)) は常に無理数（ρ∈ℚ ⟹ φ/π∈ℚ ⟹ (t+i)/(t−i) が1のベキ根 ⟹ t∈{−1,0,1} 矛盾、t=1 は s*∈{0,1/2} の唯一の退化レイ）であり全有理イベント点は直撃しない + 統一 O(1) 予測器 (k,t)→(s*,n,w,phase,μ,候補W,勝者,verdict)（Decimal 60桁、閉形式 argmin、TIE-AMBIGUOUS センチネル）+ キャップストーン全コーパス検証: 公刊 slim 1283レコード（0421z/0520z/0920z/0952z、k∈[16,203906]、t∈[5,64902]、band −1..5、s* 全域）で verdict 1283/1283・winner 1100/1100（偶数k全件、rung 集合照合、shadow=true-center sweep best による候補集合完全性の独立検証）・minTT 偏差≤2.1e-13・Wdiag≤1.6e-15、クリーンドメイン外 (t∈{5,10,12,15}) 40件も全件一致"
kind: proposition
status: proved
topics:
- k-ladder
- resonance-rays
- theorem-tt
- diag-window
- vertex-cluster
- winner-map
- eps1
aliases: []
relations:
- type: extends
  target: K3045
  note: 頂点クラスタ位置格子・ファミリー窓閉形式を統一予測器に統合。Thm 1 で6位相境界集合の完全性を閉じ、Thm 4 で勝者写像を全コーパス検証。
- type: extends
  target: K3046
  note: パリティフリー定理A′（diag窓）を候補集合に組み込み、μのブレークポイント構造（共鳴有理点、分母{1,3,5,7}）を w ごとの完全イベント表に厳密化。
- type: extends
  target: K3044
  note: 6位相 minTT 表を予測器に実装し、境界集合の完全性（15対列挙）を新規に証明。
- type: extends
  target: K3039
  note: band-0 D_n プラトー則（W=minTT·cos(4nφ)）を予測器候補に統合。
- type: related
  target: K3031
  note: 奇数k T6（s*<1/4 で NOFAIL）を奇数k verdict に使用。奇数k s*≥1/4 は open のまま。
- type: related
  target: K3048
  note: 交差シフト法則（O(φ) 交差点移動）は本項目の有限φ argmin と補完関係。本項目は per-ray 厳密値、K3048 は区間レベルの法則。
artifacts:
- path: research/experiments/ktpi-unified-predictor-1115z-20261223/notes/unified-classification-proof.md
  role: proof
  note: 証明ノート（§1-8、英語、[PROVED]/[COMPUTED] 区分）。Thm 1 境界完全性、Thm 2 イベント表、Thm 3 タイ不可能性、Thm 4 キャップストーン、11×11 接続メモ、限界。
- path: research/experiments/ktpi-unified-predictor-1115z-20261223/scripts/unified_predictor.py
  role: verifier
  note: 統一 O(1) 予測器 + 全コーパス検証ドライバ（Decimal 60桁、Machin π、Taylor、絶対 tolerance 1e-70 break、TIE-AMBIGUOUS センチネル）。
- path: research/experiments/ktpi-unified-predictor-1115z-20261223/scripts/event_tables.py
  role: verifier
  note: Fraction 厳密イベント表（P1: 15対列挙、P2: wごとの完全イベント表 + 60点/セルスキャンで未列挙スイッチなし確認）。
- path: research/experiments/ktpi-unified-predictor-1115z-20261223/outputs/unified-predictor-verification.txt
  role: certificate
  note: 検証全出力（verdict 1283/1283、winner 1100/1100、minTT 2.1e-13、Wdiag 1.6e-15、mismatch 0行）。
- path: research/experiments/ktpi-unified-predictor-1115z-20261223/outputs/event-tables.txt
  role: certificate
  note: P1/P2 イベント表全出力（w=0..3、dev-zero/dev-max/switch、三重点、P1/P2 PASS）。
- path: research/experiments/ktpi-unified-predictor-1115z-20261223/outputs/MANIFEST-sha256.txt
  role: manifest
  note: 収録2ファイルの sha256（MANIFEST 自体を除く）。
---

# 一般共鳴レイ (k,t) の統一 O(1) 分類（1115z 2026-12-23）

## 概要

1115z高速レーンセッション。K3039（band-0 map）・K3044（6位相
minTT 表）・K3045（頂点クラスタ位置格子・ファミリー窓）・K3046
（パリティフリー定理A′）・K3031（奇数k T6）を単一の O(1) 予測器に
統合し、その構造的裏付けとして (1) 頂点側境界の完全性、(2) 対角側
有理イベント表の完全分類、(3) タイ不可能性定理を証明、
(4) 公刊コーパス全 1283 レコードで verdict・winner を検証した。
stake 8af1c87a の4項目をすべて完了（項目1は機械検証の結果、
事前草案の「8位相統合分割」ではなく w ごとのイベント表に修正して
クローズ）。

## 主結果

1. **[PROVED] Thm 1（頂点側境界完全性）**: 6位相関数
   a2(s)=4s, 2−4s, 2s, 2−2s, 4s−2, 4−4s の15対すべてのタイ点を
   厳密列挙（P1）。連続5対がちょうど {1/4,1/3,1/2,2/3,3/4} を与え、
   非連続10対は (0,1) 外（例: ph0=ph2 @0, ph2=ph4 @1）か既存境界
   （ph0=ph3 @1/3, ph1=ph4 @1/2, ph2=ph5 @2/3）でのみタイ。
   境界集合は完全。
2. **[PROVED] Thm 2（対角側イベント表）**: d_m(s*)=dist(A_m−
   (2m+1)s*/4, ℤ+1/2)、A_m=frac((2m+1)w/4)、m∈{0..3} に対し
   w∈{0,1,2,3} ごとの完全イベント表を Fraction 厳密列挙（P2、
   60点/セルスキャンで未列挙スイッチなし）。
   w偶 {2/7,2/5,1/2,4/7,2/3,4/5,6/7}・w奇
   {1/7,1/5,1/3,3/7,1/2,3/5,2/3,5/7}、分母は {2,3,5,7}
   （2m+1≤7 の周期性）、イベント集合は w mod 2 のみに依存し
   dev-zero/dev-max ラベルが反転（A_m の 1/2 シフト）。w=2@2/3・
   w=3@1/3 は三重点。事前草案の「w=0, s*=2/5 は μ-argmin 切替点」
   は誤りで、正しくは m=2 の dev-zero 専用（両側で argmin=m=2、
   μ=0 は Wdiag 最大エンベロープ点）。
3. **[PROVED] Thm 3（タイ不可能性）**: t≥2 整数と任意の整数 k で
   s*=frac(k/2−ρ)、ρ=π/(2φ) は無理数。証明: s*∈ℚ ⟹ ρ∈ℚ ⟹
   φ/π∈ℚ ⟹ e^{2iφ}=(t+i)/(t−i) が1のベキ根 ⟹ ℚ(i) のベキ根
   {±1,±i} ⟹ t∈{−1,0,1} で t≥2 と矛盾。t=1（φ=π/4, ρ=2）は
   s*=frac(k/2)∈{0,1/2} が有理になる唯一の退化レイ（s*=1/2 は
   境界直撃、予測器ドメインから除外、コーパスに該当レコードなし）。
   帰結: 予測器の全不等号は t≥2 で厳密でよい。
4. **[COMPUTED] Thm 4（キャップストーン検証）**: 統一予測器
   (k,t)→(s*,n,w,phase,μ,候補W,勝者,verdict) を公刊 slim
   コーパス1283レコード（0421z 604+0520z 378+0920z 467+0952z 29、
   再出版なし、k∈[16,203906]、t∈[5,64902]、band −1..5、s* 全域）
   で検証: **verdict 1283/1283（偶数k 1100 含む FAIL-cand 78・
   奇数k 183 すべて NOFAIL）、winner 1100/1100**（予測ファミリー
   rung 集合と記録 shadow rung 集合の照合。shadow は true-center
   sweep best のため候補集合完全性の独立検証になっている）、
   minTT 相対偏差≤2.1e-13・Wdiag≤1.6e-15・Wbest≤2.1e-13。
   クリーンドメイン外（t∈{5,10,12,15}）の40件も全件一致
   （証明外の経験的拡張として申告）。
5. **[SPEC] TIE-AMBIGUOUS センチネル**: Thm 3 が除外するのは
   有理イベント点のみ。有限φでの非有理クロスオーバーでの厳密タイ
   （W_cand=minTT、c_1..c_7 は無理定数で O(φ) シフトは Thm 3 無関係）
   は予測器が黙って解決せずフラグする（コーパスでは0件、78 FAIL-cand
   はすべて argmin=ZS）。

## 現在の根拠

- 証明: notes/unified-classification-proof.md（§1-8、英語）。
- 検証: outputs/unified-predictor-verification.txt（1283レコード）、
  outputs/event-tables.txt（P1/P2 PASS）。
- 依存データは再出版なし（0421z/0520z/0920z/0952z キット slim
  出力をパス参照）。
- 奇数k minTT 数値モデル 2sin(max(4s*,1−2s*)φ) は183レコードで
  ≤2.1e-13（K3031 理論の数値クロスチェック）。

## 限界

- 候補集合完全性の証明はクリーンドメイン（n=0: t≥18, n=2: t≥25,
  n=6: t≥45、n 単調）。ドメイン外一致（t∈{5,10,12,15}）は証明で
  はない。
- Thm 3 は有理イベント点のみを除外し、有限φでの厳密クロスオーバー
  タイは TIE-AMBIGUOUS フラグで申告（除外ではない）。
- 奇数k verdict は s*<1/4 の K3031 T6 による NOFAIL 固定。
  奇数k s*≥1/4 は定理・コーパス外で open。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・adoption-pending
  scratch 不変。長期レーン採用時の契約点は TIE-AMBIGUOUS と
  t=1 除外のみ。
