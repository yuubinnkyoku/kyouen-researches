# caps-winnermap-universal-20261230

高速レーン (2026-12-30 17:0xZ)。caps (固定幅 w=3) の **below-Φ(3) 勝者マップを
全 q・全 j ≥ 2 に拡張**し、K8159 の「q ≤ 4.1e22」の上限を撤廃するキット。
K8160 (閉形式 + 二分法の全称化) と K8145 G1b (engine 恒等式の全 jk 定理) を
組み立てるだけで到達する (新しい per-row マシナリは不要)。
あわせて **K8159 README の勝者割当コリジェンダム** (左右入れ替え) を記録する。

## 主定理 UWM (全称・全 q・engine 級)

すべての j ≥ 2 について、block j = [q\*_{j−1}, q\*_j) における
below-Φ(3) 勝者は

```
B(2,2)      on [q*_{j−1}, cross(j+2))     (主対角が左半分)
B(j+2,1)    on [cross(j+2), q*_j)        (ラダー直下 rung が右半分)
```

閉形式 (K8160 定理1・全 j):

```
q*_j       = 2^j·(2j+3)   + ⌊j(j−1)/4⌋      (j ≥ 1)
cross(j+2) = 2^j·(2j+1)   + ⌊j(j−1)/4⌋      (j ≥ 2)
```

rung (j+2,1) = profile (t−j−2, t−1, t) が Φ(3) を超える ⟺ q ≥ q\*_j (全 j)。

**これにより w=3 below-Φ(3) 勝者マップは任意の q で陽公式により決定される**
(K8151: q ≤ 3.4e19 → K8155: 1.4e20 → K8159: 4.1e22 → 本キット: **全 q**)。

### 組立 (すべて既出版の全称定理・新規は (v) のみ)

1. **(i) engine 恒等式 (全称)**: num_jk = A·P/Q − (jk+3)・
   Δ_jk = A·P/Q − (jk−3) が全 (t, jk) で成立 (K8145 G1b・WM1 で自己完結再検証)。
2. **(ii) 二分法 (全称・K8160 定理4)**: num ≤ −1 on [jk, t\*)・num ≥ 2 on [t\*, ∞)・
   Δ ≤ −2 on [jk, tc)・Δ ≥ 2 on [tc, ∞)。決定整数は閉形式 (K8160 定理1)。
3. **(iii) engine 規約 (K8062・定義級)**: rung (jk,1) が Φ(3) を超える ⟺ num ≥ 2。
4. **(iv) K8069 BT 組立 (全称)**: below-Φ(3) ティア = max{L, B(2,2)}、
   L = Φ(3) 直下の rung。block j では rung (j+1,1) は超過済み
   (q ≥ q\*_{j−1}・(ii)+(iii))・rung (j+2,1) は未超過 (q < q\*_j) なので
   L = B(j+2,1) (ラダー単調性 K8053/K8069)。B(j+2,1) vs B(2,2) は
   Δ 二分法 (ii): **B(2,2) が勝つ ⟺ q < cross(j+2)**。
5. **(v) block 内含有 (新規・初等・全称)**:
   `cross(j+2) − q*_{j−1} = 2^{j−1}(2j+1) + D_j`、
   `D_j = ⌊j(j−1)/4⌋ − ⌊(j−1)(j−2)/4⌋ ≥ ⌊(j−1)/2⌋ ≥ 0`
   (床の劣加法性 ⌊x+y⌋ ≥ ⌊x⌋+⌊y⌋、x = (j−1)(j−2)/4・y = (j−1)/2)。
   よって j ≥ 2 で差 ≥ 2^{j−1}·5 ≥ 10 > 0 (左区間は空でない) かつ
   cross(j+2) < q\*_j (差 2^{j+1} > 0)。

### 系 (rank 公式の読み・K8160 系1 と同一の被約構造)

K8060 (ラダー専有補題・全称) + K8062 (組立) により
rank = 3 + #{j : q ≥ q\*_j} が全 q で読める (本キットは閾値側 (ii) と
block 構造 (v) の全称化を供給する側。組立自体の再証明はしない)。

## コリジェンダム: K8159 README の勝者割当

K8159 キット README (caps-band63-70-20261230) の系段落は
「ladder 側 B(j+2,1) が [q\*_{j−1}, cross(j+2)) に、主対角 B(2,2) が
[cross(j+2), q\*_j) に勝つ」と記載しており、**左右が入れ替わっている**。
正しくは B(2,2) が左半分・B(j+2,1) が右半分 (上の主定理 UWM)。
根拠: (a) Δ 二分法の符号 (Δ ≥ 2 ⟺ S(j+2,1) > S(2,2)・q ≥ cross)・
(b) K8151 item 本文の正しい記述「B(2,2) が [q\*_{j−1}, cross(j+2)) を、
ラダー B(j+2,1) が [cross(j+2), q\*_j) を担う (K8069 組立)」・
(c) **直接 engine 計算による block 2..8 全 q 4868 点の走査 (WM5・違反 0)**。
K8159 item のスコープ主張・全ゲート結果には影響しない
(G7 は「cross が block 内に厳密に含まれる」のみを検査しており、
勝者割当は検査していない)。本コミットで K8159 README の当該文を
修正済み。

## ゲート (WM1–WM8・fail-closed・ALL GATES PASS・チェックポイント分割)

| ゲート | 内容 | 規模 |
|---|---|---|
| WM1 | G1b 全 jk シンボリック恒等式の自己完結再検証 (num = A·P/Q−(jk+3)・Δ = A·P/Q−(jk−3)・全 (t,jk)) | 4 checks |
| WM2 | **engine 恒等標本 jk=71..500** (t = jk+1..jk+8 × 2族・厳密 Fraction): engine 値 = 代数値。出版 engine 帯 (jk ≤ 70) を超える行の engine 結合 | 6880 checks |
| WM3 | 決定整数符号 jk=71..500 (積形式 bigint): P(t\*−1) ≤ 0 < P(t\*)・P(jk) < 0・t\*/tc = 閉形式 (K8160 CF2 の新帯自己完結再実行) | 2580 checks |
| WM4 | block 構造 j=2..1000 (O(1)/行): cross 恒等式・block 内含有・分解式・D_j ≥ ⌊(j−1)/2⌋・差 ≥ 10・単調・増大 > 2 | bad = 0 |
| WM5 | **勝者マップ直接 engine 走査: block 2..8 全 q 4868 点** (候補 = rung (j+1,1),(j+2,1),(j+3,1) + B(2,2)・below-Φ(3) フィルタ・期待勝者と一致) + 境界確認 (rung (j+1,1) 超過・(j+2,1),(j+3,1) 未超過・B(2,2) < 2Φ(3)・全 q) + block 9..12 端点 16 点 | 4884 q |
| WM6 | 決定整数における engine 級二分法 jk=4..14 (直接 engine 値): num(t\*−1) ≤ −1・num(t\*) ≥ 2・Δ(tc−1) ≤ −2・Δ(tc) ≥ 2。K8160 CF7/CF9 (jk=4..10) を jk=14 に延伸 | 44 checks |
| WM7 | 出版回帰: q\*_j j=1..68 (engine 帯)・cross jk=4..70・K8089 root 行 jk=23..60 vs 閉形式 | bad = 0 |
| WM8 | オフセット恒等式の閉形式版 jk=4..502: cross(jk) = q\*_{jk−2} − 2^{jk−1}・tc(jk) = t\*(jk) − 2^{jk−1} | bad = 0 |

交叉確認 (キット外): WM3 の決定整数は K8160 出版 json
(closedform_verification.json・new_values jk=71..500) と 430 行×4 値すべて一致。

## 実行

```sh
python3 scripts/verify_winnermap_universal.py --max-seconds 240
# チェックポイント分割: 繰り返し実行すると続きから再開
# 依存: sympy (標準ライブラリ + fractions/math のみで計算本体は厳密)
# 今回の実行: 分割 3 回・合計 ~8 分
```

## スコープ (主張しないこと)

- **w ≥ 4**・**d=1/d=0 ティア**・**11×11** (verdicts 不消費)・**ゲーム勝敗**。
- **rank 公式の全 q 拡張**は K8060+K8062 の被約定理経由の「読み」
  (K8160 系1 と同一・組立の再証明は行わない)。
- **block j = [q\*_1, q\*_2) 未満の q** (j < 2 の small-q ティア・K8067 領域)。
- **B(2,2) < 2Φ(3) の全称証明** (本キットは block 2..8 全 q + 端点で確認。
  全称は K8067/K8069 の組立に依存)。
- **jk=3 cross 族** (K8160 と同じく閉形式の枠外)。
- 環境開示: scheduled task 実行 (PC 到達不可)。check.py/build.py 未実行。
  検証器は本キット単体で再実行可能。

## ファイル

- `scripts/verify_winnermap_universal.py` — WM1–WM8 fail-closed 検証器
- `output/winnermap_verification.json` — 最終レポート (all_pass・ゲート別集計)
- `output/winnermap_checkpoint.json` — チェックポイント (WM2/WM3/WM5/WM6 途中記録)
- `MANIFEST.sha256` — SHA-256 簿記
