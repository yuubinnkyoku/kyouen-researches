# claim 2026-12-25 0945z: grid-spl-classification

- **status: CLOSED**
- session: 2026-12-25 0945z fastlane
- kit: research/experiments/grid-spl-classification-0945z-20261225/
- K item: K3250-grid-spl-classification（本コミットで出版・仮番号 K3249 からの再採番: 出版直前の最新 main で 0910z セッションが K3249（grid-gen-mg-gside）を出版済みと判明）

## claim

K3245の残open question「SPL分裂の標準性: x同変分裂の選択独立な特徴づけ・
全分裂の分類」を解決した定理パッケージ HDIV / SPL-CLASS / SPL-TORSOR /
SPL-UNIQ / SPL-FIBER / SPL-SYM / SPL-SYM2 / SPL-FLIP を出版する。
すべて紙レベルの全称証明つき（kit README §2–§6）で、単一ファイル検証器
（stdlibのみ・約3秒・決定的）が core 3728 + ext 2072 = 5800 ケース
ALL PASS（fail 0・byte-identical 再実行2回確認済み）。

主要な結果:

1. **HDIV**: H | L が常に成立（u_φ = 第二最大値 ≤ 最大値 = v_φ(L)）。
   K[L] = K・Hom_{F₂[x]}(G,K) ≅ K。
2. **SPL-CLASS/FIBER**: x同変セクション全体 = ファイバー μ⁻¹(u)。
   **#splittings = 2^{dim K} = 2^{W−deg L}**。セクション全体は K の torsor。
3. **SPL-UNIQ**: 一位 ⟺ K = 0 ⟺ cof_r 対ごとに互いに素 ⟺ H = 1。
   正準セクションは μ⁻¹。K ≠ 0 なら選択不可避。
4. **SPL-SYM/SYM2**: (1 2) 対称ケースで swap 不変セクションは
   L | lcm(cof_r: r≥3) のときのみ存在。k=2 かつ L≠1 では存在しない
   （swap と両立する分裂構成の no-go）。
5. **SPL-FLIP（新定理）**: φ | L に argmax 同点があるとき、tie-break の
   最小/最大添字は常に異なるセクションを与える（v_φ による証明）。
   センサス 1487/1487。

回帰アンカー: L=1 が core 221（K3245「221」完全一致）・dim K=0 が core 1511
（K3245 mg分布「0: 1511」完全一致 = mg=0 ⟺ K=0 の交叉検証）。
K3245 argmax selector の gcd/ann 性質は ext 2072ケースに拡大確認
（K3245 は core のみ行列検証）。

## verification

- 検証器: `scripts/grid_spl_classification_verify.py`（単一ファイル・
  stdlibのみ・決定的・約3秒）
- 出力: `outputs/grid_spl_classification_verify.json` + `.log`
  （RESULT: ALL PASS・fails=0・5800ケース）
- 決定性: 再実行で `meta.elapsed_sec` 以外 byte-identical（2回確認）
- MANIFEST-sha256 / MANIFEST-dependencies.txt 同梱

## 運用上の開示

- 11×11 空盤の勝敗 UNKNOWN は不変。verdicts は不消費。
- check.py / build.py は未実施（repo checkout を伴わない運用・慣例開示）。
- branch/PR は作らず main に直接反映（repo方針）。
- K番号 K3250 は出版時点の最新 main で空きを確認済み（K3249 は 0910z セッションの grid-gen-mg-gside が取得済みのため再採番）。

## CLOSE

- 出版コミット: 5d0da841（9ファイル）→ 1ba9cb7c（空push修正: 5d0da841 は
  local read の戻り形状誤り（content フィールドでなく text を抽出）により
  9ファイル全て空として push されてしまったため、正しい内容で上書きした。
  最終状態は 1ba9cb7c。
- fetch-back 照合: 9/9 byte-exact（remote raw == local raw・最長 resource.text 抽出）。
- 検証: 5800ケース ALL PASS・fail 0・決定的（byte-identical 再実行2回）・stdlibのみ・約3秒。
- K3250 は出版時点の最新 main で空き確認済み。K3249 は 0910z セッションの
  grid-gen-mg-gside が取得済みのため再採番（log に記録）。
