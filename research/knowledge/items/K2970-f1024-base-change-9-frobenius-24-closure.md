---
id: K2970
title: "F2 → F1024 底変換: 36 の F2 類は 9 の F1024-Frobenius 類 (C1:6, C2:3, C4:6, C6:7, C8:2, C9:4, C11:2, C12:4, C14:2) に分かれる。F1024-Frobenius = g¹⁰=(g⁵)²、クラスは power[2]∘power[5]。t10 = trace(g¹⁰) から #X(F1024)=1048577+1024·t10 (1046529〜1055745)、#F1024 直線 = c1+2c2+5c5+10c10 {0:12,1:2,3:6,7:3,9:7,27:6}; 27 直線は [66880,66881,69936,70162,73248,73250]。F4・F32 同型の closure は 24 成分 (各 F1024-Frobenius 類内) → 9 ≤ N_F1024 ≤ 24 (公式のみ; 直接点カウントは未実施)。"
kind: computation
status: computed
topics: [geometry]
aliases:
- "F_1024 base change of the 36 cubic-surface classes: 9 F1024-Frobenius classes, 9 <= N_F1024 <= 24"
- "F1024 Frobenius = g^10 = (g^5)^2; class via power[2] composed with power[5]"
- "closure of F4- and F32-isomorphisms over F1024: 24 components"
relations:
- type: extends
  target: K2950
  note: "36 の F2-同型類の F1024 底変換: F1024-Frobenius 類 9, 点・直線 (公式)"
- type: related
  target: K2953
  note: "F4 ⊂ F1024 (2|10) → F4 同型 (25 類) は F1024 でも同型; closure に含まれる"
- type: related
  target: K2961
  note: "F32 ⊂ F1024 (5|10) → F32 同型 (35 類, 1 合流 {66880,70162}) は F1024 でも同型; closure に含まれる"
- type: related
  target: K2967
  note: "F512 は F1024 に含まれない (9∤10) → 独立; F512 は 11〜30、F1024 は 9〜24"
- type: depends_on
  target: K2948
  note: "F1024-Frobenius = g^10 = (g^5)^2; class = power[2][power[5][class]]; t10 = trace of that class"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/f1024_base_change_geometry.py
  role: solver
  note: "公式による F1024 census: cls10=power[2]∘power[5]; t10; 点 1048577+1024t10; 直線 c1+2c2+5c5+10c10; F4∪F32 同型 closure 24 成分; bounds 9..24"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f1024_base_change_geometry.json
  role: data
  note: "rows 36 (class_f2, class_f1024, t10, n_points_f1024, n_lines_f1024), f1024_frobenius_classes (9), hists, isomorphism_closure (24 成分), bounds 9..24, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "F1024BASE/* 2 ゲート"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/verify_f1024_geometry.json
  role: verifier
  note: "subagent verifyf1024 の独立検証: 60 チェック全通過 (W(E6) 51840 元で g^10 を直接計算, closure 24 再計算, small-q 直接点カウント整合)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_f1024_geometry.py
  role: verifier
  note: "subagent の独立検証スクリプト (W(E6) 群計算, GF(1024)=F2[x]/(x^10+x^3+1), closure 再計算)"
---

## 設定

F1024 = F_{2^10}。**F4 (2|10) と F32 (5|10) を含む**; F8 (3∤10), F16 (4∤10),
F64 (6∤10), F128 (7∤10), F256 (8∤10), F512 (9∤10) は含まない。
F1024-Frobenius は **g^10 = (g^5)^2** なので `cls10[c] = power[2][power[5][c]]`。

- **#X(F1024) = 1024²+1+1024·t10 = 1048577 + 1024·t10** (t10 = trace(g¹⁰); 公式のみ)。
- **#F1024 有理直線** = g¹⁰ の固定点 = `c1+2c2+5c5+10c10` (公式のみ)。
- **上界**: F4 ⊂ F1024, F32 ⊂ F1024 → F4-同型 (25 類) と F32-同型 (35 類) は
  ともに F1024 でも同型。両関係の推移閉包 = **24 成分** (各成分は 1 つの
  F1024-Frobenius 類の中)。
- **下界**: F1024-Frobenius 類の数 = 9。

## 結果

- **F1024-Frobenius 類: 9 類** — C1:6, C2:3, C4:6, C6:7, C8:2, C9:4, C11:2,
  C12:4, C14:2。
- **#X(F1024)**: 1046529(2), 1048577(2), 1049601(6), 1050625(4), 1051649(9),
  1052673(7), 1055745(6); t10 ∈ {−2,0,1,2,3,4,7}。
- **#F1024 直線**: 0(12), 1(2), 3(6), 7(3), 9(7), **27(6)**。
  27 直線の 6 軌道 = [66880,66881,69936,70162,73248,73250]。
- **closure (F4∪F32 同型) = 24 成分**。内訳: 4 (1), 3 (1), 2 (7), 1 (15) → 24。
- → **9 ≤ N_F1024 ≤ 24** (下界 = Frobenius 類 9; 上界 = closure 成分 24)。

## 検証

- ゲート `F1024BASE/*` 2 個、テスト `F1024BaseChangeTests` 2 個。
- class power 合成、t10、ヒスト、27 直線軌道、closure 24 成分 (Frobenius 類内包)、
  bounds 9..24 を assert。
- 独立検証 (subagent verifyf1024; verify_f1024_geometry.json): **60 チェック全通過**,
  agreement true。W(E6) 51840 元の群計算で g¹⁰ のクラス・trace を直接確認、
  closure 24 成分の再計算 (F4 25 類・F32 35 類から)、small-q (2,4,8,16,32) の
  直接点カウントとの整合も確認。

## 限界

- 点カウントは**公式のみ** (PG(3,1024) は ~1.07×10⁹ 点で直接評価は未実施)。
- F1024-同型類の数は **9〜24** の幅のみ (F1024 固有の同型・profile は未計算)。
- F1024 の Aut、F2048 以降、twist/descent は未計算。
- 対象は 36 F2 軌道の F1024 底変換のみ。
