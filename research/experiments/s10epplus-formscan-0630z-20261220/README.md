# s=10 ep+ universal form-sign scan (fast lane s11, 0630z, 2026-12-20)

s=10, ep>0 (Re(z^10) < 0 ⟺ φ ∈ (π/20, π/19), t = cot φ ∈
(cot(π/19), cot(π/20)) = (5.99267…, 6.31375…)) の **全 364 原子線形候補形式**
(単原子 13×{±1,±2} = 52 + 2 原子 C(13,2)×{±1±1} = 312) について、
box_q0 = +f12+g12 = 2·Im(z^12) (K2685 QG) との差
h = form − box_q0 の**開窓上の符号構造を全称確定**する。
P_h(t) = (1+t²)^6·h ∈ Z[t] (deg ≤ 12)、B^12·P_h(A/B) = N^6·h(A/B) ===
ゲーム整数差 (固定スケール 2K=12、K2696 と同一恒等式)。全演算 BigInt exact。

## 手法 (すべて厳密)

1. **有理根**: 各 reduced 多項式の有理根を有理根定理で全列挙。
   開窓内の有理根は**Sturm 厳密判定** (inWindowRational):
   p/q ∈ 開窓 ⟺ I19 := Im((t+i)^19) が (p/q, 10^6) に根 0 個 かつ
   I20 := Im((t+i)^20) が (p/q, 10^6) に根 ≥1 (t1/t0 は各 I の
   bracket 内唯一根)。I19/I20 は bracket 上方に有理根を持たない
   (I20 の有理根 {0, ±1} = cot(kπ/20), k=10,5,15 はすべて窓の下)。
   **旧 inWindowExact (Im(z^19)>0 ∧ Re(z^19)<0) は mod 周期的で
   t=1 等も誤判定するバグがあり、廃止** (下記バグノート)。
2. **根の分離・分類**: squarefree 化 + Sturm 二分 (10^12 scale)。
   各根を left-of-window / in-window / at-t1 / at-t0 / right-of-window
   に分類。**境界根 (t1/t0 ちょうど) は位置ではなく共因子で判定**:
   t1 は I19 の bracket 内唯一根、t0 は I20 の bracket 内唯一根なので、
   gcd(sq, I_k) の bracket 内 Sturm 根個数 = 1 ⟺ 根が窓端そのもの。
   位置判定のみだと幅 ≤4 の bracket が端点囲い (幅 1) を跨ぐとき誤落とし
   (初版で 9 形式が unclassified 化)。整合性: at-t0 根 ⟺ m4 | reduced
   (m4 = t⁴−4t³−14t²−4t+1 は cot(π/20) の最小多項式・K2696)、
   8/8 で一致。I19 は既約でない (deg 18 = 2×deg 9) ため at-t1 には
   整除要件を課さず n19 を情報として記録 (全形式 n19=0)。
3. **符号構造**: 開窓内根 k 個で開窓を k+1 個の部分区間に分割、
   各部分区間の根不在性は Sturm 計数 (sturmCount(sq, T1HI, T0LO) === k)
   で保証、各区間の符号は有理 probe 点での exact 符号評価。
   分類: always-below (h<0 全開窓) / never-below / conditional-k
   (k 本の開窓内交差、below 部分区間を有理 bracket で明示)。
4. **below-somewhere 形式間の有理一致排除**: 全ペアの差多項式の
   有理根を列挙し開窓内厳密判定 (rank 低下 = 値の重複の排除)。

## 主な結果 (allOK=true、決定性 2 回 byte 一致)

1. **分類 (364 形式)**: always-below **315** / never-below **46** /
   conditional-1 **2** (+2g10, -f2+g8) / identical-to-box 1 (+f12+g12 自身)。
   **363 形式中ちょうど 2 つだけが box_q0 と開窓内で交差する**:
   - **-f2+g8** (= K2696 p09): below ⟺ t > t_cross、厳密 bracket
     (6212146214304908, 6212146214304909)·10⁻¹⁵ (**K2696 出版値と
     桁まで一致**)、さらに m4 | P で t0 縮退 (n20=1)。
   - **+2g10 (新発見)**: below ⟺ t < 6.0036100798825789…、厳密 bracket
     (6003610079882578, 6003610079882579)·10⁻¹⁵、有理根なし ⟹ **交差点は
     無理数**。prescan (B≤40) の below-set に一度も現れない
     (達成されない) ため K2696 の 23 交差には含まれない構造。
2. **境界縮退 (m4 | P_h、t0 ちょうど)**: 8 形式
   (-f2+g2, -f2+g8, -f2+f12, +g2+f8, +g2+g12, +f8+g8, +f8+f12, +g8+g12)。
   always-below 2 (+g2+g12 = K2696 p18, +g8+g12)・never-below 5・
   conditional 1 (-f2+g8)。**at-t1 縮退は 0 形式** (K2696 の
   「左端交差 0 本」と整合)。
3. **有理一致排除**: below-somewhere 317 形式 50,086 ペア、
   開窓内有理一致 0。**どの 2 形式も有理 spot で同値にならない**
   ⟹ below-set の値はすべて相異なる。また**全 363 形式とも
   開窓内有理根を持たない** ⟹ box_q0 と有理 spot で同値になる
   形式は存在しない。
4. **有限 spot 突合 (exact)**: B≤40 の開窓内 spot を Sturm 厳密
   列挙 (155 個、**prescan b40 の spot 集合と完全一致**)、
   364 形式 × 155 spot = **56,420 個の exact ゲーム整数差
   B^12·P_h(A/B) の符号が分類予測と 56,420/56,420 一致**。
   prescan always 22 形式 ⊆ always-below 315 (K2696 整合)。
   prescan の per-spot below 個数 ≤ 全称 below-somewhere 個数
   (155/155、違反 0)。

## 全称的な帰結 (条件付き)

**IF** ある有理 spot での box_q0 未満の達成値がすべて support≤2・
係数 {±1,±2} の原子線形形式で書ける (**below-set 完全性、別課題**)、
**THEN** その spot の below-set は
{always-below 315 形式} ∪ {+2g10 (t < 6.00361… のとき)} ∪
{-f2+g8 (t > 6.21214… のとき)} の部分集合で、値はすべて相異なる。
rank の 2 相位 (23/24) の全称化には加えて達成可能性 (どの形式が
実際に C(26,5) 列挙で現れるか) が必要で、本 kit では主張しない。

## バグノート (本セッションで発見・修正)

1. **rnorm 分母符号バグ** (前タスクで発見・全 3 スクリプトに適用済み):
   有理数正規化で分母が負のまま残ると Sturm 鎖の rsign が反転し得る。
   修正後 s10tstar.js (K2695)・s10tstarp.js (K2696) を再実行し
   **出版出力と byte 一致 (出版結果は無害と確認済み)**。
2. **inWindowExact の周期性バグ (廃止)**: 「Im(z^19)>0 ∧ Re(z^19)<0」は
   mod 周期的で t=1 等も「窓内」と誤判定。Sturm 厳密判定に置換。
3. **境界根の位置分類バグ (初版)**: 幅 ≤4 の isolation bracket が
   端点囲い (T0LO, T0HI) を跨ぐと at-t0 判定から落ち、9 形式が
   unclassified 化。gcd 共因子判定 (上記手法 2) で解決。
4. **p09 照合のスケール変換バグ**: 1e-15 出版 bracket の 1e-12 変換で
   1000 倍 (正しくは 1/1000) していて常に不一致。修正後一致。
5. **I20 有理根チェックの過剰要求**: I20 は有理根 {0, ±1} を持つが
   すべて窓の下。「有理根なし」要求を「bracket 上方に有理根なし」に緩和。

## 再現

```bash
node formscan10p.js   # ~14 s, outputs/formscan10p.json と同一内容 (timestamp 除く)
```

## ファイル

- `formscan10p.js` — 本体 (364 形式生成・P_h 構成・rnorm 修正済み Sturm・
  gcd 境界根判定・probe 符号・pairwise 排除・B≤40 spot 突合)。
- `outputs/formscan10p.json` — 実行結果 (allOK=true)。
- `MANIFEST-sha256.txt` — sha256。

## 後続

- certify (rank exactly 全称化): below-set 完全性 (達成値がすべて
  support≤2 形式) + box_q0 達成の全称化。ep+ は条件付き形式 2 本
  (+2g10 は t < 6.00361 の 1 spot 6/1 のみ relevant) なので
  ep− (~120 条件) より軽い。
- +2g10 の達成可能性: spot 6/1 で C(26,5) 列挙に現れないことは
  prescan [COMPUTED]。大 B で現れるか (rank 25+ の可能性) は未調査。
