# fam20-criterion-1030z-20261218 — サイズ20族 (m = p²) の完全 failure 条件の解決

## 概要

K2616 で open と記録されていた「サイズ20族 (m = p², p ≡ 1 mod 4 素数) の
完全 failure 条件」を解決した。

**定理**: (a, b) を p² のピタゴラス対 (a = min leg, a² + b² = p²) とすると

**X が failure ⟺ p ≥ 4a ⟺ b² ≥ 15a² ⟺ t = b/a ≥ √15**

W(X) = min(2B, max(T,B), T+S) (B = 2ab, T = pb, S = b²−a²) の完全決定
(全実数 t > 1) を含む。K2616 の「単純な比の帯ではない」難例はすべて
(u,v) 比ではなく (a,b) 脚比の単一閾値で説明される。

## 経緯

0900z セッション (K2616) の引き継ぎ②「サイズ20族の完全 failure 条件」を着手。
前回の 16 候補窓リストが非 failure の W を取り逃すという Negative result を
受け、W の取り得る値を argmin クラス解析で完全列挙したところ、
W の argmin は St1 / F / St3 の3クラスのみで
**W(X) = min(2B, max(T,B), T+S)** の形に絞られた (fam20_analyze.js /
fam20_classes.js / fam20_union.js / fam20_criteria.js)。
残る課題は (1) この式が真の W (下界 = 完全性) であることの全称保証、
(2) failure ⟺ W ∈ 弦値の弦値分析、(3) witness 窓点数。

## 発見

1. **W(X) = μ(t) = min(2B, max(T,B), T+S) (全実数 t > 1)**:
   - 上界: 達成者 F = {(0,m),(±A,T),(±B,S)} (span 2B), St1, St3 の3部分集合
     (proof.md §1・厳密検証済み)。
   - 下界 (完全性): 15,504 部分集合 × 全実数 t > 1 に対し
     max(span_x, span_y) ≥ μ(t) を**厳密算術で認証**
     (fam20_exact_cert.py・Sturm 孤立 + 有理サンプル厳密符号判定・
     浮動小数点なし・proof.md §2)。不成立 0。
   - R1 (1,√3) では μ = min(B, T+S) の交点 t₁ (3次無理数) を避けるため、
     各部分集合が「R1 全体で B 達成 or T+S 達成」のどちらかを満たす
     (NEITHER = 0) ことを利用して定数 C での認証に帰着。
     R1 選言: both 15,468 / B-only 28 / T+S-only 8 / NEITHER 0
     (数値スクリーニング fam20_completeness_numeric.js と完全一致)。
2. **弦値分析 (手証明)**: μ = 2A ⟺ t = 2、μ = 2S ⟺ t = φ、
   μ = 2T は決してない、μ = 2B ⟺ t ≥ √15。浮動小数点スクリーン
   (fam20_independent.py Part4) も 2A は t=2 のみ・2S は φ のみ・
   2B は [√15, 60] で一致。
3. **B弦 witness 窓点数 ≥ 5 (t ≥ √15・手証明)**: (±B,S), (0,m), (±A,T) の
   5点が閉 L1 球 |x|+|y−S| ≤ B に入る (h(t) = t²+2t−1−s(1+t) の単調性)。
   63 出版 failure すべてで厳密整数検査 0 違反。
4. **主定理 (K2615 witness-window 定理経由)**: failure ⟺ t ≥ √15 ⟺ p ≥ 4a。
   ピタゴラス型 t = b/a は有理なので t = 2 (p² = 5a² 不可能) と
   φ (無理) は排除され、[√15, ∞) のみが残る。
5. **拡張検証 (JS)**: p ≤ 10⁶ (39,175 素数): 12,546 failure、
   基準との不一致 0。境界は鋭い: 最大非failure t = 3.872853 (p=95257) <
   √15 = 3.8729833 < 最小failure t = 3.873113 (p=158761)。

## 検証

- **厳密機械認証** (fam20_exact_cert.py, 18.0s, 決定性あり):
  達成者恒等式 18/18・支持不等式 12/12・15,504×4 ピース不成立 0・
  特殊点 3×15,504 不成立 0。出力 fam20-exact-cert.json。
- **Python 独立実装** (fam20_independent.py, 定義のみに基づく):
  (i) 出版 211 素数を C(20,5) 総当たりで W・D・failure・μ を直接計算:
  出版値 (fail flag・W・D) と 0 不一致、μ 式と 0 不一致、基準と 0 不一致。
  (ii) p ≤ 10⁶ 拡張から無作為 240 素数 (120 fail + 120 非) の総当たり:
  基準と 0 不一致。 (iii) 63 failure の B弦窓点数の厳密整数検査: 0 違反。
  (iv) 弦値スクリーン (上記)。
- **JS 側** (fam20_criterion_verify.js): 211 出版 + 695 素数の
  C(20,5) 総当たりと候補窓 W/D の 0 ミスマッチ、p ≤ 10⁶ 拡張
  (fam20-extend-1000000.json)。
- own-bug 3 件を開発中に発見・修正 (認証器の代数的境界スキップ漏れ
  (√15 が L の根のときピース外セルを誤認証)、2B−2 の Expr 係数の誤配置、
  span の y 座標選択バグ)。最終実行は修正後のもので、開発中の誤結果は
  出版値に影響しない (最終出力のみ収録)。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  (repo checkout なし・慣例開示)。ユーザーPC 到達不可 (scheduled task)。

## 内容物

- proof.md — 主定理の手証明 (達成者・完全性認証方法論・弦値分析・窓点数・帰着)
- scripts/fam20_exact_cert.py — 厳密認証器 (Sturm + 厳密符号判定)
- scripts/fam20_independent.py — Python 独立検証 (定義のみの総当たり)
- scripts/fam20_completeness_numeric.js — 数値スクリーニング (R1 選言の発見)
- scripts/fam20_criterion_verify.js — 候補窓 W/D 検証 + p ≤ 10⁶ 拡張
- scripts/fam20_analyze.js, fam20_classes.js, fam20_union.js, fam20_criteria.js —
  argmin クラス解析 (W 式の導出過程)
- outputs/fam20-exact-cert.json — 認証結果
- outputs/fam20-extend-1000000.json — p ≤ 10⁶ 拡張 (12,546 failure)
- outputs/fam20-pmax3000.json — 0900z kit の出版データのバイトコピー
  (sha256 388fe79f… が 0900z MANIFEST と一致することを確認済み)
- MANIFEST-sha256

## 残課題・次課題

1. スケーリング観測 (m = rest·p² が failure ⟺ p² が failure) の rest·p² 側の
   証明。本定理で p² 側は完全に決まった。rest 側は類の点数が増える
   (60点等) ので完全性認証の直接拡張は重い。W ≤ rest·μ (rest·p² が
   p² をスケールコピーとして含むことから) は容易で、下界が問題。
2. 境界の数論: t = b/a ≥ √15 を満たすピタゴラス対の分布
   (Gaussian angle の equidistribution から両方無限)。
3. K2616 の ε=1 予想と本定理の関係: サイズ20族では witness 窓が常に
   上軸点 (0,m) を含み (§4)、ε=1 予想のサイズ20インスタンスは
   本定理で裏付けられた。
