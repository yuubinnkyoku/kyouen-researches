# three-row q6 delta theta 1600z — 第三者検証 (xcheck) 1615z 長期レーン

検証対象: `research/experiments/three-row-q6-delta-theta-1600z-20261212/`
（K2204・3×m・q=6 欠損率定理 δ(m)=Θ(m⁻⁴)・1600zレーンが 2026-12-12 15:58Z に出版）。

検証日: 2026-12-12 16:15Z 長期レーン（1530zセッション継続）。repo checkout なし
（GitHub API 経由で取得・sha256/git blob SHA で輸送を担保）。検証ホストは Vibe 実行
sandbox（出版コンテナと別系統）。**XCHECK_Q6 OK=5 BAD=0・欠陥ゼロ・K2204 は第三者検証済み**。

## X1: 輸送 pin（sha256・純JS実装 SHA-256 で検証）

出版キット MANIFEST-sha256 の 4 pin すべて一致:

| file | pin (sha256) |
|---|---|
| README.md | 1e626d15… ✓ |
| scripts/q6_delta_theta.js | af6d7b94… ✓ |
| input/f3xm_q6_m5_100_published.json | 18f2392a… ✓ |
| output/output_q6_delta_theta.json | 746a2a28… ✓ |

sha256 計算は検証セッションで自作した純 JavaScript SHA-256 実装（crypto.subtle が
sandbox に不存在のため・NIST テストベクトル 2 件で自己較正済み）による。
さらに input の git blob SHA が出版 K1667 実体
`three-row-q6-f-table-20261204/output/f3xm_q6_m5_100.json`（aebf2beb…・34,688B）
と完全一致 — 「byte-exact コピー」主張を GitHub 側 blob SHA で直接確認。

## X2: 全 part の再実行（A/B/C/E/F・field-exact）

出版 script の計算論理を移植した `scripts/xcheck_q6_rerun.js`（当キット同梱）で
parts A/B/C/E/F を再計算し、出版 `output_q6_delta_theta.json` と全フィールドを比較:

- **partA** 96/96（テンプレート計数 = 出版 N(m)・allMatch/nPoints/failures 一致）
- **partB** 96/96（δ₁ 閉形式・maxRel = 6.224874428345982e-11 まで完全一致）
- **partC** 96/96（BigInt 厳密 IE2 + Bonferroni 整数サンドイッチ・trend 7 点の
  pairCount/pubL2/okL1/okL2/lowerOk/upperOk/d2_over_d1 の float まで完全一致）
- **partE** structOk=true・sample 5 点（maxC6P/maxC6PQ/idP/idPQ/t0/t1/t2）・
  growth 81 行（m=20..100・5 フィールド）まで完全一致
- **partF** trend 7 点・supply 4 点・thetaSanity 3 点まで完全一致

**差分 0 件**（JSON.stringify による全フィールド厳密比較）。

## X3: Part D 幾何ブルートフォース m=5..12（出版値再現 + 独立述語交差）

`scripts/xcheck_q6_indep.js` で C(3m,6) 全部分集合（計 5,141,484 組合せ）を二述語で判定:

- 出版 4×4 整数行列式述語: m=5..12 の全出版フィールド
  （bruteAtoms/templateCircles/missing/extra/badShape/ok/nCombos・m=12 は 1,947,792 組合せ）
  が出版 output と**完全一致**（8/8・missing=0・extra=0・badShape=0）。
- **独立述語（有理数外接円・BigInt）**: 非共線 3 点基底の外接円中心を 2×2 有理連立
  （det で通分）で厳密計算し 6 点の等距離性を整数比較する。行列式族とコード共有なし。
  **全 5,141,484 組合せで両述語の原子判定が完全一致（不一致 0）**・原子集合も同一。

## X4: 独立 Diophantine 列挙（別ループ構造）

出版実装は (U,W) 二重ループで V を平方根判定。独立実装は **V 外側ループ**で
W² = 2V²−8−U² の完全平方判定（異なる列挙構造・同じ解集合を独立に導出）:

- 7 スパン（10, 50, 99, 100, 500, 1000, 5000）で解集合が完全一致（missing/extra 0）。
- 独立解集合から N(m) = Σ(m−max) を再計算し**出版 N(m) 96/96 点完全一致**。
- 供給 S(N) = 48/232/494/2456（N=100/500/1000/5000）を独立に再現（partF と一致）。

## X5: テンプレート関係式の独立再導出 + 優先権検査

- 円の中心 (cx,cy)・行 y の点対幅 d_y について d_y² = r²−(y−cy)² より
  d_0²+d_2²−2d_1² = −cy²−(2−cy)²+2(1−cy)² = **−2**（記号計算）。
  U=2d_0, V=2d_1, W=2d_2 と置けば **2V² = U²+W²+8** を出版と独立に導出。
  数値検査: 独立列挙の全解（スパン 200）で恒等式違反 0。
- **優先権**: K2051（供給線形定理）は帰結リストが q=5 で停止（N₅/δ₁/δ すべて q=5）・
  K1667 は「観測」・K1658 は一般上界 O(m^{3−q}) のみ。q=6 の Θ(m⁻⁴) 両側確定は
  K2204 が先行・K2203 で起きたような先行出版の取り込みは不存在を確認。
- **Lemma P の紙証明の行ごと再検査**: c₆(P,Q) ≤ (3m−2)·(max n_c)³/24（束円の
  一意性: 他盤点は P,Q を通る円束のちょうど 1 円に乗る）・c₆(P) ≤ O(m²)·(max n_c)³
  （ΣC(n_c−1,2) ≤ C(3m−1,2)）・t クラス計数（15N₆/6N₆ 恒等式経由）・
  P[A∩B] ≤ c·m^{−(12−t)}・δ₂ ≤ O(m^{−7+o(1)}) の合成 — すべて健全。
  経験値 max c₆(P,Q)=8・max c₆(P)=56 (m=100) は理論上界と整合。

## 所見（いずれも影響なし）

1. 出版 script partC の `if (u0 > 5 || u1 > 5 || u2 > 5) continue;` は死にコード
   （u_r = 4 − intersect2 ≤ 4 が常に成立し発火しない）。機械出力への影響なし。
2. K2204 item の q 列テーブル見出し「依据」は中国語表記（日本語なら「根拠」）。
   数学的内容には無関係。erratum 修正は item 側の判断による（当キットは指摘のみ）。

## 再現

```sh
node scripts/xcheck_q6_rerun.js  <published_input.json>  <published_output.json>  output/xcheck_rerun.json
node scripts/xcheck_q6_indep.js  <published_input.json>  <published_output.json>  output/xcheck_indep.json
```

入力・出版 output は出版キットの実体を sha256 pin で参照する（当キットは複製を
同梱しない・X1 の pin 検証で輸送整合を担保）。両 script は差分・不一致時に exit 1。
当キットの transcripts（output/）は、push 後に fetch-back した script 本文を
検証 sandbox で実行（fs shim・計算本体は同一コード）して得た結果である。

## エピステミック状態

- 主定理 δ(m)=Θ(m⁻⁴) は無条件の紙証明（K2043×K2051×Lemma P×Bonferroni）。
  当キットは有限機械検証の第三者再現であり、紙証明を機械検証に置き換えるものではない。
- **11×11 空盤は UNKNOWN のまま**・verdicts 不消費・check.py/build.py 未実行
  （repo checkout なし・慣例開示）・パソコン到達不可（scheduled task 実行）。
