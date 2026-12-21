# k8-prelim-0930z-20261219 — k=8 予備調査（T8a / COLLAPSE8 / C8 / CC8 / Farey）

k7prelim.py（K2658・kit k7-prelim-0700z-20261219）の k=8 への直接拡張。
claim: `research/claims/2026-12-19-0930z-k8prelim-claim.md`（作業前に取得）。
K item: `research/knowledge/items/K2660-k8-prelim-t8a-collapse8-c8-cc8.md`。
log: `research/log/2026-12-19-k8-prelim-0930z.md`。

## 成果サマリ

1. **定理 T8a**（機械検証・CALIBRATE OK 8/8）: k=8 モデル
   z_j = (t−i)^(16−j)(t+i)^j（34 点）が Z[i] 類と 8/8 で集合一致・
   u=1 6 ケースで全 C(34,5) = 278,256 部分集合の厳密 W/D が 3 way 一致。
   系 Tka（K2649）の機械検証を k ≤ 7 → k=8 に拡張。
2. **定理 COLLAPSE8**（厳密・全称）: W = D = 0 ⟺ t ∈ {√3, 1+√2}。
   **k-ladder 初の 2 崩壊点**。√3 は孤立 failure 点（k=7 から継続・
   近傍有理は gap > 0）、1+√2 は区間 2 の内部（値 2|x₈| が 0 に連続縮退
   する k=6 型・近傍有理は gap = 0）。両点を Z[√3]/Z[√2] で浮動小数点
   なしで直接検証。35 格子 φ の完全多重度センサス（≥5 は 1/6・1/8 のみ）。
3. **予想 C8**（float 発見・境界 Sturm 未認証）: failure は 3 区間 + 孤立点
   √3。(1.443690803, 1.457545895) 値 2x8→2x5、(2.301050610, 2.544447846)
   値 2x8（内部に 1+√2 で完全崩壊・t=5/2 の p=29 較正 failure を含む）、
   (4.609333490, 4.809546519) 値 2x8→2x7。区間数 3（k=7 と同数）。
   区間 1 は t=1 非接続。t=50..10000 非failure。
4. **交換点厳密同定**: cot(5π/26)（x₈−x₅ = −2Re((t+i)^13)(3t²−1) の
   唯一根）と cot(π/15)（x₈+x₇ = −2t·Im((t+i)^15) の唯一根）。
   Sturm 1/0・有理根なし・TIE 因子分解再検査・衝突格子 φ（5/26・1/15）
   と 1e-9 相互同定。
5. **CC8 センサス**: 38 crossing・per-i {1:5,2:2,3:3,4:4,5:4,6:6,7:6,8:8}・
   接線 0。k=7 再実行が出版 CC7 を完全再現（手法較正）。
   CC 推移 k=3..8: 1, 10, 19, 22, 32, 38。
6. **FINESCAN**（k=8 追加モード）: 34,600 点の細かい grid でも
   failure 区間はちょうど 3 つ・粗い地図と一致（見落とし区間なし）。
7. **Farey 電池**（厳密・1,483 点）: (★)/(P3)/(P0)/gap 違反 0・
   maxpos = 2 緊密。26 個の厳密有理 failure はすべて 3 区間内
   （三重一致）。
8. **極値対 W/D 分解**: k7prelim から不変・k=7 出版アンカー
   （p=17 t=4 W=D=233,186,704）を同一経路で再現。

## 検証

- 全モード決定的・**fresh 2 回で 13 出力ファイル全 byte 一致**。
- 詳細な主張・方法・限界・own bug 開示は `proof.md`（日本語要約は本ファイル）。

## ファイル

- `scripts/k8prelim.py` — 本体（validate/calibrate/ang/tie/collapse/map/
  finescan/cc/exchcot/farey/report 全モード・整数/Fraction 演算・決定的・
  stdlib only）
- `outputs/k8validate.json` — 極値対 vs 全列挙（float 7・整数 3・k=7 アンカー）
- `outputs/k8calibrate.json` — T8a 較正 8/8
- `outputs/k8ang.json` — ANG（等角間隔・円上・衝突格子 49 行）
- `outputs/k8tie.json` — TIE 256 恒等式（k=7 較正 + k=8）+ k=7 出版形再現
- `outputs/k8collapse.json` — COLLAPSE8（35 格子 φ センサス・Z[√2]/Z[√3]
  直接検証・t=1 境界 mult 9・孤立/区間内スポット）
- `outputs/k8map.json` — failure 地図（3 区間・二分端点 float・2 交換点・
  大 t 探針・ftype 構造）
- `outputs/k8finescan.json` — 細かい grid の failure 区間検査（3 区間一致）
- `outputs/k8cc.json` — CC8 センサス 38 crossing・k=7 較正（CC7 完全再現）
- `outputs/k8exchcot.json` — 交換点厳密同定（Sturm・cot 同定）
- `outputs/k8farey-B1-6.json` / `B7-9` / `B10-12` — 厳密スポット電池
- `outputs/k8prelim-report.json` — 統合レポート
- `MANIFEST-sha256.txt` — 全ファイル sha256
