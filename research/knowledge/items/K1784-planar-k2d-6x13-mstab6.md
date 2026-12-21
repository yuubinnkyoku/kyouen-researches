---
id: K1784
title: 平面 K_2D(6,13)=18・m_stab(6)=13=2a+1 の確定。飽和則予想 m_stab(a)=2a+1 は a=6 で成立し、既知の反例は a=5 のみ。catalog を適用時点で強制する列優先決定手続き pack_enum2（incremental catalog pruning）で (6,13) が 12.9s に
kind: proposition
status: proved
topics: [circle-4, planar-grid, capacity, column-exact, stabilization-length, saturation-verification, decision-procedure, exhaustive-enumeration, incremental-pruning]
aliases: [k2d 6x13, m_stab(6)=13, saturation law holds a=6, pack_enum2 incremental catalog pruning, gen_catalog determinant]
relations:
- type: extends
  target: K1783
  note: 同じ対和非交空間の列優先 3a 決定手続きを a=6 に適用。K1783 が葉でのみ検査していた完全 catalog（円+直線禁止組）をトリプル適用時点でインクリメンタルに強制し、(6,13) が扱える規模になる。K1783 の結論・補題はすべて不変
- type: depends_on
  target: K1758
  note: 行間対和補題（C2）・鉛直列/行キャップの必要条件を使用
- type: depends_on
  target: K1759
  note: 3軸対和非交補題の c=1 平面インスタンス（C1・C2）を使用
- type: related
  target: K1654
  note: 列挙手続きによる飽和長確定の系譜（3×m 完全列挙 → pack_enum (a=5) → pack_enum2 (a=6)）
- type: related
  target: K1785
  note: C1/C2 を任意原始方向に一般化する補題。枝刈り力としては catalog と同一点で発火するため計算上冗長だが、K1783/K1758/K1759 の制約が一般補題の軸平行インスタンスであることを位置づける
artifacts:
- path: research/experiments/planar-k2d-saturation-a6-20261206/scripts/pack_enum2.js
  role: verifier
  note: 本命。列優先反復 DFS（完全バックトラック・checkpoint/resume・L0LO/L0HI 分割・y 反射標準形）。C1・C2・行帽の前段フィルタに加え、点対→補完対 CSR 表による catalog の適用時点強制（トリプル内 3 点を順次一時 inW 化して 2新+2旧・3新+1旧 の完成組も検出、失敗時一時フラグ全消去）。完全割付は自動的に catalog-clean
- path: research/experiments/planar-k2d-saturation-a6-20261206/scripts/pack_enum2_py.py
  role: verifier
  note: 独立 Python 再実装（コード非共有）。候補順序まで JS と一致させ、(2,4)(3,6)(4,8)(4,9)(5,10)(5,11)(6,12) の nodes/dead が桁まで一致
- path: research/experiments/planar-k2d-saturation-a6-20261206/scripts/gen_catalog.js
  role: tool
  note: catalog 生成・検証器。禁止組 ⟺ det[[x²+y²,x,y,1]]=0（円 or 直線）。整数演算は 3×3 小行列式の界 6·(a²+m²)³<2^53 で倍精度厳密。--verify は健全性+完全性を検査
- path: research/experiments/planar-k2d-saturation-a6-20261206/output/pack_6x13.json
  role: data
  note: (6,13) witness 18点 [0,2,11,14,18,28,32,40,45,47,51,54,61,63,64,67,73,77]（id=x+6y）・223,614,881 nodes・12.9s
- path: research/experiments/planar-k2d-saturation-a6-20261206/output/pack_6x12.json
  role: data
  note: (6,12) found:false・106,147,030 nodes・5.9s
- path: research/experiments/planar-k2d-saturation-a6-20261206/output/pack_6x12_py.json
  role: data
  note: (6,12) Python 独立実装。nodes=106,147,030・dead=105,664,544 が JS と桁まで一致
- path: research/experiments/planar-k2d-saturation-a6-20261206/output/pack_5x11_py.json
  role: data
  note: (5,11) Python 独立実装 found:false・nodes=18,380,260（JS と一致）。K1783 の主結果の再検証
- path: research/experiments/planar-k2d-saturation-a6-20261206/output/pack2_calibration.json
  role: data
  note: 較正バッテリ。JS 9 ケース・Python 5 ケース。(2,5)/(3,7)/(4,9)/(5,12) 陽性・(4,8)/(5,10)/(5,11)/(2,4)/(3,6) 陰性、すべて既刊厳密値と一致。(4,9)/(5,12) は K1783 witness と同一 witness
- path: research/experiments/planar-k2d-saturation-a6-20261206/output/witness_6x13_verify.json
  role: data
  note: (6,13) witness の catalog-free Fraction 3D 検査（box [6,13,1]・C(18,4)=3060 組 0違反・safe:true）
- path: research/experiments/planar-k2d-saturation-a6-20261206/output/catalog_check_6x12.json
  role: data
  note: 6×12 catalog（18,662 組）の repo既存 verify_catalog_fraction.py による両方向検査 PASS
- path: research/experiments/planar-k2d-saturation-a6-20261206/output/catalog_check_6x13.json
  role: data
  note: 6×13 catalog（23,463 組）の同検査 PASS
- path: research/experiments/planar-k2d-saturation-a6-20261206/output/catalog_det_crosscheck.json
  role: data
  note: det=0 法（gen_catalog.js）が既存 Fraction 法 catalog 10 格子と集合完全一致。2 独立構成法の相互検証
scope: >-
  平面格子 {0..a−1}×{0..m−1}（禁止=4相異点が同一円周上 or 同一直線上）の
  最大安全集合サイズ K_2D(a,m) の 6×13・6×12 決定、飽和長 m_stab(6) の確定、
  および飽和則予想 m_stab(a)=2a+1 の a=6 での成立確認。catalog 適用時点強制
  （incremental catalog pruning）による決定手続き pack_enum2 の提示と
  二重実装・較正・catalog 二重構成による検証。m_stab(7) は未決着。
---

## 主張

1. **K_2D(6,13) = 18 = 3a**（有限完全列挙による新厳密値）。witness:
   `[0, 2, 11, 14, 18, 28, 32, 40, 45, 47, 51, 54, 61, 63, 64, 67, 73, 77]`
   （点 id = x + 6y）。
2. **K_2D(6,12) ≤ 17**（18点安全集合は存在しない、有限完全列挙）。
3. **m_stab(6) = 13 = 2a+1**（定義 m_stab(a) := min{m : K_2D(a,m) = 3a} の直接帰結。
   (6,13) 陽性 + (6,12) 陰性 + 埋め込み単調性で m ≤ 12 はすべて <18）。
   よって **飽和則予想 m_stab(a) = 2a+1（K1758）は a=6 で成立**し、
   既知の反例は a=5（m_stab(5)=12、K1783）のみ。飽和列は
   m_stab(2)=5, (3)=7, (4)=9, **(5)=12**, **(6)=13**。
4. **方式**: pack_enum2（K1783 の pack_enum に incremental catalog pruning を追加）
   は「K_2D(a,m)=3a か?」の決定手続きのまま、(5,11) を 0.9s・(6,13) を 12.9s に縮める。

## 根拠

18点候補は K1783 と同じ必要条件を満たす: 各鉛直列ちょうど3点（4共線禁止による
列キャップと鳩の巣）・C1（列 y ペア和の列間非交）・C2（行 x ペア和の行間非交）・
行帽 ≤3。pack_enum2.js は列 x=0..5 の順に C(13,3) 通りの行トリプルを反復 DFS し、
これらの前段フィルタに加えて**完全 catalog をトリプル適用時点で強制**する:
点対 (u,v) に対し {u,v,w,z} が禁止組となる補完対 (w,z) の CSR 表を引き、新点を
既存 witness 点（および同一トリプル内の先行点、一時 inW 化）に対して検査する。
トリプルが禁止組を完成させる場合その場で棄却されるため、**完全割付は自動的に
catalog-clean** であり、発見 ⟺ witness、尽くし ⟺ 3a 点安全集合なし、の決定手続き。

- (6,13): 223,614,881 nodes / 12.9s で witness 発見。catalog-free Fraction 検査
  （box [6,13,1]、C(18,4)=3060 組）で 0 違反。列キャップで K_2D(6,13) ≤ 18、
  witness で ≥ 18。
- (6,12): 106,147,030 nodes / 5.9s で尽くし → 18点安全集合なし。
  Python 独立実装が nodes/dead 桁まで一致。

## 検証

- **二重実装**: pack_enum2_py.py（コード非共有）が (2,4)(3,6)(4,8)(4,9)(5,10)(5,11)(6,12)
  の全計数・結果で JS と完全一致。(4,9) は K1783 と同一 witness。
- **較正バッテリ**: JS 9 ケース・Python 5 ケースすべて既刊厳密値と一致。
  特に (5,11) の陰性一致は K1783 の主結果の、(5,10) は既刊 B&B 値との再検証。
- **catalog 二重構成**: 6×12・6×13 catalog を repo既存の Fraction 両方向検査器で
  PASS。det=0 法生成器は既存 Fraction 法 catalog 10 格子と集合完全一致。
- **witness 独立検査**: (6,13) witness は catalog-free Fraction 3D 検査器で safe。
- **反射フィルタ**: K1783 と同一の y 反射標準形（対称性による半減の健全性は
  K1783 で証明・NOREFL 全列挙で検証済みの同一ロジック）。

## エピステミック状態

K_2D(6,13)=18・K_2D(6,12)≤17・m_stab(6)=13 は有限完全列挙による厳密値。
必要条件の健全性は既刊全称補題（K1758/K1759）による。catalog の完全性は
2 つの独立構成法（Fraction 外心・整数行列式）の一致で担保。
m_stab(7)=16=2a+2 は K1790 で確定（(7,16)=21 witness・(7,15)/(7,14) の 3a 非存在・2026-12-07）。標準 11×11 空盤・19 roots・二石 root {60,27}・第三手
{100,108}・全 closure class は全時点 UNKNOWN・verdict 不消費・check.py/build.py
未実行（sandbox に repo全体なし・慣例開示）。

## 更新（2026-12-07: K1790 による）

- **m_stab(7) = 16 = 2a+2 が確定**（K1790。(7,16)=21 の witness・(7,15)≤20・
  (7,14)≤20 の有限完全列挙）。主張3の「既知の反例は a=5 のみ」は
  **a=5 と a=7** に更新される。
- 修正飽和則予想: m_stab(a)=2a+1（a 偶数および a=3）・2a+2（奇数 a≥5）。
  予測: m_stab(8)=17・m_stab(9)=20（未検証）。
- pack_enum2 に2バグ（L0 分割がメタデータ専用・resume 保留候補スキップ）が
  発見されたが、本項目の (6,13)/(6,12) は resume なしの単発 fresh 実行のため
  影響なし（K1790 の較正で再確認）。


## 更新（2026-12-07: K1791 による）

- 主張2 の K_2D(6,12) ≤ 17 は **K_2D(6,12) = 17** に確定（K1791・k=17 witness ×2
  の Fraction 検査）。
- a=6 列の線形域 K=m+5 は K1791 の (6,10)=15・(6,11)=16 により **m=10..13 で成立**
  （m_stab(6)=13 の3つ下まで延長）。主張3・4 は不変。
