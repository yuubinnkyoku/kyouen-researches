---
id: K1804
title: 平面 K_2D 列の全称閉包 a=5,6,7 — K_2D(5,m)=15 ∀m≥12・K_2D(6,m)=18 ∀m≥13・K_2D(7,m)=21 ∀m≥16。埋め込み下界+列キャップ上界の2行証明で a=2..7 の各列が tail も含め確定し a=5 は m≥5・a=6 は m≥6・a=7 は m≥10 で完結。3a witness 3本の独立再検証（BigInt 行列式・catalog-free・0違反）
kind: proposition
status: proved
topics: [circle-4, planar-grid, capacity, column-exact, universal-closure, stabilization-length]
aliases: [k2d universal closures a5 a6 a7, k2d 5xm tail 15, k2d 6xm tail 18, k2d 7xm tail 21, k2d family tails complete]
relations:
- type: extends
  target: K1758
  note: K1758 が a=4 で確立した全称閉包（K_2D(4,m)=12 ∀m≥9）と同じ埋め込み下界+列キャップ上界の論法を a=5,6,7 に拡張。K1758 正誤3の修正予想（偶数aは2a+1・奇数a≥5は2a+2）の m_stab 値 12,13,16 がそのまま閉包の開始点
- type: depends_on
  target: K1783
  note: K_2D(5,12)=15=3a・m_stab(5)=12。閉包の下界 witness [0,3,4,5,6,10,23,26,32,36,49,52,53,57,59]（box [5,12,1]・id=x+5y）
- type: depends_on
  target: K1784
  note: K_2D(6,13)=18=3a・m_stab(6)=13。閉包の下界 witness [0,2,11,14,18,28,32,40,45,47,51,54,61,63,64,67,73,77]（box [6,13,1]）
- type: depends_on
  target: K1790
  note: K_2D(7,16)=21=3a・m_stab(7)=16。閉包の下界 witness [0,1,4,8,18,26,29,38,47,49,52,60,69,72,80,90,93,103,105,107,111]（box [7,16,1]）
- type: related
  target: K1803
  note: a=7 列 m=10..16 の完結（16,17,18,19,20,20,21）に tail 閉包 21 ∀m≥16 を接続し a=7 が m≥10 で完結
artifacts:
- path: research/experiments/planar-k2d-universal-closures-20261207/README.md
  role: proof
  note: 主張・2行証明・独立再検証の説明・再現コマンド・範囲と限界
- path: research/experiments/planar-k2d-universal-closures-20261207/output/indep_verify_3a_witnesses.json
  role: verifier
  note: 3 witness の独立再検証レポート（BigInt 4×4 行列式 |x²+y²,x,y,1|・catalog-free・外心不使用・C(15,4)=1365/C(18,4)=3060/C(21,4)=5985 組すべて 0違反・各列ちょうど3点・自己テスト3件 PASS・決定的出力 2走 byte-identical）
- path: research/experiments/planar-k2d-universal-closures-20261207/scripts/indep_verify_closure.js
  role: verifier
  note: 独立検証器（K1783/K1784/K1790 の検証器とコード非共有・行列式のみ・引数なし実行で内蔵3ケースを検査し JSON を出力）
scope: >-
  平面格子 {0..a−1}×{0..m−1}（禁止=4相異点が同一円周上 or 同一直線上）の
  最大安全集合サイズ K_2D(a,m) の a=5,6,7 列の全称閉包（m ≥ m_stab(a) で 3a）。
---

## 主張

1. **K_2D(5,m) = 15 ∀m ≥ 12**・**K_2D(6,m) = 18 ∀m ≥ 13**・**K_2D(7,m) = 21 ∀m ≥ 16**。
2. 各列は既出版の有限値域と接続して完結する:
   - a=5: m=5..12 は 9,10,11,12,13,14,14,15（K_5・K1758・K1757・K1783）+ 本項 tail → **m≥5 で完結**
   - a=6: m=6..13 は 11,13,13,14,15,16,17,18（K1758・K1791）+ 本項 tail → **m≥6 で完結**
   - a=7: m=10..16 は 16,17,18,19,20,20,21（K1798・K1796・K1803）+ 本項 tail → **m≥10 で完結**
   - a=2,3,4 は K1744（閉形式）・K1758 閉包で既に全 m 範囲確定済み。
   各 a の m < 上記開始点の小盤値は本項の範囲外（未計算のまま）。
3. a=8 は未決: (8,16) k=23 (=3a−1) Pモード完全列挙が進行中（全陰性なら
   K_2D(8,16)≤22 より m_stab(8)≥17）。(8,17) k=24 (=3a) ハントが
   m_stab(8)=17（偶数則 2a+1 どおり）対 ≥18 を決定する。

## 証明

各 a ∈ {5,6,7} について m ≥ m_stab(a) とする（m_stab(5)=12・m_stab(6)=13・m_stab(7)=16）。

- **上界 ≤ 3a**: m ≥ m_stab(a) ≥ 4 のとき各鉛直列 x は m ≥ 4 個のセルを持つ。
  同一鉛直列の4点は同一直線上（共線）で禁止されるので、安全集合の各列は
  高々3点。合計 ≤ 3a。
- **下界 ≥ 3a**: K_2D(a, m_stab(a)) = 3a の witness（K1783/K1784/K1790・いずれも
  各列ちょうど3点）を y 方向に空行を付けて {0..a−1}×{0..m−1} に埋め込む。
  埋め込みは各点の座標を保存する。埋め込み像のある4点組が大盤で禁止
  （共円 or 共線）なら、その4点の座標は小盤の witness 内でも同じ相対位置に
  あり、同じ円・直線上にある。これは witness の安全性（全4点組が禁止されない）
  に矛盾する。よって埋め込み像は安全で、サイズ 3a より K_2D(a,m) ≥ 3a。∎

証明は初等幾何のみ（列キャップ・埋め込み）で新しい計算に依存せず、
依存する3等式は各項目で proved（有限完全列挙の上界 + Fraction 検査 witness の下界）。

## 独立再検証

3 witness を独立検証器（BigInt 4×4 行列式 |x²+y², x, y, 1|・det=0 ⟺ 共円 or 共線・
外心もカタログも不使用・K1783/K1784/K1790 の検証器とコード非共有）で再検証:

| witness | k | 4点組 | 違反 | safe | 各列3点 |
|---|---|---|---|---|---|
| (5,12) | 15 | 1365 | 0 | true | true |
| (6,13) | 18 | 3060 | 0 | true | true |
| (7,16) | 21 | 5985 | 0 | true | true |

自己テスト3件（円周4点 det=0・共線4点 det=0・一般4点 det≠0）PASS。
出力は決定的（タイムスタンプなし・2走 byte-identical）。

## エピステミック状態

閉包は全称証明（埋め込み+列キャップ・出版済み witness と初等幾何のみに依存）。
依存する K_2D(5,12)=15・K_2D(6,13)=18・K_2D(7,16)=21 は各項目で proved。
m < m_stab(a) の小盤値は本項では計算せず既出版値のみ参照。標準 11×11 空盤・
19 roots・二石 root {60,27}・第三手 {100,108}・全 closure class は全時点 UNKNOWN・
verdict 不消費・check.py/build.py 未実行（sandbox に repo 全体なし・慣例開示）。
