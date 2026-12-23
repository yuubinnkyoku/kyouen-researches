# ktpi-unified-predictor-1115z (2026-12-23)

一般共鳴レイ (k, t) の勝者窓と verdict を (k, t) だけから O(1) で返す
統一予測器と、その構造的裏付けとなる有理イベント点の完全分類。

K3039 (0652z, band-0 map)・K3044 (0952z, 6位相 minTT 表)・
K3045 (0920z, 頂点クラスタ位置格子とファミリー窓)・K3046 (1015z,
パリティ自由 Theorem A')・K3031 (0520z, 奇数k T6) を統合し、
「実験→予想→全称証明→独立検証」の形に閉じたキャップストーン。

## 主結果

1. **[PROVED] 頂点側境界の完全性 (Thm 1)**: 6位相表の境界集合
   {1/4, 1/3, 1/2, 2/3, 3/4} は完全。15対の線形方程式を厳密列挙し、
   非連続対は (0,1) 外か既存境界でしかタイしない (P1)。
2. **[PROVED] 対角側イベント表 (Thm 2)**: w = (κ−n) mod 4 ごとの
   μ-argmin 切替・dev-zero・dev-max の完全な有理イベント表
   (w 偶: 7点, w 奇: 8点、分母は {2,3,5,7}、w=2/2/3 と w=3/1/3 は三重点)。
   イベント集合は w mod 2 のみに依存し、zero/max ラベルが反転する。
   事前ドラフトの「w=0, s*=2/5 は切替点」は dev-zero 専用と修正確定。
3. **[PROVED] タイ不可能性定理 (Thm 3)**: t ≥ 2 整数なら
   s* = frac(k/2 − π/(2φ)) は常に無理数。証明: ρ ∈ ℚ ⟹ φ/π ∈ ℚ
   ⟹ (t+i)/(t−i) が1のベキ根 ⟹ t ∈ {−1,0,1} と矛盾。
   t=1 (φ=π/4) は s* ∈ {0, 1/2} が有理になる唯一の退化レイ。
   系: 予測器の全不等号は厳密でよい。
4. **[COMPUTED] キャップストーン検証 (Thm 4)**: 公刊 slim コーパス
   1283 レコード (0421z/0520z/0920z/0952z、再出版なし) に対し
   **verdict 1283/1283、winner 1100/1100 (偶数k全件、rung 集合照合)**、
   minTT 偏差 ≤ 2.1e-13、Wdiag ≤ 1.6e-15。
   k ∈ [16, 203906]、t ∈ [5, 64902]、band −1..5、s* 全域。
   クリーンドメイン外 (t ∈ {5,10,12,15}) の40件も全件一致。
5. **[SPEC] TIE-AMBIGUOUS センチネル**: Thm 3 が除外するのは有理
   イベント点のみ。有限φでの非有理クロスオーバーでの厳密タイは
   予測器が黙って解決せずフラグする (コーパスでは0件)。

## 構成

- scripts/unified_predictor.py — 統一 O(1) 予測器 + 全コーパス検証ドライバ
  (Decimal 60桁、Machin π、Taylor、絶対 tolerance 1e-70 break)。
- scripts/event_tables.py — Fraction 厳密イベント表 (P1/P2、
  60点/セルのスキャンで未列挙スイッチなしを確認)。
- outputs/unified-predictor-verification.txt — 検証全出力。
- outputs/event-tables.txt — イベント表全出力。
- notes/unified-classification-proof.md — 証明・理論・限界。
- outputs/MANIFEST-sha256.txt — 出力 sha256。

## 再現

```
python3 scripts/unified_predictor.py --root REPO_ROOT \
  --out outputs/unified-predictor-verification.txt
python3 scripts/event_tables.py --out outputs/event-tables.txt
```

依存データは既刊キット (0421z/0520z/0920z/0952z) の outputs を参照
(本キットには再録しない)。所要時間: 各数秒〜1分。

## 11×11 レーンへの接続メモ

本予測器により、共鳴レイごとの窓探索が不要になる。11×11 空盤の
status は UNKNOWN のまま、verdicts は不消費、adoption-pending scratch
は不変。長期レーンが採用する場合の契約点は TIE-AMBIGUOUS センチネル
と t=1 除外のみ。
