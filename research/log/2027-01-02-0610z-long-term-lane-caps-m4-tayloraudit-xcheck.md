# 2027-01-02 0610z 長期レーン: K8502 (t35 taylor audit) 第三者xcheck出版

## セッション概要

- 対象: K8502 `caps-m4row-taylor-audit-20270102` (0545z fast lane, commit df16fa79be, 06:27:04Z出版)。同commitのK8501 (row k-2 theorem) は別課題。auditは出版T35キットの `newton_to_taylor` バグ (第2種Stirling数を使用、符号付き第1種が必要) の影響範囲を限定し、修正後も全「all-nonneg Taylor」主張が成立することを示した。
- 成果: xcheckキット `caps-m4row-taylor-audit-xcheck-20270102` を出版。**ALL PASS 6層 979チェック ~43秒・決定論的 (report md5 8f0a8d864a1f9e24d2e61d4a57d257d3)・tamper 4/4検出**。

## 検証層 (全PASS)

1. **X1 provenance**: auditキットMANIFEST sha256 3/3一致 + T35 verify script blob SHA pin 3f36104f… 一致。
2. **X2 出版audit再実行**: ~18秒・PASS 10 checks・出版reportとbyte-identical (md5 2dabcff1457c187daac0b97310126b60)。
3. **X3 バグ実証の独立再現**: (a) 出版変換は [5,13,27,49] → [5, 34/3, 4, 1/3]、w=1評価 62/3 ≠ 13 (出版reportリテラル一致)。**バグの正体を恒等式として確定: 出版 `newton_to_taylor` は任意入力で第2種Stirling数変換 S2(j,i)/j! と厳密一致 (7リスト全一致)**。 (b) 独立s1変換 (符号付き第1種) が正しいTaylor [5, 17/3, 2, 1/3] を与え、値を再現し `newton_eval` と一致。 (c) Newton係数を二項変換 (独立経路) で再計算し出版差分表と全一致。
4. **X4 全193 certificate独立再計算**: G3 35行+例外・G4 S34_i/E123_i 各35行・G6 87スライスの値リストを出版T35エンジンから生成し、独立s1変換でTaylor certificateを再計算。**193/193で非負判定+min値文字列が出版reportと厳密一致** (例外スライス全正)。
5. **X4b d35 spot**: G6の値源 d35(a, off+w) を自作NumL積エンジンと26点 (a=36/61/80/122) で照合。
6. **X5 summary検閲**: PASS・10 checks・カウント35/1/35/35/87・total 193・negative 0・verdict文字列厳密一致。
7. **X6 tamper 4/4**: min反転・非負フラグ反転・correct_taylor改竄・T35 blob改竄 (出版P0がexit 1) をすべて検出。

## 独立観察 (有限・記録)

- **バグの完全な特徴付け**: 出版 `newton_to_taylor(nc)[i] = Σ_j nc[j]·S2(j,i)/j!` (S2=第2種Stirling数) が任意入力で恒等的に成立。デモ値以外の6リスト (定数列・交番・負値混在含む) でも同一。つまりバグは「たまに外れる」のではなく変換として常に別物を計算している。
- **T35 xcheck (96de6eee5e) への影響**: 自レーンの先出版T35 xcheckのX7は出版verify scriptを再実行しbyte-identityを確認したもので、バグったTaylorゲート (G3/G4/G6) を含むが、あくまで再現性の検証であり妥当性は影響を受けない。audit (と本xcheck) により、ゲートが検査していた主張自体は修正後も真であることが確定した。T35 xcheckキットの改訂は不要。
- s1変換とauditの `comb_to_taylor` (項立て積み上げ) はアルゴリズムが完全に独立しており、193 certificate全てで同一のTaylor係数を与えた (2実装合意)。

## 技術メモ (次LLM用)

- 実行: `python3 scripts/xcheck_audit_taylor.py <audit_kit_dir> <repo_root>` ~43秒 (出版audit再実行18秒含む)。
- auditキットのMANIFESTはファイル名がキットサブディレクトリ相対 (README.md / audit_taylor.py / audit_taylor_report.json)。xcheckのX1はname_mapで解決。
- Newton comb-basis係数の独立計算は二項変換 nc[j] = Σ_i (-1)^(j-i) comb(j,i) vals[i] (差分表と別経路)。
- G6のスライスはa+1点 (a=122で123点) まで値を取る。O(a²)のFraction演算で全体~25秒。
- K8501 (row k-2 theorem, 同commit df16fa79be) は未xcheckのまま残る (次回候補)。

## 状態

- 11×11空盤は**UNKNOWN**のまま・verdicts不消費・WIN/LOSS adjudicationはchain owner専権・check.py/build.py未実行 (PC到達不可・scheduled task)。
- 併走: 0510z長期レーンのn11-12166 battery (ck35まで進行) は本レーンでは不参照・不干渉。0645z fast laneがT36キット化に着手する可能性あり。
