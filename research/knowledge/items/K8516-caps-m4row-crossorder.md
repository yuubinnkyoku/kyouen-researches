---
id: K8516
title: "閾値交差順序の二分法センサス (k=9..60) と dip ブロック構造 (k=46..60) — 先頭行はちょうど j 降順・テール行はちょうど j 昇順に交差し (k=11..60 の50 k すべて)、遷移帯の閉形式境界 desc_end=⌈k/2⌉+1・asc_start=⌊(k+12)/2⌋ は k=35..60 で26/26、jmax 違反行 lo は遷移帯内 (k=20..60 で41/41)、全154の count 異常の交差集合は連続 j-ブロック (154/154)・2段階 exit dip 6インスタンスはすべて j 降順領域の「小ブロック→大ブロック」形状"
kind: computation
status: computed
topics: [caps, caps-m4-row, en-scan, threshold-model, cross-order, dip-structure, lo-band, observation]
aliases: [cross-order dichotomy, threshold crossing order census, dip block crash, lo in transition band, inverted regime k=9-10]
relations:
  - type: extends
    target: K8513
    note: "k=56 行9 の2段階 exit dip (唯一例という K8513 の読み) に構造説明を供給: 交差順序二分法のもとで全 dip は連続 j-ブロック崩壊であり、2段階形状は j 降順領域の小ブロック→大ブロック対。K8515 で再発 (k=59 行7・8、k=60 行7・8・10) と合わせ計6インスタンスすべて本構造に合致"
  - type: related
    target: K8496
    note: "lo ペア則 23+⌊(k−37)/2⌋ に構造的な居場所を供給: jmax 違反行 lo は交差順序が混在する遷移帯 (幅3-4・位置は k/2 程度) の内側に k=20..60 で41/41 で存在"
  - type: related
    target: K8490
    note: "閾値モデルの閾値 t_j = ncS[i][j]/ncP[i][j] (正準基底 a0(k)−2) の交差順序を直接分類。K8490 の count 力学は r(N) が閾値を昇順に通過する描写であり、交差順序が count 減少の順序を決定する"
  - type: extends
    target: K8515
    note: "同一セッション (0830z)。dipblocks モードの入力15レポートは K8515 までの出版表 (byte-verify 済み) + K8515 の k=58..60 出力。再構築モデル表は15表すべて出版表と完全一致 (独立再検証)"
artifacts:
  - path: research/experiments/caps-m4row-crossorder-20270102/scripts/crossorder_census.py
    role: solver
    note: "census (k=9..60・159174チェック) + dipblocks (k=46..60・87309チェック) の2モード。P0 出版エンジン blob SHA ピン・dipblocks は15表再構築一致を fail-closed ゲート化。再実行バイト同一"
  - path: research/experiments/caps-m4row-crossorder-20270102/output/census_report.json
    role: data
    note: "k=9..60 の行別交差順序 (D/A/o 文字列)・遷移帯・lo・閉形式フラグ (PASS)"
  - path: research/experiments/caps-m4row-crossorder-20270102/output/dipblocks_report.json
    role: data
    note: "154異常の交差 j 範囲・連続性・領域種・exit 相対位置と2段階6インスタンス (PASS)"
  - path: research/experiments/caps-m4row-crossorder-20270102/README.md
    role: certificate
    note: "二分法の解釈・k=9,10 の反転体制・限界 (有限観測であり全称定理ではない)"
---

## 命題

以下はすべて厳密 (Fraction / 整数) 計算で機械検証済み (キット
`caps-m4row-crossorder-20270102`、計 246483 チェック、全モード
status PASS、再実行バイト同一)。正準基底 a0(k)−2 における K8490
閾値モデルの閾値 t_j = ncS[i][j]/ncP[i][j] を行ごとに昇順ソート
し、j 交差順序を分類した。

1. **交差順序二分法 (k=11..60 の50 k すべて)**: 先頭行 0..desc_end
   の交差順序は**ちょうど j 降順** (t_{k−i} < t_{k−i−1} < … < t_0)、
   テール行 asc_start..k−1 は**ちょうど j 昇順** (t_0 < t_1 < …)、
   中間は単一の混合遷移帯 (幅1..4)。各行の分類は機械検証。
2. **閉形式境界 (k=35..60 で26/26)**: desc_end = ⌈k/2⌉+1・
   asc_start = ⌊(k+12)/2⌋・帯幅は偶数 k で4・奇数 k で3。
   k<35 では数点の偶数 k で高々1のずれ (per-k で記録)。
3. **反転体制 (k=9, 10)**: 先頭行が j 昇順・末尾1-2行が j 降順と
   逆転。k=11 から現代型二分法が定着。
4. **lo の構造的な居場所**: jmax 違反の先頭行 lo は遷移帯の内側に
   **k=20..60 で41/41** で存在 (機械検証)。k=12..60 では帯内または
   帯上端+1 (例外は k=16, 19 のみ)。K8496 の lo ペア則
   23+⌊(k−37)/2⌋ は「k/2 程度の位置にあって幅3-4の混合帯の内側」
   という構造の観測的面として説明される。
5. **dip ブロック構造 (k=46..60・154異常すべて)**: 出版表の全
   count 異常について交差集合 F(N−1)−F(N) を計算し、**154/154 が
   連続 j-ブロック** (機械検証)。dip は散在交差ではなくブロック崩壊。
   再構築モデル表は15表すべて出版表と完全一致 (独立再検証ゲート)。
6. **2段階 exit dip の構造**: 計6インスタンス (k=56 行9、k=59 行7・8、
   k=60 行7・8・10) はすべて j 降順領域にあり、exit−2 で小ブロック
   (サイズ 2..15)・exit−1 で大ブロック (30..46) が崩壊する共通形状。

## 限界 (過大主張なし)

- すべて有限センサス (census は k=9..60、dipblocks は k=46..60)
  であり、二分法・閉形式境界・lo 帤内・ブロック構造は**観察**で
  あって全称定理ではない。閾値順序の単調性の hand proof が自然な
  次ステップであり本項目では試みない。
- census の a0(k) は THRESH-FLIP 特徴付け (表確認は k≤60・K8515)。
- k=9, 10 の反転体制は記録であり、その解釈 (a0 が小さい領域での
  質的違い) は主張しない。
- 11×11 は UNKNOWN のまま、verdicts 不消費。check.py/build.py は
  PC 到達不能のため未実行 (K8516 は仮番号・統合時に再採番されうる)。
