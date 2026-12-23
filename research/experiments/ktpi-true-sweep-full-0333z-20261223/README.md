# ktpi true-center full-range sweep 0333z（高速レーン）

Session 0333z (2026-12-23T03:31Z 開始)。K2857 次回レジューム項目 (1) の実行:
公刊 hi スイープ (C=16, 対角族 (2m+1)k//8 ± 3 打ち切り) がカバーしていた全範囲
j=41..1300 を、K2857 が特定した真の候補集合 (C=20, 対角族
round((2m+1)ρ/4) ± 3, ρ = k/2 − s) で全域再掃きした。
スイープ本体は 0250z キットの scripts/diag_sweep_dual.py mode "true"
（不改変・sha256 94a0837e…で 0250z キット本文と同一）。

## 結果

1. **全 1260 メンバー NOFAIL、FAIL-cand 0** [COMPUTED]。
   K2857 が発見した打ち切りアーティファクト（公刊対角族は真の中心から
   (2m+1)s/4 − F_m ずれ、n ≥ 3 で span-1 対角窓を候補から丸ごと漏らす）
   の後、公刊の「厳密スイープ j ≤ 1300 全 NOFAIL」記録の証拠基盤が
   欠陥候補集合に載っていた。本キットは同じ範囲を真の候補集合で再確立:
   **verdict は全 1260 メンバーで公刊 hi と同一（diff 0）、
   tt_pair も全メンバーで同一（C=20 への軸族拡張は j ≤ 1300 では
   minTT を変えない）**。no-resumption [CONJECTURE] の厳密支持範囲
   「sweep j ≤ 1300」は真の候補集合の下で再成立した。
2. **勝者窓の全域構造マップ [COMPUTED]**。真の候補集合での勝者は
   shadow 窓 746 / diag 窓 514（diag 勝ちは全て span-1 で、
   影スイープ（上側弧全体）と diag スイープの両方が同じ窓を見つける
   「diag-shared」— Wdiag == Wshadow かつ同一 rung 集。
   diag-strict 勝ちは 0: 対角窓は必ず上側弧の部分窓として影スイープ
   からも見える）。span-1 diag 勝ちの連続 run は 24 本:
   (41,66), (81,97), (129,146), (160,186) | (266,292), (306,323),
   (355,372), (386,412) | (492,518), (532,549), (581,597), (612,637) |
   (718,744), (758,775), (807,823), (838,863) | (944,970), (984,1001),
   (1033,1049), (1064,1089) | (1170,1195), (1210,1227), (1259,1275),
   (1290,1300)。各プラトーサイクル (n) につき 4 本の hump 帯
   （s* ≈ (b_n, 0.32), (0.36, 1/2-dip), (1/2-dip, 0.64), (0.68, 0.82)）
   で対角窓が勝ち、1/3・1/2・2/3 dip とプラトーでは shadow 窓が勝つ。
   **各サイクルの最初の diag 勝ちは j = 266, 492, 718, 944, 1170
   = 226n+40 系列 (n=1..5) を全域で再確認**。
3. **b_n(true) bracket の全域再導出 [COMPUTED]**。
   b_1 ∈ (0.172532, 0.176958], b_2 ∈ (0.172872, 0.177298],
   b_3 ∈ (0.173131, 0.177557], b_4 ∈ (0.173368, 0.177793],
   b_5 ∈ (0.173594, 0.178020] — 全て √2/8 = 0.1767767 を含む
   （0250z の break 領域スイープの bracket と完全一致）。
   bracket の両端は n とともに単調増加（K2857 命題 D4 の
   b_n = √2/8 + (√2/4)μφ + (√2/8)(8n²+1/12)φ² + O(φ³) の
   n² 項と整合）。
4. **D-winner 検査 [COMPUTED]**。勝者窓（shadow 1260 / diag 780 勝ち
   メンバー）の D ≤ W は 0 件（公刊「no window is a D-winner」状態と
   同一）。参考: 勝者窓の D < minTT は 294 メンバーで観測
   （verdict 規準 fail_conj = (Xw == minTT) は W ベースで不変・
   D < minTT は証明書規準には関与しない観測値）。
5. **hi vs true 差分 [COMPUTED]**。verdict diff 0・tt_pair diff 0。
   真候補集合が最良 W を厳密に改善するメンバーは 375
   （最大改善因子 1.131 at j=1175 — n=4 break 領域で公刊 S⁺_4 が
   真 span-1 窓より 13% 劣る）。勝者種の切り替わりは 303 メンバー
   （全て hi=shadow → true=diag-shared の一方向）: n=2 break 領域の
   j ≡ 0 (mod 4)（公刊は span-1 を欠損）と n ≥ 2 の hump 帯
   （公刊打ち切り族は hump でも span-1 を取りこぼす）。
   （coverage 法則 (K2857 命題 D5) の hump 帯への拡張は addendum §8 で
   検証した: 必要条件方向は全域で成立するが、逆方向は s* > 1/3 の
   hump 帯で拡張しない。）
6. **W 公式の全域検証 [COMPUTED]**。514 個の diag 勝ち窓すべてで
   W = 2N^k sin(π/4+|ᾱ|)sin(span·φ) が relW ≤ 1.777e-15（float 精度・
   0250z の 41 レコード検証の 12.5 倍に拡大）。プラトー体制
   (s* < 0.25, minTT = 2m·sin(4s*φ)) の span-1 勝ち窓 101 個では
   exact 形 ratio = sin(π/4+|ᾱ|)sin(φ)/sin(4s*φ) が rel ≤ 9.5e-12、
   一次形 √2/(8s*) は rel ≤ 1.05e-3 (j=44, φ 最大)・中央値 6.7e-6。
7. **決定性 [COMPUTED]**。j=41, 452, 1170 の 2 回実行が非時間フィール
   ドで byte-identical（チャンクレコードとも一致）。
8. **Addendum (coverage 法則の全域クロス集計) [COMPUTED]**。
   scripts/coverage_full_check.py が K2857 命題 D5 の spread 判定
   （span-1 生存 ⟺ spread = 3s − F₂ − F₃ ≤ threshold ∈ (5.68, 6.055)、
   F_m = frac((2m+1)k/8)）を break 領域から全 1260 メンバーへ拡張した:
   - **必要条件方向（hi が span-1 勝者窓を取りこぼす ⟹ spread > 6.055）
     は全域で成立**（hi-missed 303 メンバーすべて、min spread 6.5319）。
   - **逆方向（span-1 生存 ⟹ spread ≤ threshold) は hump 帯
     （s* ≈ 0.36–0.43）で拡張しない**: 13 メンバー（j=533..549 帯）で
     打ち切り族が「coset 標準構成 (s*, 1−3s*, s*, s*) でない span-1 窓」
     を spread 6.076–6.289 で含み、それが hi の勝者窓になる
     （例: j=539 hi 窓 rungs=[1481,1482,4445,7408,10372] vs true 窓
     [1482,4445,7408,10371,10372]、両方 span-1）。
   - 原因: s* > 1/3 では coset gap 構成 (s*, 1−3s*, s*, s*) の 1−3s* が
     負に退化し、D5 の標準構成前提が崩れる。D5 自体（break 領域
     s* ∈ (0.15, 0.26) で命題化・検証済み）は無影響。

## エピステミック状態

- 真候補集合での verdict census・hi 対照・勝者構造マップ・bracket:
  [COMPUTED]（本キット・1260 メンバー完全）
- 補題 D0〜D3・命題 D4/D5 (K2857): [PROVED] のまま（本キットは
  証明の追加ではなく検証範囲の拡大）
- 全 j ≥ 41 の no-resumption: 引き続き [CONJECTURE]
  （厳密スイープ j ≤ 1300 が真の候補集合の下で再成立・
  無条件証明書は j ≤ 266 + 構造 6 点のまま）
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費

## 再現

```sh
# true-center full sweep (resume-safe, ~30 min total)
python3 scripts/diag_sweep_dual.py 41 500 outputs/true-041-500.jsonl true
# ... chunks 501-680, 681-820, 821-930, 931-1020, 1021-1100,
#     1101-1170, 1171-1230, 1231-1300
for c in 041-500 501-680 681-820 821-930 931-1020 1021-1100 \
         1101-1170 1171-1230 1231-1300; do
  python3 scripts/slim_jsonl.py outputs/true-$c.jsonl outputs/true-$c-slim.jsonl
done
# determinism (2 runs each, byte-identical non-time fields)
python3 scripts/diag_sweep_dual.py 41 41 outputs/det-a.jsonl true
python3 scripts/diag_sweep_dual.py 41 41 outputs/det-b.jsonl true
# analysis (A verdict / B D-winner / C winner census + brackets /
# D hi-vs-true / E W formula + ratio law)
python3 scripts/true_full_analysis.py
```

公刊 hi slim (対照入力): ktpi-shadow-1600z-20261219/outputs/sweep-41-600-slim.jsonl
+ ktpi-sweep-extension-2330z-20261222/outputs/sweep-{601-780,781-950,
951-1130,1131-1300}-slim.jsonl（pub/ に置いて読む）。

## ファイル

- scripts/diag_sweep_dual.py — 0250z キットと同一（sha256 94a0837e…）
- scripts/slim_jsonl.py — 0250z キットと同一（sha256 58c70687…）
- scripts/true_full_analysis.py — 本キットの検証ドライバ（A〜E）
- outputs/true-{041-500,…,1231-1300}-slim.jsonl — 9 チャンク 1260 レコード
- outputs/det-true-full-slim.jsonl — 決定性検証 6 レコード
- outputs/true-full-analysis.txt — 全検証出力
- scripts/coverage_full_check.py — addendum: D5 spread 判定の全域クロス集計
- outputs/coverage-full-check.txt — addendum 検証出力（クラス別 spread 統計・例外 13 メンバー全列挙）
- outputs/MANIFEST-sha256.txt — slim/det/analysis/scripts の sha256
