# caps-root-skeleton-independent-20261230 — K8148 実根骨格の独立検証 (fast lane)

**位置づけ。** 本キットは K8148 (caps-root-skeleton・2026-12-30 1240z
セッション) の主結果群を**別証明レーンで独立検証**する
(K8147 が K8145 に対して行ったのと同じ交叉レーン検証パターン)。
**結果: ALL GATES PASS に加え、K8148 センサス 1 行 (jk=3 cross) の
データ誤り (端点根の二重カウント) を発見・精密に特徴づけた
(定理 Lemma S・系1・系2 は影響を受けない。下記コリジェンダム)。**

## 独立検証の構成 (V0-V6・fail-closed・ALL GATES PASS)

- **V0**: 入力整合。`input/` の 3 JSON は K8148 出版出力のバイト一致
  複製 (sha256 が K8148 MANIFEST と 3/3 一致)。
- **G0**: 手書き Sturm 実装の単体テスト (既知答 3 例 + 固定シード乱数
  8 多項式 × 4 区間、sympy count_roots との交叉実装比較 41 ok・2 skip
  (skip は区間端点が根の慣行差の明示的記録))。
- **V1 (K8148 が直接検証していなかった強いチェック)**: per-jk 多項式
  恒等式 expand(derive_P − product_form) == 0 を jk=2..60 両族 118 例
  で全確認。K8148 の Lemma S 恒等式検証は半整数点での値の一致のみ
  (fl 点 < deg) であり、多項式としての恒等性は本レーンが初めて直接錨止め。
- **V2**: Lemma S の積形式経由での再導出: O_n(k+1/2)=0・FF 全因子負
  (k−half−1/2−j < 0, j=0..fl−1)・quad_k ≠ 0 (分数部 ±1/4)・
  sign P(k+1/2) = (−1)^fl·sign(quad_k) を 118 例で全確認
  + K8148 の点ごとの値恒等式 (simplify = 0) も 118 例で再現。
- **V3**: 手書き Sturm による完全センサス再構成 (jk=2..40 両族 78 行)。
  鎖の構成 (Poly.div による擬似剰余)・Horner 評価・符号変動カウント
  すべて独自実装 (sympy sturm/count_roots は不使用)。出版 78 行と
  9 フィールド (deg/n/fl/skeleton_signs/interval_counts/below_all/
  above_jk/sign_at_jk/total_real) で比較し **77 行が完全一致**。
  全行 squarefree も新規確認 (慣行の曖昧さなし)。
- **V4**: 第 2 アルゴリズム (CRootOf 実根隔離・有理数との厳密比較) で
  jk=2..30 両族 58 行の区間根数を再計算し **57 行が出版と完全一致**
  (jk=30 まで、高 jk は隔離コストが超線形で未実施)。V3 とも全行一致。
- **V5**: 法則統計を V3 センサスから再計算し出版 laws JSON と全項目
  (偶奇違反 0・flip_mismatch 2・最終区間違反 2・count_gt2 0・
  above_jk_not1 []・windows 78 行の twos/flip 全一致) で一致。
  反転位置 k* は整数演算 (isqrt(8n+9)) で再計算し、K8148 の float 版と
  全行一致。flip_mismatch 2 例 = cross jk=8 (flips=[0,2])・jk=10
  (flips=[0,3]) は K8148 README 記載の I_0 追加反転と完全に同一。
  最終区間違反 2 例 = jk=9 両族 (n≤7 境界・README 記載と同一)。
- **V6**: side rule・衝突条件を jk=14..40 で再計算。
  **jk=14..30 は CRootOf による厳密分類** (窓 (pole−2/5, pole+2/5) 内の
  根を有理数比較で特定、nroots 浮動小数点を排除 — K8148 より強い)。
  jk=31..40 は出版と同一の nroots 法 (再現レーン・開示済み)。
  side_ok 378 / side_bad 2・衝突 偽陰性 0 / 偽陽性 14 が出版と完全一致。
  side_bad 2 例は jk=40 両族の極 k=8 (侵食直後・|δ| 大の線形化破綻例で
  K8148 の記載と同一)。

## コリジェンダム (K8148 センサス 1 行・定理は不影響)

**jk=3 cross 族: P(t) = (t−3)(t−2)** であり、根 t=3 が区間端点 (= jk)。
sympy count_roots の閉区間慣行により、出版 census 行
`interval_counts=[2], above_jk=1, total_real=3, sign_at_jk=−1` は
**根 t=3 を最終区間 [1/2, 3] と above [3, ∞) の両方で二重カウント**
している (真の実根は {2, 3} の 2 個)。また sign_at_jk=−1 は
`1 if P(jk) > 0 else −1` の else 節が P(jk)=0 を黙って −1 に写したもの。
**修正値 (above は [jk, ∞) 閉の慣行を維持):**
`interval_counts=[1], above_jk=1, total_real=2, sign_at_jk=0`。
全 78 行の走査で端点根はこの 1 行のみ (他 77 行は全端点で P ≠ 0)。

影響範囲:
- Lemma S (k=1..fl): jk=3 は fl=0 で空前提・不影響。系1: jk=3 に内部
  区間なし・不影響。系2: 証明が P(jk) < 0 を前提とするため jk=3 cross
  (P(jk)=0) は適用範囲外。**系2 の正しい適用範囲は jk ≥ 4 両族**
  (jk=3 num は P(3)=−12 < 0 で成立、jk=2 は P(2) > 0 で別符号論法)。
- K8148 README/item の散文表現「P(jk) < 0 (jk=2..40 両族で機械確認)」
  「above_jk = 1: jk ≥ 3 両族のすべて」は jk=2 (P(2) > 0) と
  jk=3 cross (P(3)=0) で正しくない。正確には **P(jk) < 0 ⟺ jk ≥ 4**
  (jk=2 は正、jk=3 num は負、jk=3 cross は零)、above_jk = 1 は
  jk ≥ 4 (開区間慣行) または jk ≥ 3 (閉区間 [jk, ∞) 慣行 + 修正
  interval_counts)。なお README の「156 例」も 78+40=118 例の誤記。
- 法則統計・windows・side rule・衝突条件・twos 窓: jk=3 cross は
  fl=0・法則チェックの適用範囲外のため**すべて不影響** (V5 で出版と
  完全一致を確認)。
- 本キットは K8148 のファイルを変更しない。コリジェンダムの上流への
  適用 (census JSON の再生成 + MANIFEST 更新) は root-skeleton レーン
  の判断に委ねる。適用された場合、本キットの V0 が参照する sha256 は
  出版時点の値であることに注意。

## スコープ / 主張しないこと

- 主張 (検証として): K8148 の定理 (Lemma S・系1・系2)・センサス・法則
  統計・side rule・衝突条件の独立確認 (別証明レーン 2 本)、jk=2..30 の
  第 2 アルゴリズム一致、jk=3 cross 行のデータ誤りの発見と修正値の提示。
- **主張しない**: 区間根数上界 2 の全称証明・side rule C1・衝突条件 C2・
  twos 窓法則の証明 (K8148 と同じく予想/経験則のまま)・新規閾値・
  jk ≥ 31 の CRootOf 交叉確認 (nroots 再現のみ)・11×11・ゲーム勝敗。
- check.py / build.py は今回の実行環境から PC に到達できなかったため
  未実行 (標準開示)。

## ファイル

- `scripts/verify_root_skeleton_independent.py` — 検証器 (V0-V6・全ゲート)
- `input/root_skeleton_{census,identity_ext,laws}.json` — K8148 出版出力の
  バイト一致複製 (V0 が sha256 を K8148 MANIFEST と照合)
- `output/rsi_verification.json` — ゲート報告 (all_pass: true・
  コリジェンダム行の修正値を含む)
- `output/rsi_checkpoint.json` — 行ごとの再現データ (78 行センサス・
  58 行隔離・side 分類・deltas 統計)
- `MANIFEST.sha256` — チェックサム

## 再現

```sh
python scripts/verify_root_skeleton_independent.py --stage all --max-seconds 250
```

チェックポイント方式: 実行は行単位で `output/rsi_checkpoint.json` に
保存され、同一コマンドの再実行で再開する (V4 の高 jk は 1 行 75 秒
超・合計 ~10 分、それ以外は ~5 分)。環境: Python 3.12.14・sympy 1.14.0。
端点根行 (jk=3 cross) は CRootOf 隔離レーンで処理し、開区間内部 +
[jk, ∞) 閉の慣行を明示的に採用 (検証器コメント参照)。

キット: `caps-root-skeleton-independent-20261230` (fast lane 1230z)。
エピステミック状態: 11×11 空盤 UNKNOWN 不変・verdicts 不消費・
全行 adoption-pending scratch・WIN/LOSS 判定は chain-owner 専権・
check.py/build.py 未実行 (PC 到達不可・scheduled task)。
