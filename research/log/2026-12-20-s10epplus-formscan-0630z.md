# 2026-12-20 0630z fast lane s11 (task 3): s=10 ep+ 全 364 候補形式の box_q0 符号構造 [PROVED] (K2697)

claim: 2026-12-20-0630z-s10-epplus-formscan-claim (OPEN → CLOSED)。
0610z task 2 (K2696) の直接の続き。formscan kit
(s10epplus-formscan-0630z-20261220)・K2697 として反映。

## やったこと

1. **全 364 形式の符号構造全称確定 [PROVED]** (formscan10p.js):
   always-below 315 / never-below 46 / conditional-1 ちょうど 2
   (+2g10, -f2+g8) / identical-to-box 1。
   **box_q0 と開窓内で交差する形式は 363 中ちょうど 2 つ**。
   - -f2+g8 (= K2696 p09): bracket (6212146214304908,
     6212146214304909)·10⁻¹⁵ は K2696 出版値と桁まで一致
     (独立再計算としても機能)。
   - **+2g10 は新発見**: below ⟺ t < 6.0036100798825789…
     (bracket (6003610079882578, 6003610079882579)·10⁻¹⁵)。
     有理根なし ⟹ 交差点は無理数。B≤40 の below-set に一度も
     現れない (未達成) ため prescan/K2696 の交差集合に含まれない。
     spot 6/1 (t=6) では box_q0 未満 (exact 差 −2,992,922) だが
     C(26,5) 列挙に現れない (prescan [COMPUTED])。
2. **境界縮退 8 形式の確定** (m4 | P_h、根は t0 ちょうど):
   -f2+g2, -f2+g8, -f2+f12, +g2+f8, +g2+g12, +f8+g8, +f8+f12,
   +g8+g12 (always 2 / never 5 / conditional 1)。at-t1 縮退 0。
   at-t0 ⟺ m4 | reduced の整合 8/8。
3. **有理一致排除 (全称)**: 全 363 形式が開窓内有理根なし
   (box_q0 と有理 spot で同値になる形式なし)。below-somewhere
   317 形式 50,086 ペアの有理一致 0 (below-set の値はすべて相異なる)。
4. **有限突合 (exact)**: B≤40 spot を Sturm 厳密列挙 (155 個、
   prescan b40 と集合完全一致)、364×155 = 56,420 の exact
   ゲーム整数差符号が分類予測と全一致。prescan always 22 ⊆
   always-below 315。per-spot below ≤ 全称 below-somewhere
   (155/155 違反 0)。決定性 2 回 byte 一致。

## バグ 5 件の発見と修正 (重要な引き継ぎ)

1. **rnorm 分母符号** (前タスク継続): 修正後 s10tstar.js (K2695)・
   s10tstarp.js (K2696) を再実行し**出版出力と byte 一致を確認**
   (K2695/K2696 の出版結果は無害)。以後の Sturm 実装は
   formscan10p.js の rnorm 修正済み版を正本にすること。
2. **inWindowExact の mod 周期性 (廃止)**: 「Im(z^19)>0 ∧
   Re(z^19)<0」は t=1 等も「窓内」と誤判定。Sturm 厳密判定
   (I19/I20 の根個数) に置換。
3. **境界根の位置分類**: 幅 ≤4 の isolation bracket が端点囲い
   (T0LO, T0HI) を跨ぐと at-t0 判定から落ち、9 形式が
   unclassified 化。**gcd(sq, I19/I20) の bracket 内根個数で
   境界根を判定** (t1/t0 は各 I の bracket 内唯一根) して解決。
   I19 は既約でない (deg 18 = 2×9) ため at-t1 には整除要件を
   課さない (n19 は情報として記録、全形式 0)。
4. **p09 照合のスケール変換**: 1e-15 出版 bracket → 1e-12 比較で
   1000 倍 (正しくは 1/1000)。修正後、K2696 と一致。
5. **I20 有理根チェック**: I20 は有理根 {0, ±1} を持つ
   (cot(kπ/20), k=10,5,15)。すべて窓の下なので「有理根なし」要求を
   「bracket 上方に有理根なし」に緩和 (membership test の健全性は
   無傷)。

## 限界 (正確な記載)

- 符号構造は 364 候補多項式に対する機械的全称確定。**below-値が
  すべて support≤2 形式で書けるという完全性は別課題**で、
  rank (23/24) の全称化 (certify) には達成可能性の一般論がさらに
  必要。ep+ は条件付き形式 2 本 (+2g10 は B≤40 では spot 6/1 のみ
  relevant) で ep− (~120 条件) より軽い。
- 11×11 空盤は UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。

## 次回レジューム候補

1. **certify (rank exactly 全称化) の ep+ 側**: below-set 完全性
   (達成値がすべて support≤2 形式) + box_q0 達成の全称化。
   K2697 で below-set の候補外延と値の相異性は確定済みなので、
   残りは達成可能性の構造論。
2. **+2g10 の達成可能性調査**: spot 6/1 では未達成。B を上げる
   (例: B≤200 の t < 6.00361 の spot は 7/…, 13/… など少数) で
   C(26,5) 列挙し、+2g10 が達成されるか。達成されれば rank 25+
   の初観測、されなければ「+2g10 は達成不能」の構造論的証明候補。
3. **ep− 側の formscan**: ep+ と対称 (ep− は窓が違うので条件付き
   形式の数が変わる)。rnorm・境界根判定の教訓を適用済み実装で。
