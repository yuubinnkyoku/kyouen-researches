---
id: K8492
title: "E_N 走査閾値表の k=28..30 拡張: 残る出版 m4 行キット 3 点 (T28..T30-EXACT) の famP/famS 再構成でも ncP 全成分非負・非零則 (k+1)−i が成立 (3/3) し閾値 exit-N モデルが出版 en_scan 失敗表を全 N・全行・全個数で 0 不一致再現 (3/3 EXACT・これにより全出版 en_scan キット k=28..34 が閾値モデルで検証済み)、stall は全て exit 欠損と厳密対応 (k=28: 0 本でキット族唯一のゼロ stall・k=29: 2 非自明+初回 pass 直後の自明空対 1・k=30: 4 本)、j=0=行最大閾値則は k=32/33/34 (K8491) とは対照的に k=28..30 では大多数の失敗行で不成立 (行20..26 / 19..27 / 19..28) で k=31 行26 単独例外と併せ「j=0 則は k=30→31 間で出現する遷移構造」と判明、k=28 の階段異常 {N=60: {24:2}, N=61: {25:3}} は出版表最深の count 落下 (6→2) で j=0 早期 exit を含む束分割として機構説明"
kind: computation
status: computed
topics: [caps, caps-m4-row, en-scan, threshold-mechanism]
aliases: [en-scan threshold extension k28-k30]
relations:
  - type: depends_on
    target: K8490
    note: "単一スカラー依存補題 r(N) = k^(N−1)/(k−1)^N の k=28..30 完全計算"
  - type: extends
    target: K8491
    note: "K8491 (k=31..34) を k=28..30 に拡張し全出版 en_scan キット (k=28..34) の検証を完結"
  - type: verifies
    target: K8483
    note: "k=28 出版 en_scan_base90 失敗表 (N=55..64) を閾値モデルから独立導出し全フィールドで厳密一致 (第3者検証)"
  - type: verifies
    target: K8484
    note: "k=29 出版 en_scan_base94 失敗表 (N=55..68) を同様に厳密一致"
  - type: verifies
    target: K8485
    note: "k=30 出版 en_scan_base99 失敗表 (N=55..71) を同様に厳密一致"
artifacts:
  - path: research/experiments/caps-m4row-enscan-threshold-k28-30-20270102/scripts/threshold_k28_30_scan.py
    role: solver
    note: "自己完結 fail-closed 検証器 (出版キット module を import して famP/famS 再構成・全 Fraction・324 チェック・単一行 tamper 検出確認済み)"
  - path: research/experiments/caps-m4row-enscan-threshold-k28-30-20270102/output/threshold_k28_30_report.json
    role: data
    note: "記録された実行 (status PASS・324 checks・キット別の完全予報表と構造フィールド)"
  - path: research/experiments/caps-m4row-enscan-threshold-k28-30-20270102/README.md
    role: certificate
    note: "結果表・構造発見・実行手順・限界の記録"
  - path: research/experiments/caps-m4row-t28exact-20270102/scripts/verify_t28exact.py
    role: source
    note: "k=28 famP/famS 構築 (apts=range(40,69), P28_s_coeffs(a,27,27), R27p_s_coeffs)・走査基底90・N=55..64"
    commit: 150eea14a730992587f666b604a35d9e3a97f62a
  - path: research/experiments/caps-m4row-t29exact-20270102/scripts/verify_t29exact.py
    role: source
    note: "k=29 famP/famS 構築 (apts=range(41,71), P29_s_coeffs(a,28,28), R28p_s_coeffs)・走査基底94・N=55..68"
    commit: 0ec5836a8f6fdf8ce8849f0a5f899eacfb793703
  - path: research/experiments/caps-m4row-t30exact-20270102/scripts/verify_t30exact.py
    role: source
    note: "k=30 famP/famS 構築 (apts=range(42,73), P30_s_coeffs(a,29,29), R29p_s_coeffs)・走査基底99・N=55..71"
    commit: cb12cd7cc423e3f17ba29a67ca22330ed99aced4
---

## 対象と手順 (K8491 と同一・出版キットから完全再現可能)

K8491 の手順をそのまま k=28..30 に適用する。famP/famS は各出版キット
verify_t{k}exact.py を module として読み込み、g4 と同一の構築パラメータ
(上表・artifacts 注記) で再構成し、閾値 t_{i,j} = ncS_{i,j}/ncP_{i,j}
(全 Fraction)・r(N) = k^(N−1)/(k−1)^N・失敗規則
nbad = #{j : s_j(N) < 0} + (1 if s_0(N) ≤ 0)、s_j(N) = r(N)·ncP_{i,j} − ncS_{i,j}
を機械計算した。検証器・実行記録・README は単独実験キット
caps-m4row-enscan-threshold-k28-30-20270102 として収録 (K8491 の「単独
実験ファイル未収録」限界をこの範囲で解消)。

## 計算結果 (3 キットすべて機械厳密・有限完全・324 checks PASS)

| k | 基底 | N 範囲 | 全表再現 | ncP ≥ 0 | 非零則 (k+1)−i | j=0=行最大の例外行 | stall |
|---|---|---|---|---|---|---|---|
| 28 | 90 | 55..64 | EXACT | ✓ | ✓ | 行20..26 | **0 本 (キット族唯一)** |
| 29 | 94 | 55..68 | EXACT | ✓ | ✓ | 行19..27 | 3 本 (非自明 2 + 空対 1) |
| 30 | 99 | 55..71 | EXACT | ✓ | ✓ | 行19..28 | 4 本 |

1. **全出版 en_scan キットが閾値モデルで検証済み**: k=28..30 の 0 不一致
   再現により、出版 en_scan 表を持つキットは全て (k=28..34 の 7 キット)
   K8490 の閾値モデルからの独立再導出と一致。k=28..30 の 3 表は
   K8483/K8484/K8485 の出版有限観測の第3者検証も兼ねる。
2. **j=0=行最大閾値則の「出現」**: K8491 で k=32/33/34 の全失敗行で成立し
   k=31 では行26 単独例外だった j=0 則は、k=28 では行20..26・k=29 では
   行19..27・k=30 では行19..28 という大多数の失敗行で不成立。
   つまり j=0 則は低 k では成り立たず k=30→31 の間で出現する遷移構造で、
   k=31 行26 例外はその名残。**経験則であり一般 k への主張ではない**
   (ただし例外行の分布自体は閾値表から機械的に確定)。
3. **k=28 のゼロ stall と最深階段異常**: k=28 は 7 キットで唯一 stall を
   持たず、その代わり出版表最深の階段異常を持つ: N=60 で行24 の count が
   6→2 に落下 (行24 の 4 個の閾値が N=60 で exit し 1 個が残存 + 定数項)、
   N=61 で {25:3}。いずれも j=0 早期 exit を含む束分割として閾値表から
   機構説明 (k=31 N=69 {26:4} 型の強化版)。k=29/30 は j=0 例外行があって
   も階段 count(i) = (k+2)−i が完全一様 (j=0 の exit が行の最終 exit と
   同一束に入るため)。
4. **k=29 の走査範囲の特異性**: 7 キットで唯一、出版走査範囲が初回 pass
   (N=67) の 1 つ先 (N=68) まで延長されており、3 本目の stall (67,68) は
   空集合同士の自明対。非自明 stall は (56,57), (60,61) の 2 本。
5. **stall 数の系列** (k=28..34): 0, 2+1, 4, 4, 7, 5, 10。単調性の主張は
   しない (k=33 で 5 < 7)。全 stall が exit 欠損と厳密対応し、非 stall
   の隣接対はすべて区間 (r(N), r(N+1)] に exit を持つ (3 キットとも)。
6. **banded 構造の確認**: N=55 の失敗行は (48−k)..(k−1) (3 キットとも)・
   初回 pass は NEXP = a₀(k)−k (64/67/71)。

## 限界

- k=28..30 (と K8491 の k=31..34) の有限計算。j=0 則の出現・stall 数の
  傾向・束分割のパターンは経験的観測。
- T25..T27 キットは en_scan 表を出版していないため k < 28 はこの手法で
  検証できない (E_N 走査は T28 から導入)。
- 検証器は出版キットの構築式に依存するため、キット族の構築式が変われば
  修正が必要。
- 11×11 空盤の status には影響しない (caps m4 行の t=0 列構造の話題)。

## T35+ への接続

K8491 の設計指針に加え、T35 キットの E_N 走査では (a) j=0=行最大則の
成立を予報検証し、例外行があれば閾値表の該当行として記録する、
(b) 階段異常 (束分割) の有無を予報し、あれば j=0 早期 exit 型かどうかを
閾値表で分類する、の 2 点を予報項目に追加する。k=28 型の深い異常が
再び現れるかは未解決の観測ポイント。
