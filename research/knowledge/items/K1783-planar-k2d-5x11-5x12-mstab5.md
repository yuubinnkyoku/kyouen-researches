successfully downloaded text file (SHA: 7c7b0e57564d6960507bdcb8da4581967666dac2)---
id: K1783
title: 平面 K_2D(5,11)=14・K_2D(5,12)=15・m_stab(5)=12 の確定。飽和則 m_stab(a)=2a+1 の反例（a=5）と成長則 m+4 の初の下側例外 (5,11)。対和非交空間（K1758/K1759 の平面 c=1 インスタンス）の列優先完全列挙による 3a 決定手続き pack_enum
kind: proposition
status: proved
topics: [circle-4, planar-grid, capacity, column-exact, stabilization-length, saturation-refutation, decision-procedure, exhaustive-enumeration]
aliases: [k2d 5x11 5x12, m_stab(5)=12, saturation law counterexample a=5, pack_enum decision procedure, pair-sum-disjoint packing enumeration]
relations:
- type: refutes_conjecture_of
  target: K1758
  note: K1758 が予想として掲げた飽和則 m_stab(a)=2a+1（当時 a=2,3,4 で確定・a=5,6,7 検証中）は a=5 で反例。m_stab(5)=12 ≠ 11=2·5+1。また成長則 K_2D(5,m)=m+4（m=5..10 で確認済み）の最初の下側例外が (5,11)=14 < 15（既知の例外 (4,5)・(6,7) は上側）。K1758 の補題・予算定理・既刊値はすべて本項の前提として使用し影響なし
- type: depends_on
  target: K1758
  note: 行間対和補題（C2 制約）と既刊厳密値 K_2D(5,10)=14（下界 14 の根拠）を使用
- type: depends_on
  target: K1759
  note: 3軸対和非交補題の c=1 平面インスタンスが C1（列）・C2（行）両制約の根拠（o=y 軸が列ペア和・o=x 軸が行ペア和）
- type: related
  target: K1743
  note: 3D箱共円レーンの平面表 K_2D 文脈。(5,11)/(5,12) は K1758 で「実行中」とされた 3a 決定（飽和検証 a=5）の決着
- type: related
  target: K1654
  note: 3×m 完全列挙（m_stab(3)=7）に続き、列挙手続きによる飽和長確定の2例目（ただし本項は対和非交空間への縮約が本体）
artifacts:
- path: research/experiments/planar-k2d-saturation-20261206/scripts/pack_enum.js
  role: verifier
  note: 列優先完全列挙（本命）。C1（列 y ペア和の列間非交）・C2（行 x ペア和の行間非交・[1,2a−3] 値域）・行帽≤3・各列ちょうど3点（鳩の巣）をインクリメンタル枝刈りする DFS。葉=C1∧C2∧帽を満たす全 15点集合。y 反射標準形で半減（NOREFL=1 で無効化・検証済み）。発見 ⟺ K_2D(a,m)=3a、全葉不安全 ⟺ <3a（決定手続き）
- path: research/experiments/planar-k2d-saturation-20261206/scripts/pack_enum_py.py
  role: verifier
  note: 独立 Python 再実装（コード非共有・反射なし）。(4,9) 同一 witness・同一葉数 4,707、(5,11) 同一葉数 3,617,292・found:false で JS と完全一致
- path: research/experiments/planar-k2d-saturation-20261206/scripts/build_quads_catalog.py
  role: tool
  note: 平面 a×m の完全禁止組 catalog 構築（円: 非共線3点の外心連立の整数厳密判定で同円点を収集、直線: 既約方向ベクトルで同一直線上の点を収集、各点集合の C(k,4) を取る）
- path: research/experiments/planar-k2d-saturation-20261206/scripts/verify_catalog_fraction.py
  role: verifier
  note: catalog の Fraction 厳密両方向検査（D1: catalog 全組が真に禁止 / D2: 独立列挙と集合完全一致）。5×11（8,455 組）・5×12（10,981 組）とも PASS
- path: research/experiments/planar-k2d-saturation-20261206/output/pack_5x11.json
  role: data
  note: (5,11) 結果。反射あり: found=false・葉 1,836,545・4.4s / なし: 葉 3,617,292・9.3s。全葉が禁止組を含むため 15点安全集合は存在しない
- path: research/experiments/planar-k2d-saturation-20261206/output/pack_5x12.json
  role: data
  note: (5,12) witness 15点 [0,3,4,5,6,10,23,26,32,36,49,52,53,57,59]（id=x+5y）・葉 710,760・0.75s
- path: research/experiments/planar-k2d-saturation-20261206/output/pack_calibration.json
  role: data
  note: 較正バッテリ 8 ケース。(2,5)/(3,7)/(4,9) 発見、(4,8)/(5,10)/(3,6)/(2,4)/(6,7) 尽くし。すべて既刊厳密値と一致（(5,10) は既刊 B&B 値 14<15 との陰性一致が本命手法の健全性の最重要対照）
- path: research/experiments/planar-k2d-saturation-20261206/output/pack_5x11_crosscheck.json
  role: data
  note: Python 独立実装との葉数・結果一致
- path: research/experiments/planar-k2d-saturation-20261206/output/catalog_check_5x11.json
  role: data
  note: 5×11 catalog の Fraction 両方向検査 PASS
- path: research/experiments/planar-k2d-saturation-20261206/output/catalog_check_5x12.json
  role: data
  note: 5×12 catalog の Fraction 両方向検査 PASS
- path: research/experiments/planar-k2d-saturation-20261206/output/witness_5x12_verify.json
  role: data
  note: (5,12) witness の catalog-free Fraction 3D 検査（box [5,12,1]・C(15,4)=1365 組 0 違反・safe:true）
- path: research/experiments/planar-k2d-saturation-20261206/scripts/build_quads_catalog.py
  role: tool
  note: catalog は決定論的に再生成（5×11: 8,455 組 sha256 c12b9ebd…・5×12: 10,981 組 sha256 a0dcc9ef…、catalog_check_*.json に pin）
scope: >-
  平面格子 {0..a−1}×{0..m−1}（禁止=4相異点が同一円周上 or 同一直線上）の
  最大安全集合サイズ K_2D(a,m) の 5×11・5×12 決定、飽和長 m_stab(5) の確定、
  および K1758 の飽和則予想・成長則の反例確定。対和非交補題（K1758/K1759）を
  必要条件として探索空間を縮約する列優先完全列挙（決定手続き pack_enum）の
  提示と二重実装・較正バッテリによる検証。m_stab(6)・m_stab(7) は未決着。
---

## 主張

1. **K_2D(5,11) = 14**（有限完全列挙による新厳密値）。
2. **K_2D(5,12) = 15 = 3a**（witness 発見 + 鉛直列キャップ）。witness:
   `[0, 3, 4, 5, 6, 10, 23, 26, 32, 36, 49, 52, 53, 57, 59]`（点 id = x + 5y）。
3. **m_stab(5) = 12**（定義 m_stab(a) := min{m : K_2D(a,m) = 3a} の直接帰結）。
   よって **飽和則の予想 m_stab(a) = 2a+1（K1758）は偽**（反例 a=5:
   m_stab(5)=12 ≠ 11）。既知の飽和列は m_stab(2)=5, (3)=7, (4)=9, **(5)=12**。
4. **成長則 K_2D(5,m) = m+4 の初の下側例外**: (5,11) = 14 < 15 = m+4
   （既知の例外 (4,5)=9>8・(6,7)=13>12 は上側例外）。

## 根拠（対和非交空間の列優先完全列挙）

15点候補は次の必要条件をすべて満たす（いずれも既刊の全称補題）:

- **C1**: 各列の y ペア和（3個/列・計15個）は列を跨いで相異なる。等しい
  列間ペア和 ⟺ 2+2 鉛直ペア対が共円（K1759 の o=y・c=1、K1758 の転置向き）。
- **C2**: 行の x ペア和は行を跨いで相異なり [1, 2a−3] に収まる（K1758 行間対和補題）。
- **帽**: m=11,12 ≥ 4 で各鉛直列 ≤3 点（4共線禁止）→ 15点・5列は各列ちょうど3点。
  a=5 ≥ 4 で各行 ≤3 点。

pack_enum.js は列 x=0..4 の順に C(m,3) 通りの行トリプルを DFS し、C1（sumOwner
マップ）・C2（行ペア和オーナーマップ・同一コミット内の衝突も含む）・行帽を
インクリメンタルに（バックトラック付き）検査する。葉はちょうど
「C1∧C2∧帽を満たす 15点集合」であり、各葉で完全 catalog（円+直線）を全件検査
する。C1∧C2∧帽のいずれかを破る集合は補題により必ず禁止組を含むので、
**全葉が不安全なら 15点安全集合は存在しない**（探索は完全）。

- (5,11): 葉 1,836,545（y→10−y 反射標準形で半減。全列挙では 3,617,292）、
  **全葉が禁止組を含む** → 15点安全集合なし → K_2D(5,11) ≤ 14。
  既刊 K_2D(5,10)=14（K1758）と埋め込み単調性で ≥ 14。よって = 14。
- (5,12): 葉 710,760 中に安全な葉 = witness が存在 → K_2D(5,12) ≥ 15。
  列キャップで ≤ 15。よって = 15。

この手続きは「K_2D(a,m)=3a か?」の決定手続き（発見 ⟺ =3a、尽くし ⟺ <3a）。
行優先の行サイズ割当 DFS（K1758 の hunt_2d_3a.js）と同じ必要条件集合を扱うが、
C1（列ペア和）を列完結の順序でインクリメンタルに検査する点が本質的に異なり、
(5,11) が数秒で決着する（行優先版は sandbox で 280s+ 未完）。

## 検証

- **較正バッテリ 8 ケース**: (2,5)/(3,7)/(4,9) は witness 発見、
  (4,8)/(5,10)/(3,6)/(2,4)/(6,7) は尽くし。すべて既刊厳密値
  （6,9,12,11,14,8,5,13）と一致。特に **(5,10) の陰性一致**（既刊 B&B 値
  K_2D(5,10)=14 < 15 と同一手法・同一コードで「15点なし」が再現）は
  (5,11) の陰性結果の健全性の最重要対照。
- **二重実装**: Python 独立実装 pack_enum_py.py が (4,9) 同一 witness・同一葉数
  4,707、(5,11) 同一葉数 3,617,292（反射なし）・found:false で完全一致。
- **反射フィルタ**: (5,11) を NOREFL=1（フィルタなし）で実行しても found:false・
  葉 3,617,292（フィルタあり 1,836,545 の2倍から回文的第0列 55,798 個を除いた
  値と厳密一致）→ フィルタによる見落としなし。
- **catalog 完全性**: Fraction 厳密外心の独立検査（verify_catalog_fraction.py）で
  5×11（8,455 組）・5×12（10,981 組）の両方向（D1: catalog 全組が真に禁止、
  D2: 独立列挙と集合完全一致）PASS。
- **witness 独立検査**: (5,12) witness は catalog-free Fraction 3D 検査器
  （box [5,12,1]）で C(15,4)=1365 組 0 違反。

## エピステミック状態

K_2D(5,11)=14・K_2D(5,12)=15 は有限完全列挙による厳密値。m_stab(5)=12 は定義の
直接帰結。飽和則 m_stab(a)=2a+1 の否定と成長則の例外 (5,11) は確定値に基づく事実。
必要条件の健全性は既刊全称補題（K1758/K1759・機械検証済み）による。列挙コードは
JS/Python 二重実装一致・8 ケース較正・反射フィルタ検証・catalog Fraction 両方向
検査済み。m_stab(6)（(6,13) の 3a 決定）は同手法で着手したが 1 コマンド時間制限を
超え未決着（チェックポイント運用は次回）。m_stab(7) 未着手。標準 11×11 空盤・
19 roots・二石 root {60,27}・第三手 {100,108}・全 closure class は全時点 UNKNOWN・
verdict 不消費・check.py/build.py 未実行（sandbox に repo なし・慣例開示）。

## 追試 (cross-verification・2026-12-06 高速レーン round8・独立実装系)

本項の 3 主張 (K_2D(5,11)=14・K_2D(5,12)=15・m_stab(5)=12) を、列挙順序が
本質的に異なる行優先実装 hunt_2d_T.js（行サイズ型 (t,u,v) 割当 + 列選択 DFS・
対和予算先読み・K1758/K1759 の補題を空間定義に使用）で再現した
（→ K1786・scripts/hunt_2d_T.js）。

- **(5,11) T=15**: 212,055,150 nodes・688s で完走・found:false を再現
  （pack_enum は 4.4s・葉 3,617,292。両者とも完全列挙で陰性一致）。
  本項の「行優先版は sandbox で 280s+ 未完」という記録は、行サイズ型
  割当 + 予算先読みの導入により解消された。
- **(5,11) T=14 正対照**: 0.9s で 14 点 witness
  [0,4,5,7,14,17,21,22,26,34,36,43,48,53] を直接発見（本項は (5,10)
  witness の埋め込み。別系統の witness・catalog-free 検査 1001 組 0 違反）。
- **(5,12) T=15**: 2.3s で本項 witness とは異なる独立 15 点 witness
  [0,4,5,7,14,19,21,27,31,36,40,48,53,57,58] を発見（catalog-free 検査
  1365 組 0 違反）。
- **(5,10) T=15 陰性対照**: 25,083,750 nodes で found:false（既刊 B&B 値
  K_2D(5,10)=14 と陰性一致・修正ツールの較正）。

K_2D(5,11)=14・K_2D(5,12)=15・m_stab(5)=12 は 2 つの独立実装系
（列優先 pack_enum・行優先 hunt_2d_T）で確定。
