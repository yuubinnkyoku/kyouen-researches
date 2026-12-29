# cm7-eighteenpile-0525z-20261229 — 18パイル族 (n,1^17) j=16 完全閉形式地図 (K3755)

参照行塔 (n,1^{j+1}) の j=16 ステップ。X_w(n,y) = H(y+w, (n,1^17), y) の
完全閉形式地図 (定理X) と K3749 統一例外族則の j=16 検証。
**K3754 準多項式予測 count(16)=112 が最初の未検証点で正確に成立**。

## 主結果

- 例外 112 = FAM 72 + CROW 36 + SATB 4 + STEP0 0 (j偶で STEP0 不出現・予想どおり)。
- 例外数 112 は K3754 閉形式 j≡0(4): j(3j+8)/8 = 16·56/8 = 112 に正確一致
  (法則の領域計算・条項別も FAM 72・CROWvis 36・SATB 4・STEP0 0 すべて一致)。
- 法則集合 == 発見集合 EXACT (n≤23, −4≤w≤72, y≤100 のセルレベル比較)。
- 例外表は j≥10 で 7 点連続 (j=10..16) で法則から完全再現。

## 地図 (j=16, j偶)

- c = [n偶]・B(n) = n+17+c・帯 {2,3,4}∪({6..35}∖{1mod4}) (2j+3=35 は 3mod4 で帯入り・jパリティ則どおり)
- 特殊 9 元素 {1,5,...,33} (j=15 と同集合・3ステップ連続で不変)
- (B): n偶→C(1)・n奇→Ones(n+17−4i, 0)
- プラトー k = n−2⌈(j+1)/2⌉ = n−18 (w=2j+5=37..n+17)
- 階段 8 段 (⌊(j+1)/2⌋=8): w=n+19+2s → k=n−20−2s (s=0..7)
- 安定化 w≥n+2j+2=n+34 → [n偶]

## 検証 (全 BAD/FAIL=0)

| チェック | 規模 | 結果 |
|---|---|---|
| 例外探索 (find_xexc) | n≤23, −4..72, y≤100 | 112 行 |
| 法則表 vs 発見集合 (gen_xmap) | 112 行 | EXACT・全行 engine-assert BAD=0 |
| アンカー (verify_xmap) | 110,594 cells | BAD=0 |
| 恒等式+シグネチャ (verify_xidentity) | 192,338 pts・4窓 | BAD=0・シグネチャ 354 |
| エスカレーション (verify_xsat+extra(3)) | 1,797,690 pts (n≤26..42) | BAD=0・シグネチャ 354 のまま (+0 が 5 窓連続) |
| ランダムスポット | 2,980 点 | BAD=0 |
| オートマトン再帰 | 55,044 cells | BAD=0 |
| 安定化 | 13,530 cells | BAD=0 |
| 階段 | 3,075 cells | BAD=0 |
| FAM 価値 | 72 行 (y≤52) | BAD=0 |
| CROW 価値 | 318 行 (w≤72) | BAD=0 |
| SATB 価値 | 4 行 | BAD=0 |
| STEP0 不存在 | k=0 特殊行 4 行は CROW C(0) break・構造的に n偶 k=0 は不可能 | BAD=0 |
| NEG-FAM | 147 候補 | FAIL=0・benign 一致 7 (4 (B)型 + 3 (A) SAT-ramp型) |
| NEG-CROW | 148 行 | FAIL=0 |
| 例外表再生成 | n≤23 | 112 正確 |

## 新知見・特記事項

- **(A) SAT-ramp benign 一致の新クラス**: (16,32,k=1), (18,34,k=1),
  (19,35,k=0) で generic (A) SAT(B) ランプが族行パターンと一致
  (例: n=16, w=32: SAT(34)=[0,2,1,1,...]=Zeros(1,1))。j=15 には存在しなかった
  benign タイプ。NEG-FAM 分類器は (B)型/(A)型両方を識別する。
- CROW の可視特殊行に k=0 行 (3,21),(7,25),(11,29),(15,33) が含まれる
  (j偶では k=0 特殊行が FAM でなく CROW 残差に載る・j=14 と同じ機構)。
- j=14 と j=16 で 2j+3 の帯入り・STEP0 吸収・階段の向きの 3 つの
  j パリティ依存構造がすべて再確認 (偶側 2 点目)。

## 再現性

engine pin 447f639d (blob 447f639ded0c0a9e3857518bf643b5657862094d)。
engine.py・Wmap.py は cm7-seventeenpile-0448z kit と同一 SHA。
メモリ制約: engine 比較は n ごとに H.cache_clear()。
verify_xsat.py は窓を分割実行 (0,1 / 2,3) した出力を連結。

## エピステミック定型

pinned engine model 447f639d 内の有限族価値命題。j=16 は全称証明
(有限窓の飽和+強帰納法の主張は K3752 と同じく「saturated finite case
verification」形式)。j≥17 への拡張は予想。11×11 空盤 UNKNOWN 不変・
verdicts 不消費・adoption-pending scratch・WIN/LOSS 判定は chain-owner 専権・
check.py/build.py 未実行 (PC 到達不可・scheduled task)。
