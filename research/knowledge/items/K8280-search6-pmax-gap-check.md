---
id: K8280
title: "3xM q=4 comp2: K8272 の独立再検証（異なる手法: ギャップクラス (c,p) 正方形完全列挙 4,709 対・0 span、Hensel 根相互検証も再現 0 bases）+ K8272 限界節の search14 pbound 誤り（24,117 → 正しく 46,415、誤値だと 514 素数が未走査）"
kind: verification
status: verified
date: 2026-12-31
lanes: [fast-lane]
topics: [three-row-q4, comp2, mult-distribution, hensel-lifting, soundness-patch, independent-verification, erratum]
aliases: [search6 gap re-verification, search14 pbound erratum]
relations:
  - {type: reverifies, target: K8272, note: "Hensel 根リフトによる閉包を、(c,p) 正方形列挙という独立手法で再検証し一致"}
  - {type: corrects, target: K8272, note: "限界節の「search14 は p ≤ 24117」は誤り。正しく p ≤ (1e28+8)^(1/6) = 46415"}
  - {type: certifies, target: K8278, note: "ラダー F=6 系 11 mults の 1e13 不在下界が2つの独立列挙で認証済み"}
artifacts:
  - {path: research/experiments/three-row-q4-absence-ladder-20261231/scripts/gap6_check.js, role: gap-class-enumerator}
  - {path: research/experiments/three-row-q4-absence-ladder-20261231/scripts/gap6_crosscheck.js, role: hensel-root-crosscheck}
  - {path: research/experiments/three-row-q4-absence-ladder-20261231/output/gap6_check_1e13.txt, role: gap-empty-certificate}
  - {path: research/experiments/three-row-q4-absence-ladder-20261231/output/gap6_crosscheck_1e13.txt, role: crosscheck-pass}
---

# K8280: search6@1e13 ギャップ閉包の独立再検証と search14 pbound エラータ（0510z fast lane 継続）

## 背景

K8270 の search6@1e13 は Hensel 進行素数を pmax=1e4 にキャップしていたが、
Smax=1e13 では真の pbound = (1e26+8)^(1/6) = 21,544 が必要。このギャップは
0330z lane が K8272 として閉包済み（299 素数の Hensel 根リフト、候補 0 件）。
本項目は (1) 異なる手法による独立再検証、(2) K8272 限界節の数値誤りの指摘。

## 独立再検証（手法が異なる）

ギャップクラスを桁議論で完全に特徴づけると:
s ≤ 1e13 が split 素数 p ∈ (1e4, 21544] を f ≥ 6 で持つ ⟺
s²+8 = c·p^6、c ≤ (1e26+8)/p^6 ≤ 99
（v_p = 6 ちょうど: p^7 > 1e28 > s²+8。第二の q^6 は不可能:
17^6·p^6 > 2.4e31 > 1e26）。

これにより 299 素数 × ≤99 の (c,p) 正方形テスト 4,709 対でギャップ全体を
直接列挙: **正方形 0 個、span 0 個**。K8272 の Hensel 根ルートも
gap6_crosscheck.js で再現: 全 299 素数で r, p^6−r とも [3, 1e13] 外、
進行基底 0 件 — PASS。2 つの独立した列挙が一致。

セルフテスト: 既知 mult=14 span s=146,335,776 を c·p^6 正方形再構成で
復元 PASS（正方形検出経路の陽性対照）。

## K8272 限界節エラータ

K8272 は「次回実行の汎用 search14 は p ≤ 24117 を使用する必要がある」と
記載しているが、Smax=1e14 の正しい pbound は
p ≤ (1e28+8)^(1/6) = **46,415**（46,415^6 ≤ 1e28+8 < 46,416^6）。
24,117 を使うと (24117, 46415] の split 素数 **514 個**が未走査のまま
残る。将来の search6@1e14 whale は 46,415 を使うこと。
gap6_check.js は Smax を引数に取り cmax を正しく導出するため、
1e14 のギャップクラス検査にもそのまま使える。

## 帰結

- ラダー（K8278）F=6 系 11 mults の 1e13 不在下界と、search6 が見つけた
  全 forced mult 初出（s* ≤ 1e13）の absence-below-s* が、2 つの独立した
  完全列挙で認証済みとなった。

## 限界・開示

- 本再検証は Smax=1e13 のみ。search11@1e15 は pbound=1000=pmax で
  類似ギャップなし。ラダー scan_F はキャップなし（pbound ≤ 2511）。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。
