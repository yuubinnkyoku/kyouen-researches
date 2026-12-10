# three-row-q4-template-equation-20261210

3×m・q=4 行フルモデル（K1671 規約）のテンプレート集合の整数論的
特徴付け（K2070）の再現キット。

## 主張

1. テンプレート span k ⟺ 非縮退整数解 (k,a,b) of
   b²−kb+2a(k−a)+2 = 0（⟺ k²+w²+8 = 2u² ⟺ x²+y²+4 = u²）。
2. 解集合は無限（k≤20000 で 4949 解）→ C(m) = Θ(m²)。
3. per-U 構造: テンプレート U は 12 原子 + 3 弦、per-U (196,162,36,1)。
4. T(2,1,2) = 20·C(m)。(2,1,2) span 集合 ≡ テンプレート span 集合。
5. 普遍 γ 表（per-(profile,span) 係数・m 独立）とクラスリストの
   入れ子性。m=54 クラスリストで m=31..54 を再構成。
6. 211 原子の閉形式（Pell 型・行高さ 0,1,2）。
7. 出版 comp3 = Σ_S n_m(S)³（弦三重項の厳密閉形式）。
8. **曲面統一**: (1,2,2)/(2,2,1) クラスも同一曲面
   K²+W² = 2u²−8 の解から生成（E-方程式
   x²+q²−S(x+q)+2p(S−p)+2 = 0 ⟺ 曲面・span = (M⁺+M⁻)/2・
   per-U (4,6) 強制）。T(1,2,2) = 10·Σ_s n(s)(m−s)（m=31..76
   全点一致）。
9. **f′ 族の完全特徴付け（K2071）**: 非テンプレート (2,2,2)
   クラス = Type M（Σ₁・符号付き集合・行 0=行 2 同一対・
   1 クラス/解）+ Type O（Σ₃: D²−u²−8d² = 8・g = (4d−D−u)/2
   強制・2 鏡映/解）+ span 2 特殊 2 クラス。
   f′(m) = Σ_M n(s)(m−s) + Σ_O 2n(s)(m−s)（m=31..76 全点一致・
   f′/m² → 約 1.2）。全クラス族が Σ₁・Σ₃ で完全統一。
10. **解密度の解析的定数（K2073）**: D(X) = #{(x,y,u): 1≤y<x,
    x+y≤X, x²+y²+4=u²} に対し予想 D(X)/X →
    **c = 5·asinh(1)/(4√2π) ≈ 0.2479734**。導出: d-スワップ
    全単射（厳密）+ 窓積分 J′ = asinh(1)/(2√2)（厳密）+
    Euler 積留数 C_odd = 1/π・C_all = 3/(2π)
    （F_odd(s) = ζ(s)L(s,χ₄)ζ(2s)^{−1}(1+2^{−s})^{−1}・厳密）。
    H(10⁷)/X = 0.247974 が c と 10⁻⁶ 一致。帰結:
    C(m) ~ c·m²・T(2,1,2) ~ 20c·m² = 4.95947m²。

## ファイル

- `scripts/profile_counter.js` — per-U 構造カウンター（VAL/DUMP 付）。
  m=4..30 で出版 perProfile と全一致（`VAL=1`）。`DUMP=1` で
  `output/classes_<m>.json` に per-クラス計数を書く。
- `scripts/comp2_direct.js` — 構造定理 D に基づく独立 comp2 計数器。
- `scripts/class_analysis.js` — クラスダンプの span 別集計。
- `scripts/coef_extract.js` — per-(profile,span) γ 係数の抽出と
  m 独立性検証（m=30/50/54）。
- `scripts/gamma_reconstruct.js` — γ 表からの m=31..54 再構成検証。
- `scripts/atom_arithmetic.js` — 211 閉形式の det4=0 との全数一致
  検証（81846 ケース）と Pell 構造のデモ。
- `scripts/template_equation2.js` — 方程式の求解（k≤20000）・
  テンプレート span ≤53 との照合・per-U (196,162,36,1) 直接検証
  （k≤200）・密度トレンド・C(m) 予測。
- `scripts/reform_check.js` — x²+y²+4 = u² 同値形の全単射検証。
- `scripts/check_comp3_m4.js` — m=4 の弦三重項の総当たり（12 = 出版値）。
- `scripts/comp3_closed.js` — comp3 = Σ_S n_m(S)³ の m=4..30 検証。
- `scripts/surface_unify.js` — 曲面統一の検証（(1,2,2) クラス表
  span≤53 ダンプ一致・T(1,2,2) = 10Σn(s)(m−s) の m=31..72 照合・
  T212=20C・T122 予測 m=72..100・span 表 ≤99）。
- `scripts/growth_analysis.js` — N(X) ~ 1.05X と T(1,2,2)/m² → 5.2
  の成長則分析（X ≤ 5000・m ≤ 800）。
- `scripts/fprime_surface.js` — f′ 族 130 クラスの型分解検証
  （Type M/O の曲面方程式・per-U 計数）。
- `scripts/fprime_enumerate2.js` — Type M/O の曲面列挙と
  クラス表照合・f′(m) 予測の fp 全点照合。
- `scripts/density_analysis.js` — D(X) の d-スワップ厳密計数
  （O(X log X)）と啓発和 H(X)・解析的定数 c の出力（K2073）。
  D(20000) = 4949 は出版ファイルと byte-exact。
- `scripts/verify_q4_delta3_fast.js` — repo 出版版（verbatim・重い
  δ₃ 検証器・m=31..35 実行用）。
- `scripts/valdata.json` — m=4..30 出版 perProfile 抽出データ。
- `output/counter_31_60.log` — 構造カウンター m=31..54（JSONL・
  タイムアウトで m=54 まで・identities 付き）。
- `output/counter_55_100.log` — 構造カウンター m=55..100（JSONL・
  出版時点で実行中の部分を含む）。
- `output/density_analysis.log` — D(X)・H(X) の X=10³..10⁷ ラダー
  実行ログ（K2073・H/X → c = 0.2479734 の収束記録）。
- `output/classes_30.json`, `classes_50.json`, `classes_54.json`,
  `classes_76.json` — per-クラス計数ダンプ（γ 表・再構成の根拠。
  classes_76.json は span 54..75 の曲面予測の直接検証に使用）。
- `output/heavy_31_35.log` — 重い δ₃ 検証器の実行ログ（出版時点で m=31 計算中・空のため同梱せず）。

## 再現手順

```sh
node scripts/profile_counter.js            # MMIN=4 MMAX=30 VAL=1 で出版値検証
MMIN=31 MMAX=54 node scripts/profile_counter.js       # 拡張
MMIN=55 MMAX=100 node scripts/profile_counter.js      # 予測照合
MMIN=54 MMAX=54 DUMP=1 node scripts/profile_counter.js # クラスダンプ
node scripts/coef_extract.js               # γ 表の m 独立性
node scripts/gamma_reconstruct.js          # m=31..54 再構成 ALL PASS
node scripts/template_equation2.js         # 方程式・密度・C(m) 予測
node scripts/atom_arithmetic.js            # 211 閉形式 81846 ケース
node scripts/comp3_closed.js               # comp3 閉形式 m=4..30
node scripts/reform_check.js               # x^2+y^2+4=u^2 全単射
node scripts/surface_unify.js               # 曲面統一（クラス表+T122）
node scripts/growth_analysis.js            # N(X)・T122/m^2 成長則
node scripts/fprime_surface.js            # f′ 族の型分解（130 クラス）
node scripts/fprime_enumerate2.js       # f′(m) 予測と fp 全点照合
XS=1000,20000,100000,1000000,10000000 node scripts/density_analysis.js # 密度定数（K2073）
MMIN=31 MMAX=35 node scripts/verify_q4_delta3_fast.js # 重い δ₃（数時間）
```

## エピステミック状態

- 構造カウンター: m=4..30 で出版 perProfile と全一致（ALL PASS）、
  m=31..72 は方程式予測（C(m)・T(1,2,2)）と全点一致。
- 方程式 ⟺ テンプレート: k≤53 ダンプ一致、k≤200 per-U 直接検証、
  C(m) 予測 m=55..68 一致。k>200 は予測。
- 曲面統一: (1,2,2) クラス表 span≤53 ダンプ一致・T(1,2,2) は
  m=31..72 全点一致。m=73..100 は予測。
- γ 表: m=30/50/54 検証済み。span>53 は未観測。
- 解密度（K2073）: D(X)/X → c = 5·asinh(1)/(4√2π) ≈ 0.2479734 は
  予想+強い数値検証（H(10⁷)/X = 0.247974・D(10⁷)/X = 0.247951。
  全単射・Euler 積留数・窓積分は厳密）。C(m) ~ cm²・
  T(2,1,2) ~ 4.95947m² はこの予想の帰結。旧経験則 0.2475・4.95
  は中間スケールの値。N(X) ~ 1.05X・T122/m² → 5.2 は引き続き
  経験則（未解決）。
