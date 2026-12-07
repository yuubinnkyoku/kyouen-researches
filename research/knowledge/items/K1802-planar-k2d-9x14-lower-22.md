---
id: K1802
title: 平面 K_2D(9,14) ≥ 22（a=9 列2番目・線形域 K=m+a−1 の2連続目）。k=22 SA witness（seed 5・493.3s・2,377,629 moves・seed 1-4 は best 1-2 で停滞後に発見）の catalog-free Fraction 検査 C(22,4)=7315 組 0違反・独立実装でも 0違反。上界は K1758 予算定理 min(27, 29)=27 で値域 [22,27]。旧下界 21（K1800 列単調性埋め込み）からの更新
kind: proposition
status: proved
topics: [circle-4, planar-grid, capacity, column-exact, stabilization-length, sa-heuristic, lower-bound]
aliases: [k2d 9x14 lower bound 22, k2d 9x14 witness, a9 column second value, k2d 14x9 lower bound transpose]
relations:
- type: extends
  target: K1800
  note: 旧下界は (9,13) ≥ 21（K1800）の行追加埋め込みによる 21。本 witness は +1 更新で a=9 列の線形域 2連続目（m+8 予測値 22 を直撃）
- type: depends_on
  target: K1758
  note: 上界 K_2D(9,14) ≤ min(3a, m+2a−3) = min(27, 29) = 27（予算定理）
- type: related
  target: K1792
  note: (7,13)=19 と同じ「4 seed 停滞後に発見」パターン（seed 1-4 best_score 2,1,1,2 → seed 5 が 493.3s で witness）。停滞の非情報性の5事例目
artifacts:
- path: research/experiments/planar-k2d-a9-column-20261207/output/sa_9x14_k22_s5.json
  role: data
  note: (9,14) k=22 SA seed 5 found:true・witness 発見（493.3s・2,377,629 moves・best_score 0）→ K_2D(9,14) ≥ 22
- path: research/experiments/planar-k2d-a9-column-20261207/output/sa_9x14_k22_s1.json
  role: data
  note: SA seed 1-4 は found:false（best_score 2/1/1/2・各600s）。seed 2-5 を同梱
- path: research/experiments/planar-k2d-a9-column-20261207/output/wit_9x14_k22_s5.json
  role: data
  note: k=22 witness [4,6,8,9,13,19,30,31,43,51,57,63,74,95,98,100,101,115,116,117,118,122]（box [9,14,1]・id=x+9y）。列点数は x0,x1,x4,x8 が3点・x2,x3,x5,x6,x7 が2点（列不足和 5 = 3a−k・k=3a−5 型・5ペア列分割 {1,1,1,1,1}）・行 y9 は空行
- path: research/experiments/planar-k2d-a9-column-20261207/output/verify_9x14_k22_s5.json
  role: verifier
  note: witness の catalog-free Fraction 検査（verify_witness.py・外心明示・列挙器とコード非共有）。C(22,4)=7315 組・0違反・safe:true
- path: research/experiments/planar-k2d-a9-column-20261207/output/indep_verify_9x14_k22_s5.json
  role: verifier
  note: 第二検証器（indep_verify_witness.py・from-scratch・外接円明示・K1800 で対照実験済み）でも 7315 組 0違反
- path: research/experiments/planar-k2d-a9-column-20261207/output/ext_9x14_k22_new.json
  role: data
  note: 構成的延長探索 new モード: 9×14 に埋め込み可能な全出版 witness 基底18種（(9,13) k21〔K1800〕含む・need 1）で k=22 構成不能（budget 中断ゼロ・完全）
- path: research/experiments/planar-k2d-a9-column-20261207/output/ext_9x14_k22_all.json
  role: data
  note: 同 all モードでも全18基底陰性（budget 中断ゼロ）。(9,13) witness への1点追加拡張は存在しない。witness は新構造
- path: research/experiments/planar-k2d-a9-column-20261207/output/extend_k23_a9t14.js
  role: source
  note: extend_k23.js の BASES を 9×14 埋め込み可能18基底（K1800 witness 含む）に拡張した検証用コピー（検索コア不改変・selftest pass）
scope: >-
  平面格子 {0..8}×{0..13}（禁止=4相異点が同一円周上 or 同一直線上）の
  最大安全集合サイズの下界 K_2D(9,14) ≥ 22 の確定。上界は K1758 予算定理により
  27。値域 [22,27]。転置対称性により K_2D(14,9) ≥ 22 も従う。
---

## 主張

1. **K_2D(9,14) ≥ 22**（a=9 列2番目の確定値・線形域 2連続目）。witness
   `[4,6,8,9,13,19,30,31,43,51,57,63,74,95,98,100,101,115,116,117,118,122]`
   （box [9,14,1]・id=x+9y・SA seed 5・493.3s・2,377,629 moves）。
   catalog-free Fraction 検査 C(22,4)=7315 組 0違反。独立実装
   （indep_verify_witness.py・K1800 出版・対照実験済み）でも 7315 組 0違反。
   旧下界は (9,13) ≥ 21（K1800）の埋め込みによる 21。
2. **上界 27 は K1758 予算定理**: min(3a, m+2a−3) = min(27, 29) = 27。
   値域 [22,27]。転置で K_2D(14,9) ≥ 22。
3. **線形域 K=m+a−1 の a=9 で 2連続**: (9,13) ≥ 21・(9,14) ≥ 22 が
   予測値（m+8）を直撃。a=6 の 6連続・a=7 の 4連続に並ぶ列方向の証拠。
4. **witness 構造**: 列点数は x0,x1,x4,x8 が3点・x2,x3,x5,x6,x7 が2点
   （列不足和 5 = 3a−k・k=3a−5 型・5ペア列分割 {1,1,1,1,1}）。
   行 y9 は空行・行帽 ≤3。
5. **構成的延長は完全陰性**: 9×14 に埋め込み可能な全出版 witness 基底
   18種（(9,13) k21〔K1800・need 1〕・(7,14) k20・(7,14) k19×2・
   (8,12) k19・(7,13) k19・(6,13) k18・(7,12) k18・(8,11) k18・
   (6,12) k17×2・(7,11) k17・(8,10) k17・(6,11) k16・(6,13) k16・
   (7,10) k16・(8,9) k17・(6,9) k14）を all・new 両モードで完全排除
   （budget 中断ゼロ）。**(9,13) witness への1点追加では k=22 に届かない**。
   witness は既知構造の延長でない新構造。陰性は構成族の完全排除であり
   一般の非存在証明ではない。
6. **SA 停滞の非情報性・5事例目**: seed 1-4 は best_score 2/1/1/2 で
   停滞し、seed 5 が発見。(7,13)（K1792）・(8,14)（K1794）・(8,9)
   （K1797）と同じパターン。

## 方式

- 下界 witness は hunt20_sa.js（K1790 出版コード）で発見。
  catalog は 9×14（sha256 pin 837d81db…・101,025 quads・
  gen_catalog --verify PASS に加え独立監査
  〔外接円バケット・catalog_audit_indep.js〕でも PASS・K1800 addendum）。
  SA 検索のみに使用し、下界の正当性は witness の catalog-free
  Fraction 検査に依存。
- 検証は2実装（verify_witness.py・indep_verify_witness.py）。
- 構成的延長探索は extend_k23_a9t14.js（selftest pass）。

## エピステミック状態

K_2D(9,14) ≥ 22 は Fraction 検査 witness による厳密下界。上界 27 は
K1758 出版予算定理。SA はヒューリスティック（seed 1-4 の陰性は何も
証明しない）。k=23 (=3a−4) の完全列挙は pack_enum6 系で a=9 未構築
（本項目の主張には未使用）。標準 11×11 空盤・19 roots・二石 root
{60,27}・第三手 {100,108}・全 closure class は全時点 UNKNOWN・
verdict 不消費。check.py/build.py 未実行（sandbox に repo 全体なし・
慣例開示）。
