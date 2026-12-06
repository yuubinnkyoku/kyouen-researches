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
  target: K0072
  note: "mod-9 QR 窓枠組み (「6 連続行の二重行は高々 4」) は K0072 の中核。本項の定理はそれを接点行 (disc=0・QR₀) 込みに強化した変体で、独立再発見にあたる"
- type: related
  target: K0763
  note: "P(6)=8 は K0763 の既存の全称定理 (d≤4 + 接点行排除の二段証明)。本項の「≤8 点」系は d+s≤4 の一段証明による別証明。本項の新規内容は P≤8 から従わない占有行構造 (2221・22111 全称排除)"
- type: related
  target: K0767
  note: "Vieta ケースで P≤2(d+s) と数える QR₀ 混合会計は K0767 の観察 (w=9..18)。本項は同会計の w=6 適用。追実験では単一 modulus 窓カウントが w=9..15 で P(w)/2 に一致 (M=9,63,11,9,49,49,63) し、K0767 標準形窓カウントを w=10,13..18 で改善"
- type: related
  target: K0813
  note: "P(5)=8 は K0813 の既存の全称定理 (K0763 からの単調性)。本項の 5×m 系 (系 4) は別証明"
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
- path: research/experiments/six-row-occupied-row-bound-mod9-20261206/scripts/modulus_scan.py
  role: verifier
  note: "追実験: 全 modulus M∈[2,150] × 窓幅 W∈[1,18] の QR₀ 窓カウント hits(M,W) と h(W)=min_M。単一法で w=9..15 が P(w)/2 に一致"
- path: research/experiments/six-row-occupied-row-bound-mod9-20261206/scripts/verify_hits.js
  role: verifier
  note: "追実験の独立実装 (主要 24 値を全再現・達成 (R,c) 報告つき)"
- path: research/experiments/six-row-occupied-row-bound-mod9-20261206/output/modulus-scan-w1-12.txt
  role: data
  note: "modulus scan W=1..12 の全出力"
- path: research/experiments/six-row-occupied-row-bound-mod9-20261206/output/modulus-scan-w13-18.txt
  role: data
  note: "modulus scan W=13..18 の全出力"
- path: research/experiments/six-row-occupied-row-bound-mod9-20261206/output/verify-hits.txt
  role: data
  note: "独立実装 24/24 PASS の全出力"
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

## 既存の P(w) プログラムとの関係 (2026-12-06 同日修正)

本項の出版後に repo の固定幅円点数プログラムを精査し、位置づけを修正する:

- **P(6)=8 は K0763 の既存の全称定理**、**P(5)=8 は K0813 の既存の全称定理**。
  本項の系 1・系 4 の「≤8 点」は、接点行 (disc=0) を mod-9 窓カウントに
  含めた一段証明 (d+s≤4) による**別証明**であり、新規の点数上界ではない。
  この QR₀ 会計 (Vieta ケースで P≤2(d+s)) は K0767 の観察、mod-9 QR 窓
  枠組みは K0072 の中核。
- **本項の新規内容**: (a) 6×m の 7 点円の占有行構造 2221 (22111 型の全称
  排除) — K1726 の gap 解決 (P≤8 からは従わない)、(b) R=2353705250 の
  5 弦プロファイルが 6 窓に入らない理由の説明、(c) m=11..150 の独立
  census 交叉検証、(d) 下記の単一 modulus 窓カウント表。

### 備考: 単一 modulus 窓カウント表 (追実験・M ≤ 150)

本項の手法 (QR₀・接点行込み) を一般幅 W に拡張し、h(W) = min_{M≤150}
max_{R,c} #{k<W: R−(c+2k)² ∈ QR₀(M)} を計算 (modulus_scan.py・独立実装
verify_hits.js で 24/24 再現):

```
W      5  6  7  8  9  10  11  12  13  14  15  16  17  18
h(W)   4  4  5  6  6   6   7   8   8   8   8   9  10  10
達成法  9  9 7,9 7,9,11 9 63  11  9,11 49,63 49,63 63  63 63,99 63,99
```

w=9..15 で h(w) = P(w)/2 (K0767 確定値 12,12,14,16,16,16,16 の半分) に
単一法で一致し、K0767 の標準形窓カウント (W₉..W₁₈=6,7,8,8,9,10,10,11,
12,12) を w=10,13..18 で改善する (w=13..15 は最終的な d+s≤8 が窓カウント
単独で出る)。**w=16 も curate した法探索 (M≤1100) で M=441・693 が 8 に
到達し、単一 modulus は w=9..16 の全帯で Vieta 側の最終値に到達する**
(M = 9,63,11,9,49,49,63,441)。**w=17..20 も CRT マスク分解による構造化積法
の探索で到達** (w=17: M=208593=3²·7²·11·43・w=18: M=360297=3²·7²·19·43・
w=19,20: M=1323=3³·7²・実験 README 追記 2 参照) し、単一 modulus は w=9..20
の全帯で目標値に到達する。本表は Vieta ケースの必要条件の強さの測定であり、
単独で P(w) 決定を主張しない。走査 (M≤150 全走査・M≤1100 curate・構造化積法
DFS) は有限事実。

## 範囲と限界

- 定理と系は全称 (手証明の mod 9 場合分けによる。機械全列挙は鏡像検証)。
  ただし系 1・系 4 の点数上界 (≤8) 自体は K0763 (P(6)=8)・K0813 (P(5)=8)
  の既存全称定理の別証明であり、新規の点数上界ではない (上記修正節参照)。
- census 交叉検証は m=11..150 の有限範囲。brute は有限 sanity であり
  証明ではない。
- 5×m 系 (系 4) は 5 行盤の極大配置・witness 探索レーン (K0810–K0815 系)
  の枝刈り補題としての応用可能性がある (未適用・将来課題)。
- 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・S2・
  全 closure class は全時点 UNKNOWN。verdict 不消費。
