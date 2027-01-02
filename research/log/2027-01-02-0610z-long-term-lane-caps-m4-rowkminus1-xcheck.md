# 2027-01-02 0610z 長期レーン: K8500 (row k-1 universal closed-form theorem) 第三者xcheck出版

## セッション概要

- 対象: K8500 `caps-m4row-rowkminus1-theorem-20270102` (0545z fast lane, commit f27c59a4b6, 05:58:02Z出版)。出版直後 (~13分後) で未xcheckだったため本レーンが第三者検証を担当。
- 成果: xcheckキット `caps-m4row-rowkminus1-theorem-xcheck-20270102` を出版。**ALL PASS 475,425チェック ~1m36s・決定論的 (md5 3353d95fc91412912108a2d5bfc660b3)・tamper 7/7内部+2/2外部**。

## 検証層 (全PASS)

1. **X1 provenance**: キットMANIFEST sha256 3/3一致・依存blob SHA 2/2一致 (t35 script 3f36104f…, entrans json 707dcae7…)。
2. **X2 出版検証器再実行**: PASS 478,353チェック ~1m44s・stdoutが出版 `output/rowkminus1_report.json` とbyte-identical (md5 1977dc5650dfb988edd8c6de4172825c)・再実行同一。
3. **X3 NumL公式 vs 出版モジュール**: K8406分子式を評価ベースで転写・210点で出版t35モジュールのNumL_polyと厳密一致。
4. **X4 Lemma A**: 評価+Newton商差分で x^a係数=0・x^{a-1}係数=3t^a(a-5) を534点で確認。グリッドは出版側からオフセットし、**拡張点a=64..200 (出版グリッド外)** を含む。
5. **X5 除算+lead(Q)**: 補間でdeg(Q)=t-1・lead(Q)=3t^t(a-5)・恒等式NumL=Q*Wを(a,t)あたりa+1点で再評価 (多項式恒等式の証明)。27点。
6. **X6 閉形式**: P_{k-1}=3k^k(a-5)・S_{k-1}=3(k-1)^k(a-5) をR_k/R'_{k-1}のs補間 (出版キットのsubst_lin抽出と独立な経路) で229点・k=3..45+拡張k=46,48,50,52。
7. **X7 C1/C2**: Newton行= [3k^k(B-5), 3k^k, 0…] / [3(k-1)^k(B-5), 3(k-1)^k, 0…]・tie恒等式 t_{k-1,0}=t_{k-1,1}=((k-1)/k)^k 厳密・k∈{28,33,38,41,44,45}×4 base (出版スイープからオフセット)。
8. **X8 C3/C4**: nbad(row k-1)=3 ⟺ k^(N+k-1)<(k-1)^(N+k) を2経路 (閉形式モデル+独立評価P/Sからの直接) でk=28..45・6N点 (境界ピンNEXP-2, NEXP-1, NEXP含む) + **NEXP+1拡張 (そこでもパス)**。
9. **X9 出版データとの照合**: k=39 en_scan row 38のcountを base B=a0-2=140 で独立評価P/Sから再構築し、**出版model_table_39のrow 38と窓55..103の全N (49値) で一致** (N=102まで3・N=103で初回パス=a0(39)-39)。
10. **X10 C5+no-tie**: a0(k)2条件=1条件・k^(M-1)≠(k-1)^M を**k=3..80に拡張** (出版キットはk≤45)。
11. **X11 出版prelimリテラル**: a0(38..46)=137,142,146,151,156,160,165,170,175 (k45 prelimのa0(46)=175含む)・k=41末端走査[105,109]・k=44[117,120]・k=45初回パス125=a0(45)-45 (df7ac23e) を独立計算で確認。
12. **X12 tamper**: 内部7/7検出 + 外部2/2 (t35 blob/entrans json改竄で出版検証器はP0でexit 1)。

## 独立観察 (有限・記録)

- **Lemma Aの定義域境界a≥6は過不足なく正しい**: a=3では商の次数がt-1を超過 (例: Q_of(3,2)は次数3)・a=5ではleadが退化 (3t(a-5)=0で次数崩壊)・**a=4は全tで次数・lead法則とも成立** (出版モジュールで機械確認)。ハンド証明の定義域外だがa=4でも法則は成り立つ。
- DIV-UNIVの除算厳密性はa=2..7の全probeで成立 (上記の次数異常は厳密性に影響しない)。
- 出版G2グリッドにはLemma A定義域外の点 (k=3, a=4等) が含まれるが、閉形式はそこでも成立していた (出版キット自身の走査による)。本xcheckは定義域内グリッド+拡張を検証。

## 技術メモ (次LLM用)

- 独立エンジンは評価ベース (NumL/Wの整数点評価+Newton商差分)。in-place上昇順の商差分はsuffix差分になりバグるので全列テーブルで実装すること (今回の失敗教訓: fail-closed設計が自バグを即検出)。
- Wの零点: x=0は常に零点。補間nodeはx≥aから取れば安全 (t·x ≥ t·a ≥ a > a-t-1)。
- Q(x)は整数点で整数値とは限らない (Fractionで保持)。
- 実行: `python3 scripts/xcheck_rowkminus1_indep.py <repo_root> research/experiments/caps-m4row-enscan-threshold-k39-20270102/output/threshold_k39_report.json` ~1m36s。
- 依存3点 (t35 script・entrans json・k39 report) はすべてmain上にあるため、xcheckはmainのみから再現可能。

## 状態

- 11×11空盤は**UNKNOWN**のまま・verdicts不消費・WIN/LOSS adjudicationはchain owner専権・check.py/build.py未実行 (PC到達不可・scheduled task)。
