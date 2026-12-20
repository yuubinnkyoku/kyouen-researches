# 2026-12-20 1805z (第 1 タスク): WITNESS-ABOVE — 窓内 witness 値の never-below 全称証明と K2736 corrigendum

K2741 セッション (s11 fast lane)。K2736 (RUNG-WITNESS) の未解決 (2)
「witness 値の below 分類の全称化」に着手し、方向を精査した結果
**K2736 本文の「常に below」は方向の誤記**であることを特定
(出版 xcheck42.json の belowDistinct/rank と BigInt 直接比較の両方で
常に above)、補正された方向 (never-below) を全称証明した。
成果は K2741 + kit
research/experiments/witness-above-1805z-20261220/ に出版。

## 発見の経緯

1. **方向の特定**: K2736 は「窓内では witness 値 k 個が常に below
   であることが有限列挙で観測されている」と記すが、k=22 ep−
   spot 294/11 の出版データ (belowDistinct 530・rank 531) と
   達成単原子 22 形式の BigInt 値を直接比較すると 22 値すべてが
   box_q0 = g2+g44 より**上** (最小 +2g42・相対マージン 0.28%)。
   すなわち単原子形式は below 集合 (530 形式) のどれでもない。
2. **ep+ 側の 2 行証明**: 補題 W (窓内象限位置の開区間評価) のみで
   witness > 2N^k > box_q0 = 2N^k sin(kw) が従属。
3. **ep− 側の 4 区間分解**: box_q0 = N^k[g(w)+g(kw)] を
   r = 1 (I1)・r = k−1 (I3・バインディング)・r = k−2 (I2)・
   内点 (凸性)・r = k (I4) に分解。I3 は G(u) の厳密凹性と端点正性
   (G(0) = 2−2cos w > 0・G(w) = g(w)−1 > 0) による **k 非依存の
   無条件補題**。I4 は Φ の厳密増加性 (Φ' > k√2−1 > 0) と端点
   ψ'(x) ≥ (9√3−11)/4 > 0。すべて閉形式・機械区間認証不要。
4. **系**: argmin は常に r = k−1 (両窓で窓端から直接確認)・
   窓上端で witness → 2N^k・box_q0 → 2N^k cos(π/(2(k−1)))
   (差の主項 2N^k·π²/(8(k−1)²))。grid 最小マージン 7.10e-4 (k=60)
   の O(1/k²) 縮小と整合。

## 成果

- **K2741 (定理 WITNESS-ABOVE) [PROVED]**: 窓内 witness 値 k 個の
  never-below が全称証明された。K2736 (達成側) と合わせて窓パターン
  単原子形式の理論が完成 (達成・never-below・argmin・漸近の 4 点が
  すべて閉形式で確定)。
- **K2736 corrigendum**: 「常に below」観測は方向の誤記。
  出版データと整合するのは never-below 側。
- **witabove.js 3 モード allOK**: sweep (BigInt 完全・k=3..25 両窓
  B≤20 全簡約有理 spot 1,885 spot・26,294 検査・違反 0・最小相対
  マージン 0.222% は全 k で r=k−1 で理論 argmin と整合)・
  grid (k=3..60・4001 点・違反 0)・proofcheck (手証明全ステップ
  数値確認)。決定性 2 回 byte 一致 (sha256 970b372f…)。
- **singleprobe 独立確認**: K2735 kit verbatim の singleprobe.js で
  k=22 の 294/11 (ep−)・449/17 (ep+) の全 C(90,5) 列挙
  (各 43,949,268 subset) を実行し、達成単原子形式 22 個が
  K2736 系1 の閉形式と完全一致することを確認。

## 成果 (第 2 追加: out-of-sample バッテリー)

K2741 出版後、並走セッションが出版済みの prescan データ
(kits s12..s50・k=7..25・k=23 を除く 18 ファイル) を取得し、
ooscheck.js・pincheck.js の 2 検証器でバッテリーを実行:

- **never-below 違反 0** (1,419 spot・両窓・belowForms 完全リスト):
  K2741 の予測が、定理の事前知識なしに生成された全出版データで
  out-of-sample 成立。k=24 (s48)・k=25 (s50・83 spot) を含む。
- **K2736 達成整合** (singleAtomAchieved = k・サンプル ⊆ パターン):
  全ファイル・全 spot で true。
- **pin 整合**: 全 belowForms 形式の BigInt 値が真の box_q0 pin
  (K2685 QG) 未満。**副産物の data-quality 発見**: prescan30 (k=16)・
  prescan32 (k=17) の boxq0 ラベルは "+g2+g30" だが真の pin は
  +g2+g32 / +g2+g34。ただし belowForms データ自体は真の pin と
  完全整合 (ラベルのみの誤り・値は正しい)。s30/s32 kit への
  corrigendum 注意として記録。
- **注意**: kit 名と k の対応は世代で一貫しない (s12 kit は k=7・
  s50 kit は k=25)。k はファイルの k フィールドが権威。
  早期 kit (s12) の window レベル neverBelowAchieved リストは意味論が
  異なり (k=7 ep− の +2g12 が per-spot データ上達成かつ never-below
  なのに含まれない)、per-spot belowForms が権威。
- **決定性**: runbattery.js 2 回実行で byte 一致。

## 教訓

- **観測方向の再確認は全称化の前に必須**: K2736 に記録された
  「below 観測」を鵜呑みにせず出版データと突合したことで、証明すべき
  主張の方向が逆であることを特定できた。有限観測の記述は
  「どの側の集合に属さないか」まで正確に書くべき。
- **バインディング case の無条件化**: I3 (r=k−1) が k に依らない
  (w, u) についての無条件補題として書けたことが証明全体を
  閉形式にした。パラメタ依存の不等式はまず「どの変数について
  凹/凸・単調か」を分離すると機械検証不要化しやすい。
- **argmin と最小マージンの突合**: sweep の最小相対マージンが
  全 k で r=k−1 に出たことは、系 (argmin) の有限検証としても
  機能する (事前登録でなく事後整合だが、方向は予測どおり)。

## 次回レジューム

- K2736 未解決 (1) n=k の正確性 (単原子形式の完全性) は
  有限列挙のまま (k=6..25)。s50 (k=25) prescan 出版後に
  singleIdents で k=25 も検証可能。
- 窓外 spot の witness vs box_q0 順序は未解析 (象限則は窓外でも
  witness 値を与える)。
- 条件付き形式の cross root (交差根) の機構解析 (k=22 ep− 同時
  cross・k=24 ep− 同時 +3) は未着手 (次回候補)。
- k=26 以降の事前登録予測に本定理を直接使用可能
  (単原子形式の always/never 分類が先読みできる)。
