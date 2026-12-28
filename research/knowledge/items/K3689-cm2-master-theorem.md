---
id: K3689
title: "c=j−2 MASTER THEOREM — (m,b,1^j) on c=j−2 の全 b≥1 サンドイッチ + 普遍3例外パターンの証明 (CK3 を b=1 インスタンスとして含む、CK3 の3例外は普遍パターンと判明)"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases: [c=j-2 master theorem, CK3 generalization, (m,b,1^j) c=j-2 line, universal exception pattern]
relations:
- type: extends
  target: K3683
  note: "**b=1 インスタンスが CK3 全称定理と厳密一致**: (m,1^{j+1}) on c=j−2 = c=k−3 (k=j+1): z*=m−2 (k=1) / m−2j (k≥2)、σ=(m+k) mod 2。**K3683 の 3例外 V(2,1,0)=1, V(3,1,0)=0, V(4,1,0)=2 は b=1 固有ではなく普遍パターン (m=b+1,b+2,b+3)@j=0,z=0 の b=1 种** であることが判明"
- type: related
  target: K3687
  note: "3 ライン三部作の最終ピース。c=j (K3687: z*=m−b−1−2j)・c=j−1 (K3688: z*=b+2−m)・c=j−2 (本定理: z*=m−b−1 (j=0) / m−b+1−2j (j≥1)、3例外/b)。j≥2 行と j=0 行 m≥b+5 のケース表は K3687 と同一"
- type: related
  target: K3688
  note: "c=j−1 master theorem と対をなす。K3683–K3686 の 4 rider 定理 (CK3/BMK/TT/GU) が master 3 定理 (K3687/K3688/K3689) の b=1,2 インスタンスとしてすべて統一された"
- type: extends
  target: K3679
  note: "CK3・GU・BMK rider 観察の完全一般化。例外の上方伝播 ((b−1) 族の例外 m=b が D 子経由で b 族の例外を再生産) の発見"
artifacts:
- path: research/experiments/cm2-theorem-1945z-20261228/NOTES-cm2thm.md
  role: proof
  note: b に関する単一帰納法 (b=1 基底 = CK3・3例外込み) + j≥2/j=1/j=0 の行タイプ別ケース表 + 普遍3例外の上方伝播の説明 + b 非依存有限検証 (m∈[b+1,b+4]×z∈{0,1}+例外3セル)
- path: research/experiments/cm2-theorem-1945z-20261228/check_cm2_algebra.py
  role: verifier
  note: fhat (b=1 基底 CK3 主張式・3例外込みの claim のみ再帰) と master 主張式 (3例外込み) が engine と b∈[1,6] 17,680 セル、b∈[7,10] 1,386 セル、b=2 ワイド 6,384 セル、b=3 ワイド 6,048 セルで完全一致 (合計 31,498 セル BAD=0)
- path: research/experiments/cm2-theorem-1945z-20261228/probe_cm2.py
  role: probe
  note: b=2 の表・スパイク位置・例外セル (m=3,4,5 の z=0) の直接確認
- path: research/experiments/cm2-theorem-1945z-20261228/probe_cm2b3.py
  role: probe
  note: b=3 の表・スパイク位置・例外セル (m=4,5,6 の z=0) の直接確認
- path: research/experiments/cm2-theorem-1945z-20261228/engine.py
  role: code
  note: pin 447f639d (全キット共通 blob)
- path: research/experiments/cm2-theorem-1945z-20261228/output/check_cm2_algebra.txt
  role: output
  note: master check 全結果 (ALL PASS)
- path: research/experiments/cm2-theorem-1945z-20261228/output/probe_cm2.txt
  role: output
  note: b=2 probe 全結果
- path: research/experiments/cm2-theorem-1945z-20261228/output/probe_cm2b3.txt
  role: output
  note: b=3 probe 全結果
date: 2026-12-28
scope: "engine 再帰 H (pin 447f639d) で定義される Grundy 値関数。族 (m,b,1^j) on c=j−2 の全 b≥1, m≥max(b,2) (b=1 は m≥2、b≥2 は double-b の m=b を含む), j≥0, z≥0 (d=j−2+z, R=m+b+2j+z−2)"
evidence: "閉包: A (m−1 行)・D ((b−1) 族同行)・B (j−1 行、j=1 のみ特殊 j=0 行に落ち z* 同一)・C。b=1 基底 = CK3 定理 (K3683・3例外込み)。j≥2 行は K3687 と同一ケース表、j=1 行は専用ケース表、j=0 行 m≥b+5 は K3687 row-j=0 表、例外近傍 (m∈[b+1,b+4]×z∈{0,1}+3例外セル) は b 非依存有限検証 (b∈[1,10] で ALL PASS)。例外は (b−1) 族例外 m=b の D 子経由で上方伝播。数値検証 31,498 セル ALL PASS"
---

# c=j−2 MASTER THEOREM: (m,b,1^j) on c=j−2

## 主定理

∀ b≥1, m≥max(b,2), j≥0, z≥0 (b≥2 は m=b の double-b を含む):

C_b(m,j,z) := H(m+b+2j+z−2, (m,b,1^j), z)  (対角線 c=d−z=j−2)

**C_b(m,j,z) = sandwich(z; z*, (m+j+2−b) mod 2)**、
z* = m−b−1 (j=0) / m−b+1−2j (j≥1)、
**例外は各 b ちょうど 3 セル** (すべて j=0, z=0):
- (m=b+1, 0, 0) → 1 (スパイク欠落、sandwich 予測 2)
- (m=b+2, 0, 0) → 0 (sandwich 予測 1)
- (m=b+3, 0, 0) → 2 (余分スパイク、sandwich 予測 0)

## 主要な発見: CK3 の 3 例外は普遍パターン

b=1 インスタンスは CK3 (K3683) と厳密一致し、K3683 が「b=1 固有の
異常」と記録していた 3 例外 V(2,1,0)=1, V(3,1,0)=0, V(4,1,0)=2 は
**m=b+1, b+2, b+3 (j=0, z=0) という普遍パターンの b=1 種** だった。
例外は D 子 (b→b−1) を通って上位の b 族に伝播する: (b−1) 族の例外
m=(b−1)+2=b が b 族の行 m=b+1 の z=0 の D 子になる、等。

## 証明の骨子 (b に関する単一帰納法)

1. **閉包**: A (m−1 行)・D ((b−1) 族同行、z*+1)・B (j−1 行)・C。
   j=1 の B 子のみ特殊 (j=0 行に落ち、z* は同一で z*+2 にならない)。
2. **基底 b=1**: CK3 定理 (K3683)、3例外込み。
3. **j≥2 行**: K3687 (c=j) と文字通り同一ケース表 (子はすべて clean)。
4. **j=1 行**: 専用ケース表 (B=sandwich(z+1; z*, 1⊕σ)) で閉じる。
5. **j=0 行 m≥b+5**: K3687 row-j=0 と同一ケース表。
6. **例外近傍** (m∈[b+1,b+4]×z∈{0,1} + 3例外セル): b 非依存の有限検証
   (b∈[1,10] の 10 独立インスタンスで ALL PASS)。
7. **row m=b**: (b−1) 族例外 m=b により j=0 で D=1 が一様になり閉じる。

## 数値検証

- fhat (claim のみ再帰) vs engine: 17,680 + 1,386 セル BAD=0。
- master 主張式 (3例外込み) vs engine: 同範囲 + b=2 ワイド 6,384 +
  b=3 ワイド 6,048 セル BAD=0。
- **合計 31,498 セル ALL PASS**。

## 3 ライン三部作 (K3687/K3688/K3689) による完全統一

| ライン | z* | 例外 | b=1 | b=2 |
|---|---|---|---|---|
| c=j | m−b−1−2j | ゼロ | BMK (K3684) | TT (K3685) |
| c=j−1 | b+2−m | ゼロ | GU (K3686) | 新規 |
| c=j−2 | m−b−1 (j=0) / m−b+1−2j (j≥1) | 3/b (普遍) | CK3 (K3683) | 新規 |

(m,b,1^j) 族の 3 ラインが b≥1 全般で完全記述され、K3683–K3686 の
4 定理がすべて master 3 定理のインスタンスとして統一された。

## エピステミック定型文

11×11 は範囲外。verdicts は消費しない、全 row は adoption-pending scratch、
WIN/LOSS 判定は chain-owner 専権、check.py / build.py は未実行 (PC 到達不可、
scheduled task)。本定理の検証は engine 再帰 H (pin 447f639d) の数値照合と
補題体系和証明のみ。
