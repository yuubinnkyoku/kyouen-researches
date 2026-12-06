---
id: K1728
title: "6×m 盤の円の全称上限 (mod-9 chord-window bound): 任意の整数 R, c で 6 値 R−(c+2k)² (k=0..5) の完全平方数は高々 4 → 任意の m≥1 で 6×m (および 5×m) 盤の円は高々 8 点・7 点円は常に 2221 型 4 占有行・8 点円は 2222。K1726 が計算事実 (T≤25000) としていた 5 占有行族 (22111) 不在の全称化"
kind: proposition
date: 2026-12-06
experiment: research/experiments/six-row-occupied-row-bound-mod9-20261206/
topics: [geometry, rectangles, verification]
aliases:
- mod-9 chord-window bound for six-row strips
- at most four integer-chord rows for any circle on a six-row strip
- no circle carries nine or more grid points on a 6xm or 5xm board
- seven-point circles are always pattern 2221 with exactly four occupied rows
- eight-point circles are always pattern 2222
- universal absence of five-occupied-row (22111-type) seven-point circles
relations:
- type: generalizes
  target: K1726
  note: "K1726 が T≤25000 の計算事実としていた 5 占有行族 (22111 型) の不在を全称 (任意の m≥1) に昇格。K1726 の帰着が暗黙に仮定した『非接線 7 点円は 2 点行を 3 つ持つ』も本項の系 2 (2221 構造) から従う。K1726 の 96 族計数公式自体には変更なし"
- type: related
  target: K1724
  note: "接線 7 点円族 (R=100・b∈{0,10}) の弦行は v∈{0,6,8,10} の 4 行で本項の上限 4 と整合。接線成分 2(m−10) と非接線成分 NT(m) の構造分解が全 m で意味を持つことを本項が保証"
- type: related
  target: K0317
  note: "8 点円の 2222 型 (弦行 4 × 2 点) が 6 行盤で全称的に強制される (弦行 ≤4 と点数 8 から 4 行 2 点ずつ)。m > 12500 の 6×m 拡張 (fam4 型) の探索でも本項の弦行 ≤4 が枝刈りとして有効"
artifacts:
- path: research/experiments/six-row-occupied-row-bound-mod9-20261206/README.md
  role: proof
  note: "mod 9 場合分けの手証明 (F1/F2/F4 場合分け表)・系 1–4・census 完全性設計 (定理不使用)・検証スタック 3 系統・families-t25000.tsv の出典注記・範囲と限界"
- path: research/experiments/six-row-occupied-row-bound-mod9-20261206/scripts/mod9_certificate.py
  role: verifier
  note: "F1–F4 の機械鏡像検証・81 ペア (R mod 9 × c mod 9) 全列挙 (max=4)・W=1..9 窓サイズ別最大ヒット表 (W=5,6 が 4、W=7 が 5、W=8,9 が 6)"
- path: research/experiments/six-row-occupied-row-bound-mod9-20261206/scripts/brute_integer.py
  role: verifier
  note: "有限 sanity check (証明ではない): R∈[0,10⁷]・c∈[−400,400] で反例ゼロ・4 ヒット例は K1726 出版族と一致・R=2353705250 の 5 弦プロファイル周辺の全 6 窓で max=4"
- path: research/experiments/six-row-occupied-row-bound-mod9-20261206/scripts/independent_census.js
  role: verifier
  note: "独立実装の全円列挙 (シード: 行対+弦≤2(m−1) からの (R,b) 再構成・s∈[0,2(m−1)]・mod-9 定理を仮定しない完全性設計)。m=11..150 で C1–C6 全 PASS"
- path: research/experiments/six-row-occupied-row-bound-mod9-20261206/scripts/families-t25000.tsv
  role: data
  note: "K1726 実験 (six-row-nontangent-seven-point-classification-20261206) の families-t25000.tsv からの複製。census C6 の期待値 (NT(m)) 照合にのみ使用"
- path: research/experiments/six-row-occupied-row-bound-mod9-20261206/output/mod9-certificate.txt
  role: data
  note: "mod9_certificate.py 全出力 (F1/F2 PASS・81 ペアヒット表・S_R 一覧・W=1..9 表)"
- path: research/experiments/six-row-occupied-row-bound-mod9-20261206/output/brute-integer.txt
  role: data
  note: "brute_integer.py R_MAX=10⁷ の全出力 (BRUTE-FORCE CHECK PASS)"
- path: research/experiments/six-row-occupied-row-bound-mod9-20261206/output/census-m11-60.txt
  role: data
  note: "独立 census m=11..60 (C1–C6 PASS)"
- path: research/experiments/six-row-occupied-row-bound-mod9-20261206/output/census-m61-110.txt
  role: data
  note: "独立 census m=61..110 (C1–C6 PASS)"
- path: research/experiments/six-row-occupied-row-bound-mod9-20261206/output/census-m111-130.txt
  role: data
  note: "独立 census m=111..130 (C1–C6 PASS)"
- path: research/experiments/six-row-occupied-row-bound-mod9-20261206/output/census-m131-140.txt
  role: data
  note: "独立 census m=131..140 (C1–C6 PASS・131..150 の分割実行前半)"
- path: research/experiments/six-row-occupied-row-bound-mod9-20261206/output/census-m141-150.txt
  role: data
  note: "独立 census m=141..150 (C1–C6 PASS・分割実行後半)"
- path: research/experiments/six-row-occupied-row-bound-mod9-20261206/MANIFEST-sha256
  role: data
  note: "実験一式の sha256 正本"
status: proved
---

# K1728: 6 行盤の円の占有行・点数の全称上限 (mod-9 chord-window bound)

## 主張

**定理**. 任意の整数 R, c について、6 値 R−(c+2k)² (k=0..5) のうち
完全平方数 (0 を含む) は**高々 4 つ**。

**系**. 任意の m ≥ 1:

1. 6×m 盤の任意の円は整数弦を持つ行を高々 4 行しか持たず、盤上格子点は
   **高々 8 個** (9 点以上の円は存在しない)。
2. 7 点円は存在すれば常に占有行 4 行・パターン **2221** (2 点行 3 つ +
   1 点行 1 つ、1 点行は接線かクリップ)。**5 占有行 (22111 型) は不可能**。
3. 8 点円は常にパターン **2222**。
4. 5×m 盤にも同じ結論が成立する (W=5 窓でも最大ヒット 4)。

## 証明

平方数 mod 9 = {0,1,4,7}。v²≡0 ⟺ 3|v、v²≡1 ⟺ v≡±1、v²≡4 ⟺ v≡±2、
v²≡7 ⟺ v≡±4 (mod 9)。

- **F1**: v_k = c+2k (k=0..5) は mod 9 で相異なる (gcd(2,9)=1)。窓
  W(c) = Z/9 ∖ {c+3, c+5, c+7}。
- **F2**: {c+3, c+5, c+7} は mod 3 で相異なる → ちょうど 1 つが 3 の倍数
  → W(c) は {0,3,6} のうちちょうど 2 つを含む。
- **F4 (R mod 9 別)**:
  - R≡3,6: R−v² が mod 9 で {0,1,4,7} に入らない → 0 ヒット。
  - R≡0: ヒット ⟺ 3|v → ちょうど 2 ヒット。
  - R≡2,5,8: ヒット ⟺ 3∤v → 6−2 = ちょうど 4 ヒット。
  - R≡1,4,7: ヒット条件は v ∈ S_R (5 元)、補集合はそれぞれ
    {2,4,5,7}, {1,4,5,8}, {1,2,7,8} (各 4 元)。いずれにも step-2 の
    3 項 AP {x, x+2, x+4} が存在しない → 任意の c で除外 3 つ組
    {c+3,c+5,c+7} が S_R と交わる → |W∩S_R| ≤ 4。
- 81 組 (R mod 9, c mod 9) の全列挙で最大 4 (R≡2,5,8 で到達)。∎

**系の導出**. 円を中心 (s/2, b/2)・r²=R/4 とすると行 y の弦は
t² = R−(2y−b)²。行 y に盤上格子点があれば R−(2y−b)² = (2x−s)² が
完全平方数 (占有行はすべて整数弦を持つ)。c=−b・v_k=2k−b に定理を適用し
弦行 ≤ 4 → 占有行 ≤ 4 → 点数 ≤ 4×2 = 8。7 点は 3 行以下に収まらない
(≤6 点) のでちょうど 4 行・2+2+2+1。8 点は 2+2+2+2。5×m は W=5 窓の
最大ヒット 4 から同様。

## 検証 (3 系統、詳細は実験 README)

1. **mod9_certificate.py**: F1/F2 全 c 検証 + 81 ペア全列挙 (max=4) +
   W=1..9 コンテキスト表 (W=5,6→4、W=7→5、W=8,9→6)。PASS。
2. **brute_integer.py** (有限 sanity、証明ではない): R∈[0,10⁷]・
   c∈[−400,400] で反例ゼロ。4 ヒット例は K1726 出版族と一致。
   R=2353705250 の 5 弦プロファイル (弦 1079/985/763/623/5) はどの
   6 窓でも高々 4 ヒット (5 弦が 6 窓に入らない理由が本定理)。
3. **independent_census.js**: 独立実装の全円列挙 (完全性は mod-9 定理を
   仮定しない設計: 7 点以上 → 2 点行が存在 → s∈[0,2(m−1)] → 全弦
   ≤2(m−1)、占有行 ≥4 → 行対シードで (R,b) 再構成)。m=11..150 で
   C1 (9 点円なし)・C2 (弦行 5 以上なし)・C3 (7 点円は全て 2221・弦行 4)・
   C4 (8 点円は全て 2222)・C5 (接線 =2(m−10)、K1724 と全点一致)・
   C6 (非接線 = K1726 の 96 族閉形式と全点一致、閾値 m0=11,15,19,27,48,
   58,69,74,124 も全一致) 全 PASS。

## K1726 との関係

K1726 の「範囲と限界」では 5 占有行族 (22111 型) の不在は T≤25000 の
計算事実とされていた。本項によりこれが全称定理に昇格し、K1726 の帰着が
暗黙に仮定していた「非接線 7 点円は 2 点行を 3 つ持つ」も補完された。
K1726 の計数公式 (96 族・m≤12500) 自体は変更なし。m > 12500 の fam4 型
拡張でも弦行 ≤4 が枝刈りとして使える。

## 範囲と限界

- 定理と系は全称 (手証明の mod 9 場合分けによる。機械全列挙は鏡像検証)。
- census 交叉検証は m=11..150 の有限範囲。brute は有限 sanity であり
  証明ではない。
- 5×m 系 (系 4) は 5 行盤の極大配置・witness 探索レーン (K0810–K0815 系)
  の枝刈り補題としての応用可能性がある (未適用・将来課題)。
- 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・S2・
  全 closure class は全時点 UNKNOWN。verdict 不消費。
