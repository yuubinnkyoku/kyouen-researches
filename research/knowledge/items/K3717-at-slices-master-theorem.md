---
id: K3717
title: "全 1 族スライス A_t のマスター定理 (全 t≥0、t について一様な全称証明) — t 偶数は階段 ECHO + k=t−1 FIT@1 + k≥t 純パリティ、t≡1(4) は階段 + k≥(t+1)/2 純パリティ、t≡3(4) は階段 + k≥(t+1)/2 の FIT@(t+1)/2 alive 半直線。全 1 境界の alive が完全記述され、A5..A10 相当点を包含。A6 の死閾値は k≥6 (旧記録 k≥7 の corrigendum)"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases: [all-ones slice master theorem, A_t closed form, A-side master theorem, alive half-line for t=3 mod 4, uniform-in-t proof A-side]
relations:
- type: related
  target: K3716
  note: "S 側マスター定理の A 側対応物。両方揃い、単トークン境界と全 1 境界の oracle が全 s/t で常備された。S 側は交互法則 (alive ⟺ s 偶)、A 側は非交互・mod 4 構造"
- type: subsumes
  target: K3693
  note: "全 1 境界の個別定理 (A5..A10 相当点) は本定理の t=5..10 の特殊ケースとして包含"
- type: subsumes
  target: K3715
  note: "A10 (t=10) は本定理の t 偶数ケース: 階段 2≤k≤8、k=9 FIT@1、k≥10 純パリティ (死閾値 k≥10、K3715 記述と整合)"
- type: corrects
  target: K3712
  note: "K3712 NOTES の A6 記述「k≥7 で純パリティ」は不正確、正しくは k≥6 (t 偶数ケース k≥t=6)。engine 直接確認済み (t=6, k=6 全 0)"
- type: related
  target: K3713
  note: "c=j−7 死条件分類器の oracle A10/S9 は本定理の t=10/t=9 特殊ケース。c=j−8 以降の分類器にも本定理が境界 oracle を供給する"
artifacts:
- path: research/experiments/cm7-ageneral-2230z-20261228/NOTES-cm7ageneral.md
  role: notes
  note: 定理陈述・t 一様証明の構造 (P1-P3 + 記号 case 列挙 A0..A11)・corrigendum (A6 閾値 k≥6)・意義
- path: research/experiments/cm7-ageneral-2230z-20261228/prove_a_general.py
  role: verification
  note: 記号 case 列挙 99 恒等式 (A0..A11 × z 地域 × パリティ、R=0 基底値チェック含む) + 代表点機械検証 62 (手導出スリップ検出器、本回 0 件) + closure grid 28,508 セル (t=0..15) + 生 engine クロスチェック 28,908 セル (空族 400 含む) + far spots 2,023 (z≤300)、ALL PASS
- path: research/experiments/cm7-ageneral-2230z-20261228/output/prove_a_general.txt
  role: output
  note: 検証実行ログ (ALL PASS)
- path: research/experiments/cm7-ageneral-2230z-20261228/probe_a_series.py
  role: probe
  note: 行分類 probe (t=0..14、行型の系列構造の可視化)
- path: research/experiments/cm7-ageneral-2230z-20261228/output/probe_a_series.txt
  role: output
  note: 行分類 probe 出力 (階段幅・FIT 頭・alive 行の系列)
- path: research/experiments/cm7-ageneral-2230z-20261228/probe_a_general.py
  role: probe
  note: 一般形の事前確認 (t=0..20, k≤t+16, z≤2t+60、44,395 セル engine 直接照合 BAD=0)
- path: research/experiments/cm7-ageneral-2230z-20261228/output/probe_a_general.txt
  role: output
  note: probe 実行ログ (ALL PASS)
- path: research/experiments/cm7-ageneral-2230z-20261228/engine.py
  role: code
  note: pin 447f639d (全キット共通 blob)
- path: research/experiments/cm7-ageneral-2230z-20261228/MANIFEST-sha256
  role: manifest
date: 2026-12-29
scope: "全 1 族スライス A_t (セル H(2k+z−t,(1^k),z)、k≥0、t≥0、すべての z≥0 (R≥0))。(m,b,1^j) ライン本体・11×11 は管轄外"
evidence: "全称証明 (t について一様): R 帰納 + 記号パリティ case 列挙 99 恒等式 (closure 値は行型・z 地域・パリティのみで決まるという観察、分岐点は階段頭・FIT 頭のみ) + 代表点機械検証 62 + 数値検証 (closure 28,508 セル + engine 28,908 セル + far spots 2,023、すべて BAD=0、t=0..15) + probe 44,395 セル (t=0..20)。engine pin 447f639d"
---

# 全 1 族スライス A_t のマスター定理 (K3717・証明済み)

K3716 (S 側マスター定理) の直後、A 側 (全 1 族) 全体を t について
一様に全称証明した。

## 定理

すべての t≥0、k≥0、z≥0 (R=2k+z−t≥0) に対し H(R, (1^k), z) は:

- k=0: 空族 0。
- t≤1: 全行純パリティ k%2 (dead)。
- t≥2, k=1: FIT@(t−1)。
- t 偶数 ≥2: 2≤k≤t−2 は階段 ECHO(t−1−2⌊k/2⌋, 0)、
  k=t−1 は FIT@1、k≥t は純パリティ (dead)。
- t≡1 (4), t≥5: 2≤k≤(t−1)/2 は階段 ECHO、
  k≥(t+1)/2 は純パリティ (dead)。
- t≡3 (4), t≥3: 2≤k≤(t−1)/2 は階段 ECHO、
  k≥(t+1)/2 は **FIT@((t+1)/2) (alive 半直線)**。

**系**: alive は (a) t≡3 の半直線、(b) 普遍の k=1 FIT 行、
(c) t 偶数の k=t−1 FIT@1 単独行、のみ。死の閾値: t 偶数 k≥t、
t≡1 k≥(t+1)/2、t≡3 は死なない。

**corrigendum**: 旧記録の「A6 は k≥7 で純パリティ」は不正確、
正しくは **k≥6** (t=6, k=6 全 0 を engine 直接確認)。

## 証明の構成

P1: R 帰納。P2: closure 方程式 mex({claim(t,k−1,z+1)} ∪
{1^claim(t,k,z−1)}) の値が (t 类、k 类、z 地域、パリティ) のみで
決まる (A 側の除去子は z+1 シフト、階段子は同 w (k 奇) / w+2
(k 偶))。case 群 A0..A11 (99 恒等式) が全 t を同時検証。
P3: 代表点 62 個の実計算照合 (スリップ 0 件 — A8 の w' 偶数・
A10 の head 偶数の z=0 境界を事前処理)。数値検証: t=0..15 で
closure 28,508 + engine 28,908 + far spots 2,023、すべて BAD=0。
probe は t=0..20 の 44,395 セル engine 直接照合 BAD=0。

## 意義

- スライス系列 A 側の完全閉包。S 側 (K3716) と合わせ、任意の
  ライン (c=j−8, −9, …) の死条件分類器に両境界 oracle が常備。
- A 側の非交互性の機構が判明: t≡3 では FIT 頭=(t+1)/2 の半直線が
  自己保存 (A11: child=FIT(head,1⊕σ) が同型)。

## エピステミック定型

pinned engine の残余ゲームモデルの Grundy 値についての全称定理。
11×11 空盤への含意は主張しない。11×11 空盤 UNKNOWN 不変。
verdicts 不消費。全行 adoption-pending scratch。WIN/LOSS 判定は
chain-owner 専権。check.py / build.py 未実行 (PC 到達不可、
scheduled task)。
