# k10-prelim-1330z-20261219 — k=10 予備調査（T10a / COLLAPSE10 / C10 / CC10 / Farey）

k9prelim.py（K2663・kit k9-prelim-1130z-20261219）の k=10 への直接拡張。
claim: `research/claims/2026-12-19-1330z-k10prelim-claim.md`（作業前に取得・
**Theorem CG（K2664）による崩壊予測を事前登録**）。
K item: `research/knowledge/items/K2666-k10-prelim-t10a-collapse10-c10-cc10.md`。
log: `research/log/2026-12-19-k10-prelim-1330z.md`。

## 成果サマリ

1. **定理 T10a**（機械検証・CALIBRATE OK 8/8）: k=10 モデル
   z_j = (t−i)^(20−j)(t+i)^j（42 点）が Z[i] 類と 8/8 で集合一致・
   u=1 6 ケースで全 C(42,5) = 850,668 部分集合の厳密 W/D が 3 way 一致。
   系 Tka（K2649）の機械検証を k ≤ 9 → k=10 に拡張。
   k=7（p=17 t=4）・k=8（p=29 t=5/2）・**k=9（t=16/3・
   W=D=2,493,425,324,926,650,616,128・K2663 farey）の 3 アンカー**を
   すべて同一コード経路で再現。
2. **定理 COLLAPSE10**（厳密・全称）: **W = D = 0 ⟺ t ∈
   {cot(π/5), √3, 1+√2, cot(π/10)}**。
   **事前登録した CG 予測（K2664）が完全確認**（set_match=True・
   all_ok=True・rung 構造・初出現点の mult 5 class-0 単独達成・
   1+√2 の class-2 mult 6 成長まで予測どおり）。
   **k=10 は初の非二次崩壊値**: cot(π/5)（minpoly 5t⁴−10t²+1）と
   cot(π/10)（t⁴−10t²+5）は 4 次体（5+2√5 は Q(√5) の非平方）。
   `_exact_collapse_check` を Q[t]/(minpoly) の Fraction 剰余演算に
   一般化し 4 次体でも浮動小数点なし直接検証。
   多重度: cot(π/5) mult 5（class 0・rung {0,5,10}）・√3 mult 7
   （軸 rung {0,3,6,9}）・1+√2 mult 6（class-2 (±R,0) rung {2,6,10} が
   k=9 の mult 4 から成長・CG 予測どおり）・cot(π/10) mult 5
   （class 0・rung {0,5,10}）。59 格子 φ の完全センサス（≥5 は
   ちょうど 4 点）。t=1 境界 mult 11（k=9 の 10 から増加）。
3. **予想 C10**（float 発見・境界 Sturm 未認証）: failure は
   **4 区間** + 2 孤立点（k=7,8,9 の 3 区間から増加・初の 4 区間）。
   (1.346724747, 1.411584775) 値 2x10、
   (1.997539238, 2.018234587) 値 2x7→2x10、
   (2.959490708, 3.194872343) 値 2x10、
   (5.893032019, 6.098039424) 値 2x10→2x9。
   **k-ladder 初の整数 failure**: t = 2, 3, 6 ∈ Z が厳密 W = D
   （t=2 は p=5 u=1 較正ケース・W=D=4,031,000・t=6 は p=37 u=1・
   W=D=1,616,783,875,873,848・t=3 は W=D=3,024,863,232）。
   崩壊点の孤立構造: cot(π/5)・cot(π/10) は区間 1・3 の内部
   （k=6 型の区間内崩壊が復活・近傍有理 8 点すべて gap = 0）・
   √3・1+√2 は孤立（k=9 と同じ・近傍有理 11 点すべて gap > 0）。
   区間 1 は t=1 非接続。t=50..10000 非 failure。
4. **交換点厳密同定**（2 点・k=9 の 3 点から減少）:
   cot(5π/34) = 2.008270725986（x₁₀−x₇ の唯一根・初等因子
   Re((t+i)^17)）、cot(π/19) = 5.992671458523（x₁₀+x₉・Im((t+i)^19)）。
   Sturm 1/0・bracket 内有理根なし・TIE 因子分解再検査・
   衝突格子 φ（5/34・1/19）と 1e-9 相互同定。
5. **CC10 センサス**: 52 crossing・per-i
   {1:5, 2:2, 3:3, 4:4, 5:4, 6:4, 7:6, 8:8, 9:8, 10:8}・
   接線候補 0（k=9 の 1 から減少）。k=9 再実行が出版 CC9 を完全再現
   （48・per-i・接線 1・手法較正）。
   CC 推移 k=3..10: 1, 10, 19, 22, 32, 38, 48, 52。
6. **FINESCAN**: 34,600 点の細かい grid でも failure 区間は
   ちょうど 4 つ・粗い地図と一致（見落とし区間なし）。
7. **Farey 電池**（厳密・1,559 点）: (★)₁₀/(P3)₁₀/(P0)₁₀/gap 違反 0・
   maxpos = 2 緊密。**37 個の厳密有理 failure**（k=9 の 19 から増加・
   整数 3 点込み）はすべて 4 区間内（三重一致）。
   pos=2 ペア 16 種。
8. **決定性**: fresh 2 回実行で全 13 出力ファイル byte 一致。

## 検証

- 全モード決定的・詳細な主張・方法・限界・own bug 開示は `proof.md`。

## ファイル

- `scripts/k10prelim.py` — 本体（validate/calibrate/ang/tie/collapse/map/
  finescan/cc/exchcot/farey/report 全モード・整数/Fraction 演算・決定的・
  stdlib only・k9prelim.py の直接一般化 + 4 次体 `_exact_collapse_check`
  一般化 + CG 予測チェックブロック）
- `outputs/k10validate.json` — 極値対 vs 全列挙（float 7・整数 3・
  k=7/k=8/k=9 アンカー・rr selftest 4）
- `outputs/k10calibrate.json` — T10a 較正 8/8
- `outputs/k10ang.json` — ANG（等角間隔・円上・衝突格子 81 行）
- `outputs/k10tie.json` — TIE 476 恒等式（k=7/k=8 較正 + k=10）
- `outputs/k10collapse.json` — COLLAPSE10（59 格子 φ センサス・
  2 次 + 4 次体直接検証・CG 予測チェック・t=1 境界 mult 11・孤立スポット）
- `outputs/k10map.json` — failure 地図（4 区間・二分端点 float・
  2 交換点・大 t 探針・ftype 構造）
- `outputs/k10finescan.json` — 細かい grid の failure 区間検査
- `outputs/k10cc.json` — CC10 センサス 52 crossing・k=9 較正（CC9 完全再現）
- `outputs/k10exchcot.json` — 交換点厳密同定（Sturm・cot 同定・
  bracket 内有理根検定）
- `outputs/k10farey-B1-6.json` / `B7-9` / `B10-12` — 厳密スポット電池
- `outputs/k10prelim-report.json` — 統合レポート
- `MANIFEST-sha256.txt` — 全ファイル sha256
