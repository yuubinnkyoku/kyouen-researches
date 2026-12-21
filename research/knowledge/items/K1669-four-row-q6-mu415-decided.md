---
id: K1669
title: "4×m・q=6 の μ(4,15)=19 が確定（2不足行探索: Σ=18 は行構造 (4,5,5,4) に限られ、外側行2本同時固定の全ペア 1,863,225 組完全走査で witness 0・unknown 0）。(4,5,5,4) 型 Σ=18 極大の m=10..16 存在表: m=10 のみ存在（18石 witness・独立幾何検証 PASS）、m=11..16 なし（m=16 は μ=20 との負対照）"
kind: proposition
date: 2026-12-04
experiment: research/experiments/four-row-q6-mu415-two-deficient-20261204/
topics: [rectangles, maximal-safe, variants]
aliases: [mu(4,15), 2不足行探索, two-deficient-row search, (4,5,5,4) 存在表, 4554存在表]
relations:
- type: extends
  target: K1662
  note: "K1662 の μ(4,15) ∈ {18,19} を 19 に決定（下界18=既刊 per-A 排除・上界19=既刊 witness・新規は Σ=18 の完全排除）。K1662 の表と範囲は本項で更新"
- type: depends_on
  target: K1662
  note: "Σ=18 ⟹ 行 (4,5,5,4) の帰着は K1662 第2実験の m=15 per-A 完全排除（内側行常に満杯・外側行 ≥4・全 unknown=0）による。本項はこれを再証明せず引用"
- type: related
  target: K0302
  note: "m=16 全ペア走査で (4,5,5,4) witness 0 は K0302 の μ(4,16)=20（M_{4,6}=16）と整合する負の対照"
- type: related
  target: K1654
  note: "3行版 μ(3,m) と対比して、4行版では境界帯 m=15 の μ が行構造決定打で閉じた。m=10..14 は (4,5,5,4) 型の排除のみで境界不変（他行構造未排除）"
artifacts:
- path: research/experiments/four-row-q6-mu415-two-deficient-20261204/README.md
  role: proof
  note: "2不足行探索の定式化（安全性 f+a12≤5・ブロック a12=5−f・quick check・内側探索）・検証スタック・再現コマンド"
- path: research/experiments/four-row-q6-mu415-two-deficient-20261204/scripts/mu415_twotarget.js
  role: verifier
  note: "2不足行探索器（円生成は既刊 q48_q6_exclusion.js から verbatim・calib/control/search モード）"
- path: research/experiments/four-row-q6-mu415-two-deficient-20261204/scripts/verify_quickcheck.py
  role: verifier
  note: "Stage 1 独立検証: 三点組→Fraction 円の全然別手法カタログ（162円一致）で全ペア quick check を再計算し searched 集合が完全一致"
- path: research/experiments/four-row-q6-mu415-two-deficient-20261204/scripts/verify_search_sample.py
  role: verifier
  note: "Stage 2 独立検証: 独立内側探索（frozenset 状態・itertools 選択肢）が searched ペア全件を再探索し全て eliminated"
- path: research/experiments/four-row-q6-mu415-two-deficient-20261204/scripts/verify_mu415.py
  role: verifier
  note: "幾何検証器（Fraction 厳密・カタログ不使用）: m=10 witness と公表 m=15 witness が PASS"
- path: research/experiments/four-row-q6-mu415-two-deficient-20261204/output/m15_result.json
  role: data
  note: "m=15 全走査: pairs 1,863,225・quickfail 1,734,743・searched=eliminated 128,482・unknown 0・witnesses 0・max nodes 16"
- path: research/experiments/four-row-q6-mu415-two-deficient-20261204/output/m10_result.json
  role: data
  note: "m=10: 188 ペア目で (4,5,5,4) 18石 witness 発見（rows [0,1,2,3],[3,5,6,7,8],[0,3,5,6,8],[3,5,6,9]）"
- path: research/experiments/four-row-q6-mu415-two-deficient-20261204/output/m11_result.json
  role: data
  note: "m=11: 108,900 ペア・witness 0・unknown 0"
- path: research/experiments/four-row-q6-mu415-two-deficient-20261204/output/m12_result.json
  role: data
  note: "m=12: 245,025 ペア・witness 0・unknown 0"
- path: research/experiments/four-row-q6-mu415-two-deficient-20261204/output/m13_result.json
  role: data
  note: "m=13: 511,225 ペア・witness 0・unknown 0"
- path: research/experiments/four-row-q6-mu415-two-deficient-20261204/output/m14_result.json
  role: data
  note: "m=14: 1,002,001 ペア・witness 0・unknown 0（Σ=18 のうち (4,5,5,4) 型が消えた）"
- path: research/experiments/four-row-q6-mu415-two-deficient-20261204/output/m16_result.json
  role: data
  note: "m=16 負対照: 3,312,400 ペア・witness 0・unknown 0（μ(4,16)=20 と整合）"
- path: research/experiments/four-row-q6-mu415-two-deficient-20261204/output/control_m15_published_witness.json
  role: verifier
  note: "正の対照: 公表 witness の行0,3 固定で内側探索が19ノードで公表配置自身を再発見"
- path: research/experiments/four-row-q6-mu415-two-deficient-20261204/output/calib_census.json
  role: verifier
  note: "円カタログ較正 m=6..16: 17,24,35,46,61,76,95,114,137,162,191 全一致"
- path: research/experiments/four-row-q6-mu415-two-deficient-20261204/output/quickcheck_verify_m15.log
  role: verifier
  note: "Stage 1 独立検証 m=15: searched 128,482/128,482 完全一致（m=11..14 も同様）"
- path: research/experiments/four-row-q6-mu415-two-deficient-20261204/output/search_sample_verify_m15.log
  role: verifier
  note: "Stage 2 独立検証 m=15: searched 全件 128,482 eliminated・unknown 0（m=11..14 も全件 PASS）"
- path: research/experiments/four-row-q6-mu415-two-deficient-20261204/output/verify_m10_witness.log
  role: verifier
  note: "m=10 18石 witness の幾何検証 PASS（6点共円なし・全22空セルブロック）"
- path: research/experiments/four-row-q6-mu415-two-deficient-20261204/output/checksums.txt
  role: data
  note: "searched ペア CSV（非同梱・決定的再生成可）の sha256"
status: computed
---

# μ(4,15)=19（2不足行探索）と (4,5,5,4) 型 Σ=18 極大の存在表

## 主張

1. **μ(4,15) = 19**（4×15・q=6・極大安全配置の最小サイズ）。
   Σ=18 の極大は行 (4,5,5,4) に限る（既刊 per-A 排除による帰着）ので、
   外側行 (y=0,3) の石集合 A0, A3（各4石）を固定して行1,2 を探索する
   **2不足行探索**で全ケースを尽くせる:
   - 全 (A0, A3) ペア 1,863,225（C(15,4)²）を走査。
   - quick check（各空セルに f[c]+cnt12[c] ≥ 5 の円が存在しなければ即死）で
     1,734,743 ペアが排除。
   - 残り 128,482 ペアを分枝探索（需要=行0,3の空22セル・選択肢=(円, 部分
     集合)・行容量・円容量枝刈り・失敗メモ化・充足後の 5+5 充填）で全て排除。
     unknown 0・witness 0・最大16ノード/ペア・計16秒。
   よって Σ=18 極大は存在せず、既刊の 18 ≤ μ ≤ 19 から **μ(4,15) = 19**。
2. **(4,5,5,4) 型 Σ=18 極大の存在表（m=10..16）**: m=10 のみ存在。
   - m=10: rows [0,1,2,3],[3,5,6,7,8],[0,3,5,6,8],[3,5,6,9]（18石）。
     独立幾何検証器 PASS。μ(4,10) ≤ 16 は不変（極大は複数サイズに存在し得る）。
   - m=11..16: witness 0・unknown 0（各盤幅で全ペア走査）。

## 定式化（A0, A3 固定の下で）

- カタログ: 4×m の ≥6 点円（m=15 で162個）。6点共線は水平行のみ
  （非水平直線は4行を各 ≤1 回、垂直は4点）。
- 安全性: 各円 c で f[c] + a12[c] ≤ 5（f = A0∪A3 の c 上石数 ≤ 4）。
- ブロック: 行1,2 は満杯なので自力行は自動ブロック（6石目=6共線）。
  行0,3 の空セル x は円 c ∋ x で f[c]+a12[c] = 5 を要し、安全性から
  a12[c] = 5−f[c] がちょうど成立する円のみがブロック円。
- quick check: x に f[c]+cnt12[c] ≥ 5 なる円が1つもなければ (A0,A3) は即排除。

## 検証スタック

1. 円カタログ較正 m=6..16（既知 census と完全一致）。
2. 正の対照: 公表 m=15 witness の行0,3 固定で内側探索が公表配置自身を再発見。
   （この対照で「行3が満杯なら行3の空セルは需要でない」需要定義の誤りを発見修正。）
3. 負の対照: m=16 全走査 witness 0（既刊 μ(4,16)=20 と整合）。
4. Stage 1 独立検証（Python・三点組円カタログ）: searched ペア集合が
   m=11..15 の全盤幅で Node 側と完全一致。
5. Stage 2 独立検証（Python・独立内側探索）: searched ペア全件を再探索し
   m=11..15 で全て eliminated・unknown 0。
6. 幾何検証器（Fraction・カタログ不使用）: m=10 witness・公表 m=15 witness PASS。
   ※ 検証器の on_circle 行列式展開バグ（誤 Laplace 展開）を実装中に発見・修正。
7. 決定性: 反復順序固定・m=15 再実行で searched CSV の sha256 同一。

## 範囲と限界

- μ(4,15)=19 は既刊 per-A 排除（m=15・unknown=0）に条件付き。
- m=11..14 の「(4,5,5,4) なし」は行構造が (4,5,5,4) の場合のみ。
  Σ=18 の他行構造（例: m=14 での (4,4,5,5)）や Σ=16,17 は未排除で、
  μ(4,10..14) の境界は本項では変わらない。
- m=10 は最初の witness で停止（個数未集計）。
- 11×11 への直接の構造補題なし（固定幅4行の μ が主価値）。
