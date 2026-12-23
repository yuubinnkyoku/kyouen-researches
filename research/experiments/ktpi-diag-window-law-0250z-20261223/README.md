# ktpi 対角クラスタ窓法則 0250z（高速レーン）

Session 0250z (2026-12-23T02:50Z 開始、0130z セッションの直接継続)。
K2856 の open item（n=2 最終 break j=497 が S⁺ 交点 0.1999998 より
早い点）を解決し、その過程で公刊スイープの対角族打ち切りが
n ≥ 3 の break 構造全体をアーティファクトにしていることを発見した。
K item: K2857。extends K2856 / K2855 / K2675。

## 結果

1. **対角クラスタ窓の厳密理論 [PROVED]**（notes/diag-window-law-proof.md、
   計算に依存しない初等 trig）: 対角点 (2rφ ≈ π/4 + mπ/2) を 45° 回転
   座標で見ると半径 √2N^k の円上の点で、α/(2φ) 位置は 4 つの coset
   κ + n/4 + σ_m(2m+1)u (u = s*/4) に一致する。鍵恒等式
   σ_m(2m+1)n/4 ≡ n/4 (mod 1) により相対位置は
   **{u, 1−3u, 5u, 1−7u}** と n・j・k 非依存、cyclic gaps は
   **(s*, 1−3s*, s*, s*)**。よって任意の 5 連続対角点の span は
   正確に 1 単位 (α で 2φ) で、
   W = 2N^k sin(π/4+|ᾱ|) sin(span·φ) が厳密
   （41 レコードで relW ~1e-16）。span-1 窓の ratio → √2/(8s*)。
2. **真の b_n = √2/8 (全 n) [PROVED + COMPUTED]**: 真の点集合では
   span-1 対角窓が全 n ≥ 1 で存在し、s* ∈ (√2/8, 1/4) で必ず勝者。
   真の break は n=1..6 で j = 266, 492, 718, 944, 1170, 1396
   （226n+40 系列）、全 6 つの bracket が √2/8 を含む。
   b_n = √2/8 + (√2/4)μφ + (√2/8)(8n²+1/12)φ² + O(φ³)。
   K2675 の一次交差理論 (b = √2/8) は n に依らず正しかった。
3. **公刊スイープの打ち切りアーティファクト発見 [PROVED/COMPUTED]**:
   公刊 ktpi_sweep の対角族は (2m+1)k//8 ± 3 だが、真の中心は
   c_m = (2m+1)ρ/4 = (2m+1)k/8 − (2m+1)s/4。coverage 指標は
   spread = 3s − F_2 − F_3 (F_m = frac((2m+1)k/8)) で:
   n=1 は常に covered、n=2 は j ≢ 0 (mod 4) のみ covered、
   n ≥ 3 (s ≥ 3) は never (spread ≥ 8)。公刊 slim 86 メンバー +
   hi 再現 5 メンバーで 0 mismatches。
4. **帰結**: 公刊の「n ≥ 3 break 勝者 = S⁺_n」「b_n → 1/5」
   (K2856) は打ち切り候補族の法則であって真の点集合の法則ではない。
   K2856 の条件付き証明の antecedent「終端競合は D_n vs S⁺_n のみ」は
   真の点集合では偽（対角窓が √2/8 < 1/5 で常に先に奪取）。
   verdict (NOFAIL) は全て無影響（候補追加は証明追加方向のみ）。
5. **n=2 break の解決 [PROVED/COMPUTED]**: j=497 の勝者は span-1
   対角窓（S⁺_2 は ratio 1.00358 > 1 で minTT にすら勝てない）。
   j=496 の D_2 再侵入は j ≡ 0 mod 4 で span-1 が欠けるアーティファクト
   （真の集合では j=496 は diag 勝ち ratio 0.90656）。j=497 の
   frac 0.199429 ≈ 1/5 は coverage 算術と j 速率の偶然一致。
   n=2 には S⁺ 勝ちの期間が存在しない（j ≡ 0 は D_2、j ≢ 0 は diag）。

## エピステミック状態

- 補題 D0〜D3（回転座標・coset 法則・span 法則・W 公式）: [PROVED]
  （初等 trig。検証: relW ~1e-16、wrap_err ~1e-12、span5dev = 0）
- 命題 D4（真の勝者法則と b_n = √2/8）: 交点構造は [PROVED]
  （候補列挙の完全性はスイープ枠組みの前提）、bracket は [COMPUTED] n=1..6
- 命題 D5（coverage 法則）: spread 法則は [PROVED]、
  n 分類は [COMPUTED]（86+5 メンバー 0 mismatches、
  break 領域に threshold 不確定区間 (5.68, 6.055) のメンバーなし）
- 系 D6（n=2 break）: [PROVED/COMPUTED]
- K2856 の b_n → 1/5: 打ち切り候補族については条件付き [PROVED] のまま
  （正しいが、真の点集合には適用されない）
- 全 j ≥ 41 の no-resumption は引き続き [CONJECTURE]
  （真中心スイープでも全メンバー NOFAIL・verdicts 不消費）
- 11×11 空盤 UNKNOWN 不変

## 再現

```sh
# true-center sweep（対角族を真の中心 (2m+1)rho/4 にした C=20 版）
python3 scripts/diag_sweep_dual.py 265 266 outputs/true-n1.jsonl true
python3 scripts/diag_sweep_dual.py 491 497 outputs/true-n2.jsonl true
python3 scripts/diag_sweep_dual.py 717 724 outputs/true-n3.jsonl true
python3 scripts/diag_sweep_dual.py 943 950 outputs/true-n4.jsonl true
python3 scripts/diag_sweep_dual.py 1169 1176 outputs/true-n5.jsonl true
python3 scripts/diag_sweep_dual.py 1395 1402 outputs/true-n6.jsonl true
# 公刊 (C=16, k//8 中心) の再現
python3 scripts/diag_sweep_dual.py 493 497 outputs/repro-hi-493-497.jsonl hi
# 検証ドライバ（A: 真の break と bracket、B: W 公式、C: coset/span 法則、
# D: coverage 法則、D2: 打ち切り窓の W 公式、D3: S⁺_2 ratio、
# E: 公刊 hi 再現、F: 公刊 break の S⁺_n 同定）
python3 scripts/diag_law_analysis.py outputs
# slim 化（生 jsonl は決定的に再現可能なので出版は slim のみ）
python3 scripts/slim_jsonl.py outputs/true-n1.jsonl
```

scripts/diag_sweep_dual.py は公刊 ktpi_sweep_hi.py（= ktpi_sweep.py +
桁上限 600000）の dual-mode 版: mode "hi" は C=16・対角族 (2m+1)k//8
（公刊再現）、mode "true" は C=20・対角族 round((2m+1)ρ/4)（真の中心）。
slim jsonl は sha256+桁数置換（公刊慣例）。j=601..1300 と plateau-n2/n6
の slim は公刊キット（ktpi-sweep-extension-2330z-20261222・
ktpi-plateau-law-0130z-20261223）のものを解析入力として参照
（repo 相対パス、PUBSLIM 環境変数で上書き可）。

## ファイル

- scripts/diag_sweep_dual.py — dual-mode 厳密スイープ（hi/true）
- scripts/diag_law_analysis.py — 検証ドライバ（A/B/C/D/D2/D3/E/F）
- scripts/slim_jsonl.py — slim 化
- outputs/true-n{1..6}-slim.jsonl — 真中心 sweep n=1..6 break 領域
  （j=265..266, 491..497, 717..724, 943..950, 1169..1176, 1395..1402）
- outputs/repro-hi-493-497-slim.jsonl — 公刊 (C=16) 再現
- outputs/det-true-{492,718}-slim.jsonl — 決定性検証（2 run byte-identical）
- outputs/true-n{1..6}.log — 実行ログ
- outputs/diag-law-verification.txt — 全検証出力
- notes/diag-window-law-proof.md — 証明メモ（補題 D0〜D4・命題 D5・系 D6）
- outputs/MANIFEST-sha256.txt — 全出力の sha256
