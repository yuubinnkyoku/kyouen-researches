---
id: K2182
title: "cap2 非対角方向の全称化（埋め込み定理）: cap2(a,b)=2a（∀b≥a+1）が機械検証済みの各 a=2..9 で確定 + しきい値 cap2(a,a+1)=2a の a=7,8,9 延伸（SAT 2,098n/12,907n/658,311n）+ b=a+2 の SAT 確認（a=6,7,8）+ 無制限 cap への応用 cap(9,10) ≥ 18・cap(8,9) ≥ 16・cap(7,8) ≥ 14"
kind: proposition
status: proved
topics: [circle-4, collinear-4, 2d-grid, restricted-capacity, embedding, non-diagonal, sharp-threshold, universal-in-b, explicit-witness, complete-enumeration]
aliases: [cap2 embedding theorem, cap2 non-diagonal universalization, threshold extension a=7..9]
relations:
- type: extends
  target: K2168
  note: "しきい値 cap2(a,a+1)=2a を a=2..6 から a=7,8,9 に延伸（(7,8)@14・(8,9)@16・(9,10)@18 SAT・上限 2a は自明）。b=a+2 の SAT 確認も (6,8)・(7,9)・(8,10) に追加。"
- type: depends_on
  target: K2169
  note: "K2169 未解決2（cap2(a,b)=2a 予想の b→∞ 方向）を、検証済みの各 a については埋め込みで閉じた。2列定理 cap2(2,b)=4（∀b≥3）は本定理の a=2 の場合として包含される。"
- type: related
  target: K2159
  note: "上界 2a は kmax=2×列数。ペア和の枝刈り（補題S）が SAT 探索の実効性を支える。"
artifacts:
- path: research/experiments/2d-cap2-tall-embedding-1115z-20261212/README.md
  role: proof
  note: 埋め込み定理の本文・しきい値表・全証人の独立再検証記録
- path: research/experiments/2d-cap2-tall-embedding-1115z-20261212/output/k5_9x10_18.json
  role: data
  note: (9,10)@18 SAT 658,311n 証人（a=9 しきい値・cap(9,10) ≥ 18 の根拠）
- path: research/experiments/2d-cap2-tall-embedding-1115z-20261212/scripts/verify_witnesses.js
  role: code
  note: 全 SAT 証人を両 ablib 述語で独立再検証（72 OK / 0 BAD・2回 byte-identical）
scope: >-
  曲線4点ゲーム（q=4）2D格子 a×b 盤の制限付き容量 cap2(a,b)（各列高々2点）の
  非対角方向について: (1) 埋め込み定理（紙）: cap2(a,a+1)=2a が成り立つ各 a に
  ついて cap2(a,b)=2a がすべての b≥a+1 で成り立つ。(2) 機械検証済みの
  a=2..9 により、b≥a+1 の全領域（各 a の列）で cap2(a,b)=2a が確定。
  (3) 新規 SAT 証人によるしきい値表の延伸と、無制限 cap への構成的下限。
  ∀a での一斉全称（cap2(a,a+1)=2a ∀a）は予想として区別。
---

## 定理（埋め込み）

**cap2(a,a+1)=2a が成り立つ各 a について、cap2(a,b)=2a（∀b≥a+1）。**

証明: 上界 cap2(a,b) ≤ 2a は kmax=2・a 列から自明。下界: a×(a+1) 盤上の
T=2a 有効配置は、そのまま a×b（b≥a+1）盤の有効配置である（a×(a+1) は
a×b の部分盤であり、禁止4点組は盤が大きくなっても増えない）。∎

機械値 cap2(a,a+1)=2a（a=2..9: a=2..6 は K2168、a=7,8,9 は本項の新規 SAT）
と合わせて、**a=2..9 の各列について b≥a+1 全域で cap2(a,b)=2a が確定**。
これにより K2168 予想・K2169 未解決2の b 方向（b→∞）は、検証済みの各 a に
ついて閉じた。残る開放部分は ∀a（一斉全称）のみ。

## 新規機械値（SAT・上限 2a は自明なのでこれで確定）

| (a,b) | T=2a | nodes | 備考 |
|---|---|---|---|
| (7,8) | 14 | 2,098 | b=a+1 |
| (8,9) | 16 | 12,907 | b=a+1 |
| (9,10) | 18 | 658,311 | b=a+1・793s |
| (6,8) | 12 | 35 | b=a+2 |
| (7,9) | 14 | 97 | b=a+2 |
| (8,10) | 16 | 255 | b=a+2 |

全証人: 両 ablib 述語 C(n,4) 全組検査違反 0（エンジン内蔵 verify3d に加え
キットの verify_witnesses.js で独立再検証・盤内・重複なし・各列 ≤2 点）。

## 無制限 cap への応用（構成的下限）

- **cap(9,10) ≥ 18**（補題S上界 22・従来の貪欲下界を更新）
- **cap(8,9) ≥ 16**（上界 19）
- cap(7,8) ≥ 14（上界 17・a7 行貪欲下界と同値）

## エピステミック状態

- 再採番注記（2026-12-12 1215z）: 本項は 11:20Z（568bbc5a）に旧 K2170 として出版された後、K番号三重衝突
  （10:43-10:48Z 先出版の pairsum 側 K2170-K2172 が実在）の解消のため K2182 に再採番
  （AGENTS.md「main に既に存在する K番号は変更しない」・先出版側が番号保持）。
  内容は旧項から id・相互参照の採番のみ変更（旧 item は削除済み・別コミット）。
- 本定理（各 a についての ∀b）は紙証明（埋め込みは自明だが、K2168/K2169 では
  明示されていなかった）。前提となる cap2(a,a+1)=2a は a=2..9 で完全列挙。
- ∀a（一斉全称）は予想（開放）。対角 cap2(a,a)=2a−1 の ∀a も予想（K2168）。
- check.py/build.py 未実行（repo checkout なし・慣例開示）・パソコン到達不可
  （scheduled task 実行）。

## 未解決（次回候補）

1. cap2(a,a+1)=2a の a=10,11（(10,10)@19 SAT 探索は本セッションで実行中・
   (11,11)@21 は未実行）。埋め込み定理の適用範囲がさらに広がる。
2. ∀a 一斉全称の証明（対角線障害の構造定理化と一体）。
3. cap(9,10) の上界側（補題S 22 からの改善）と (9,10)@19..21 の無制限探索。
