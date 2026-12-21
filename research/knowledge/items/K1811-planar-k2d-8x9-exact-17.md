---
id: K1811
title: 平面 K_2D(8,9) = 17（確定値）。下界は K1797 witness（Fraction 検査 2380 組 0違反）、上界は k=18=3a−6 の完全列挙（pack_enum8・758 設定すべて陰性・K1808 に非依存）。a+m 上界予想の5番目の等号セル。偶数 a 連続ペア例外族 K_2D(a,a+1)=2a+1 の3例目
kind: proposition
status: proved
topics: [circle-4, planar-grid, capacity, exact-value, complete-enumeration, column-exact, growth-rule]
aliases: [k2d 8x9 exact 17, k2d 8x9 k18 enumeration, k2d a8 column, even-a consecutive pair exception]
relations:
- type: extends
  target: K1797
  note: K1797 の下界 17（witness・Fraction 検査 2380 組 0違反）を完全列挙による上界 17 で閉じる
- type: depends_on
  target: K1797
  note: 下界の witness [1,2,6,12,14,17,19,31,38,40,48,50,60,61,63,64,69]（id = x + 8y）
- type: related
  target: K1808
  note: (8,9)=17=a+m は予想の5番目の等号セル。k=18 の予算可能行プロファイル7種はすべて予想違反（2t+u=9+R0 > a+R0）で、完全列挙ですべて否定された。陽性なら予想反証だった
- type: related
  target: K1805
  note: 偶数 a 連続ペア例外族 K_2D(a,a+1)=2a+1（(4,5)=9・(6,7)=13・(8,9)=17）の3例目。奇数 a の連続ペア (5,6)=10・(7,8)=14 は成長則 m+a−1 と一致するのと対照的（有限観測・一般則は主張しない）
artifacts:
- path: research/experiments/planar-k2d-8x9-exact-20261207/README.md
  role: proof
  note: 主張・手法・完全性の記録（k=18 完全列挙・758 設定）
- path: research/experiments/planar-k2d-8x9-exact-20261207/output/t89k18_status.txt
  role: data
  note: 実行ログ（758 設定・SKIP-done・rc=0・ALL DONE）
- path: research/experiments/planar-k2d-8x9-exact-20261207/scripts/pack_enum8.js
  role: proof
  note: 列挙器（出版済み・xv8 交叉検証済み・sha256 af2f89f9…）
- path: research/experiments/planar-k2d-8x9-exact-20261207/scripts/census_t89k18_coverage.py
  role: proof
  note: 設定リスト軌道完全性の独立機械検証（1428 カウントベクトル・未被覆0・カタログ反射閉包確認）
scope: >-
  平面格子 {0..7}×{0..8}（禁止=4相異点が同一円周上 or 同一直線上）の
  最大安全集合サイズの確定値。
---

## 主張

1. **K_2D(8,9) = 17**。
   - 下界: k=17 witness `[1,2,6,12,14,17,19,31,38,40,48,50,60,61,63,64,69]`
     （id = x + 8y・K1797・catalog-free Fraction 検査 C(17,4)=2380 組
     すべて非共円・非共線・violations 0）。
   - 上界: k=18（=3a−6・不足和6）の完全列挙がすべて陰性。
     758 設定（2E 16 + P1S1E 168 + 3P1E 156 + 3S 28 + 2P2S 234 + 4P1S 140 +
     6P 16）を per-config 完全探索で走査し、found:false 758/758。
     よって 18 点安全集合は存在しない。
2. 主張は K1808（a+m 上界予想）に依存しない。k=18 の予算可能行
   プロファイルは7種すべて 2t+u = 9+R0 > 8+R0（予想違反）で、
   陽性なら予想反証だった。陰性結果は無条件。
3. (8,9)=17=a+m は K1808 の5番目の等号セル
   （(4,5)=9・(6,7)=13・(7,7)=14・(7,9)=16 に続く）。

## 証明

下界: K1797 の witness 検査（Fraction・有限完全列挙による機械検証）。∎

上界: pack_enum8.js は不足和6（k=18）の行パッキングを7モードで完全生成し
（生成器は (8,11) k=19 の出版済み 384 設定と交叉検証一致・xv8 で per-config
完全性を確立）、各設定の探索は禁止4点組カタログ
（quads_8x9.json・20512 組・gen_catalog --verify PASS・0 unsound/0 missing/
0 extra）に対する枝刈り付き完全探索である。設定リストの軌道完全性は
独立 census（census_t89k18_coverage.py）で機械検証済み: k=18 の列カウント
ベクトル 1428 個すべてが758 設定の x 反射軌道で被覆（未被覆0・設定リストは
正準生成と完全一致）し、軌道議論の前提のカタログ x 反射閉包性も
20512 組・非閉包0で検証済み（census は2走 byte-identical）。758 設定すべてで
found:false（rc=0・SKIP-done ガード付き resume で環境リセット越しに完走）。
よって 18 点安全集合は存在しない。∎

- 第二ホスト再検証: 下界 witness を独立実装 (indep_verify_witness.py・Fractions による外接円・直線の明示的判定) で再検査し 2380 組 0違反・safe を確認。カタログ quads_8x9.json は独立実装による既出版監査 (audit_8x9.json・pass:true・sha256 da18397e… 一致) に依拠。

## 範囲と限界

- 主張は (8,9) の確定値のみ。偶数 a 連続ペア例外族の一般則
  （K_2D(a,a+1)=2a+1 for even a≥4）は有限観測としての言及にとどまり
  本項目では主張しない。
- 上界の健全性は pack_enum8 の完全性（xv8 交叉検証）とカタログ検証に依拠する
  （他の確定値と同一の信頼構造）。
- 標準 11×11 空盤の勝敗・closure class はすべて UNKNOWN のまま。
- check.py/build.py は本 sandbox で実行していない（repo 全体を取得していない・慣例開示）。
