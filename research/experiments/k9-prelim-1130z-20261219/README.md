# k9-prelim-1130z-20261219 — k=9 予備調査（T9a / COLLAPSE9 / C9 / CC9 / Farey）

k8prelim.py（K2660・kit k8-prelim-0930z-20261219）の k=9 への直接拡張。
claim: `research/claims/2026-12-19-1130z-k9prelim-claim.md`（作業前に取得）。
K item: `research/knowledge/items/K2663-k9-prelim-t9a-collapse9-c9-cc9.md`。
log: `research/log/2026-12-19-k9-prelim-1130z.md`。

## 成果サマリ

1. **定理 T9a**（機械検証・CALIBRATE OK 8/8）: k=9 モデル
   z_j = (t−i)^(18−j)(t+i)^j（38 点）が Z[i] 類と 8/8 で集合一致・
   u=1 6 ケースで全 C(38,5) = 501,942 部分集合の厳密 W/D が 3 way 一致。
   系 Tka（K2649）の機械検証を k ≤ 8 → k=9 に拡張。
   k=7（p=17 t=4）と k=8（p=29 t=5/2）の出版アンカーを両方再現。
2. **定理 COLLAPSE9**（厳密・全称）: W = D = 0 ⟺ t ∈ {√3, 1+√2}。
   崩壊点の t は k=8 と同値だが **両方とも孤立**（k-ladder 初の
   2 孤立崩壊点・区間内崩壊点が消滅）。1+√2 は k=8 では区間 2 内部
   だったが k=9 では区間 2 が (2.844, 2.864) に移動して孤立化
   （近傍有理 6 点すべて gap > 0）。√3 は k=7 から継続の孤立
   （近傍有理 5 点 gap > 0・rung 構造は mult 7 軸 {0,3,6,9} に変化）。
   47 格子 φ の完全多重度センサス（≥5 は 1/6・1/8 のみ）。
   Z[√3]/Z[√2] で浮動小数点なし直接検証。
   **k=8 の p=29 アンカー failure t=5/2 は k=9 では非 failure**
   （W = 4,072,819,020,480 ≠ D = 5,624,369,123,520）。
3. **予想 C9**（float 発見・境界 Sturm 未認証）: failure は 3 区間 +
   2 孤立点。(1.208990579, 1.228003798) 値 2x7→2x9、
   (2.844298201, 2.863947304) 値 2x5→2x9、
   (5.251639181, 5.454710419) 値 2x9→2x8。区間数 3（k=7, k=8 と同数）。
   k=8 と違い 2|x₉| は 3 区間の同じ側に揃わない（区間 1・2 は高 t 側・
   区間 3 は低 t 側）。区間 1 は t=1 非接続。t=50..10000 非 failure。
4. **交換点厳密同定**（3 点・k=9 は 3 交換点で k=8 の 2 点から増加）:
   cot(7π/32)（x₉−x₇ の唯一根・Re((t+i)^16)）、cot(3π/28)（x₉−x₅・
   Re((t+i)^14)・**bracket 外に有理根 ±1**）、cot(π/17)（x₉+x₈・
   Im((t+i)^17)）。Sturm 1/0・bracket 内有理根なし・TIE 因子分解
   再検査・衝突格子 φ（7/32・3/28・1/17）と 1e-9 相互同定。
5. **CC9 センサス**: 48 crossing・per-i
   {1:5,2:4,3:3,4:6,5:4,6:4,7:6,8:8,9:8}・接線候補 1
   （cot(7π/32) 近傍の near-tangential crossing）。
   k=8 再実行が出版 CC8 を完全再現（手法較正）。
   CC 推移 k=3..9: 1, 10, 19, 22, 32, 38, 48。
6. **FINESCAN**: 34,600 点の細かい grid でも failure 区間は
   ちょうど 3 つ・粗い地図と一致（見落とし区間なし）。
7. **Farey 電池**（厳密・1,527 点）: (★)/(P3)/(P0)/gap 違反 0・
   maxpos = 2 緊密。19 個の厳密有理 failure はすべて 3 区間内
   （三重一致）。pos=2 ペア 15 種。
8. **`_rational_roots_exact` 移植 + rr selftest**: k8prelim 由来の
   `_rational_roots_none`（2 ギャップ・K2661 開示）を完全版に置換し、
   チェックを「bracket 内有理根なし」に修正。validate に 4 selftest
   （Re13→{0} は k8prelim が偽陰性だった開示済みケースの回帰テスト）。

## 検証

- 全モード決定的・**fresh 2 回で 13 出力ファイル全 byte 一致**。
- 詳細な主張・方法・限界・own bug 開示は `proof.md`。

## ファイル

- `scripts/k9prelim.py` — 本体（validate/calibrate/ang/tie/collapse/map/
  finescan/cc/exchcot/farey/report 全モード・整数/Fraction 演算・決定的・
  stdlib only・k8prelim.py の直接一般化）
- `outputs/k9validate.json` — 極値対 vs 全列挙（float 7・整数 3・
  k=7/k=8 アンカー・rr selftest 4）
- `outputs/k9calibrate.json` — T9a 較正 8/8
- `outputs/k9ang.json` — ANG（等角間隔・円上・衝突格子 64 行）
- `outputs/k9tie.json` — TIE 436 恒等式（k=7 較正 + k=9）
- `outputs/k9collapse.json` — COLLAPSE9（47 格子 φ センサス・
  Z[√2]/Z[√3] 直接検証・t=1 境界 mult 10・孤立スポット）
- `outputs/k9map.json` — failure 地図（3 区間・二分端点 float・
  3 交換点・大 t 探針・ftype 構造）
- `outputs/k9finescan.json` — 細かい grid の failure 区間検査
- `outputs/k9cc.json` — CC9 センサス 48 crossing・k=8 較正（CC8 完全再現）
- `outputs/k9exchcot.json` — 交換点厳密同定（Sturm・cot 同定・
  bracket 内有理根検定）
- `outputs/k9farey-B1-6.json` / `B7-9` / `B10-12` — 厳密スポット電池
- `outputs/k9prelim-report.json` — 統合レポート
- `MANIFEST-sha256.txt` — 全ファイル sha256
