---
id: K3062
title: "**W(E6) 置換スキームの zeta 関数: 27 直線・72 sixer・45 三重接平面**: W(E6) 51840 元の作用から全 25 類の完全な cycle type (27/72/45) を計算; 有限スキームの zeta Z_{S,C}(T)=∏_m(1−T^m)^{−c_m}=(−1)^{#orbits}∏_dΦ_d(T)^{−e_d} (標準 Φ1=T−1; e_d=Σ_{m:d|m}c_m)。**72-sixer zeta は 25 類を完全に分離 (25 種)**、45-tritangent zeta は 24 種 (C18/C19 のみ衝突 [4¹⁰,2,1³])、27-line zeta は 20 種 (4 衝突: [C10,C12,C23],[C11,C9],[C17,C3],[C19,C5])。27-line の 4 衝突は 72 でも 45 でも分離; 任意の 2 スキームで 25 種。固定数は保存値 (K3026/K2946) と一致。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "zeta functions of the 27-line, 72-sixer and 45-tritangent W(E6)-sets for all 25 Frobenius classes"
- "the 72-sixer cycle type (or zeta function) separates all 25 W(E6) classes; 27-line has only 20 types, 45-tritangent 24 types"
- "27-line zeta collisions: C10/C12/C23, C11/C9, C17/C3, C19/C5; 45-tritangent collision: C18/C19"
- "Z_{S,C}(T)=prod_m (1-T^m)^(-c_m), #S(F_{q^n})=sum_{m|n} m c_m"
relations:
- type: extends
  target: K3054
  note: "立方曲面本体の zeta 関数 (L_C, 25 類) に、27 直線・72 sixer・45 三重接平面の有限スキーム zeta を追加"
- type: extends
  target: K3025
  note: "27-line zeta の fixed point は π=1+χ6+χ20 (K3025) と一致; 27-line cycle type は 20 種で 25 類を分離しない"
- type: extends
  target: K3026
  note: "72-sixer fixed counts は K3026 の sixers_fixed と一致; 72-sixer cycle type は 25 類を完全に分離"
- type: related
  target: K3015
  note: "27-line zeta から直線数 L_d=Σ_{ℓ|d}ℓ c_ℓ が再現される (gcd 型公式と整合)"
- type: related
  target: K3063
  note: "置換キャラクタ分解 π27/π72/π45 と有理点数拡張公式 (K3063)"
- type: related
  target: K3055
  note: "36 F2 形の zeta 型 (18) と scheme zeta 型の関係: 72-sixer でも 18 型 (Frobenius 類ごと)"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/scheme_zeta_functions.py
  role: solver
  note: "W(E6) 51840 元を列挙し 27/72/45 の完全 cycle type を集計; zeta 式・分離能・固定数検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/scheme_zeta_functions.json
  role: data
  note: "rows 25 (cycle_type_27/72/45, orbit_counts, zeta_**, cyclotomic_exponents_**, n_orbits_*, fixed_*), character_decompositions, distinct_zeta_types, collisions, refinement_of_27_collisions, checks 12 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/scheme_zeta_functions.log
  role: log
  note: "実行ログ: distinct 27:20 72:25 45:24 combined:25; collisions; ext checks 132 classes*n, 0 mismatches"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "SCHZETA/* 4 ゲート (全 807 ゲート 0 失敗)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/scheme_independent_ds.py
  role: verifier
  note: "opencode deepseek-v4.1-flash-free の独立再計算 script (sixer/tritangent 集合・作用・cycle type・zeta を独自実装)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/scheme_independent_ds.json
  role: verifier
  note: "独立再計算の JSON; 参考 JSON との 489 field 比較で 0 discrepancy"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/opencode_scheme_ds_answer.md
  role: verifier
  note: "deepseek 独立検証レポート: 全主張 confirmed; 396 (class,n,scheme) checks 0 mismatch; 全 25 類・分解・衝突・分離能一致"
- path: research/experiments/w3q-sixer-stabilizer-20261218/opencode_brief_scheme_ds_20261224.md
  role: source
  note: "独立検証 brief"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/opencode_scheme_muse_answer.md
  role: verifier
  note: "opencode muse-ember-1.1-free の文献・理論・批判レビュー 619 行 (符号誤り指摘・ATLAS/Schläfli/Manivel 文献照合・present 制限 table)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/opencode_brief_scheme_muse_20261224.md
  role: source
  note: "muse レビュー brief"
- path: research/experiments/w3q-sixer-stabilizer-20261218/scheme_compare_ds.py
  role: verifier
  note: "deepseek 独立 JSON と参考 JSON の 489 field 比較 script"
---

## 設定

X/F_q を滑らかな立方曲面、Frobenius を g ∈ W(E6) (|W|=51840)、C=class(g) とする。
X に付随する有限 W(E6)-集合:

- **27 lines** (27 直線)
- **72 sixers** (6 本の pairwise skew な直線の集合; stabiliser S6)
- **45 tritangent planes** (3 本の pairwise intersecting な直線が張る平面)

有限 F_q-スキーム S の Frobenius が cycle 長 m を c_m 個持つとき、

    Z_{S,C}(T) = ∏_{orbits O} (1 − T^{|O|})^{-1}
               = ∏_m (1 − T^m)^{-c_m}
               = (−1)^{#orbits} ∏_d Φ_d(T)^{-e_d},   e_d = Σ_{m : d | m} c_m,
    #S(F_{q^n}) = Σ_{m | n} m·c_m = π_S(g^n)  (固定点数).

（有限エタール F_q-スキームの標準的 zeta 関数; log Z = Σ_n #S(F_{q^n}) T^n/n。）
※ 記号: 標準 Φ1(T)=T−1 では 1−T^m = −∏_{d|m}Φ_d(T) なので、cyclotomic 積に
**(−1)^{#orbits}** の符号が付く (muse のレビューで指摘; script の formula を修正し
`cyclotomic_sign_identity_all_25_classes_x_3_schemes` で 25×3 の多項式恒等式を検証)。
`cyclotomic_exponents` (e_d) 自体は正しい。

## 結果 (scheme_zeta_functions.py)

W(E6) の全 51840 元について 27 直線・72 sixer・45 平面への置換を計算し、
25 類ごとに集計 (全類で cycle type が well-defined; クラスサイズ一致)。

### 1. 分離能 (distinct cycle type / zeta 型の数)

| スキーム | 25 類中の相異なる zeta 型 | 衝突 |
|---|---:|---|
| 27 lines | 20 | [C10,C12,C23], [C11,C9], [C17,C3], [C19,C5] |
| 72 sixers | **25** | なし (完全分離) |
| 45 tritangent planes | 24 | [C18,C19] (両者 [4¹⁰,2,1³]) |
| 任意の 2 スキーム | 25 | なし (27+45 も 25) |

- **72-sixer zeta は単独で W(E6) の 25 類を完全に決定する** (25 類が全て異なる
  sixer cycle type を持つ)。27-line zeta は 20 種しかないので不十分。
- 27-line の 4 衝突群は 72-sixer でも 45-tritangent でも完全に分離される
  (refinement: [C10,C12,C23]→ 72 で 3, 45 で 3; 他の 3 対も 2,2)。
- C18 と C19 は 45-plane cycle type が同一 ([4¹⁰,2,1³]; 有理平面 3 個) だが、
  27-line type (C18: [4⁵,2,1²] vs C19: [4⁵,2³]) と 72-sixer type は異なる。
  理由 (muse): 両者とも order 4 で g²∈C2, g³∼g なので 45-profile が一致する。
  一方 27-line と 72-sixer では分かれる。

### 1b. 固定された F_q で出現する類に制限した分離能 (muse の指摘を反映)

| q | present 類数 | 27-line distinct | 72-sixer distinct | 45-tritangent distinct |
|---:|---:|---:|---:|---:|
| 2 | 18 | 17 (coll [C12,C23]) | 18 | 17 (coll [C18,C19]) |
| 3 | 22 | 18 (coll [C5,C19],[C9,C11],[C10,C12,C23]) | 22 | 21 (coll [C18,C19]) |
| 5 | 24 | 19 (coll [C3,C17],[C5,C19],[C9,C11],[C10,C12,C23]) | 24 | 23 (coll [C18,C19]) |

「72-sixer zeta は 25 類を完全に分離」は **抽象的な 25 類** に対する主張。
固定 q では present(q) 類だけが実現し、q=2 では 27-line zeta は 17 型
(C12/C23 衝突)、45-plane zeta は 17 型 (C18/C19 衝突) にしかならない。
- 例 (zeta): C1: Z_27=(1−T)^−27, Z_72=(1−T)^−72, Z_45=(1−T)^−45;
  C16: Z_27=(1−T)^−15(1−T²)^−6, Z_72=(1−T)^−30(1−T²)^−21,
  Z_45=(1−T)^−15(1−T²)^−15;
  C20: Z_27=(1−T)^−1(1−T²)^−1(1−T⁸)^−3, Z_72=(1−T⁸)^−9,
  Z_45=(1−T)^−1(1−T⁴)^−3(1−T⁸)^−4;
  C13: Z_72=(1−T¹²)^−6, Z_45=(1−T)^−1(1−T⁴)^−2(1−T⁶)^−2(1−T¹²)^−2。

### 2. 25 類の orbit 数と fixed 数

| C | ord | #orbits (27/72/45) | fixed (27/72/45) |
|---|---:|---:|---:|
| C1 | 1 | 27 / 72 / 45 | 27 / 72 / 45 |
| C2 | 2 | 17 / 42 / 25 | 7 / 12 / 5 |
| C3 | 2 | 15 / 36 / 29 | 3 / 0 / 13 |
| C4 | 4 | 9 / 18 / 15 | 3 / 0 / 1 |
| C5 | 4 | 9 / 22 / 13 | 1 / 2 / 1 |
| C6 | 3 | 15 / 32 / 19 | 9 / 12 / 6 |
| C7 | 6 | 9 / 16 / 13 | 3 / 0 / 4 |
| C8 | 6 | 9 / 18 / 11 | 1 / 0 / 2 |
| C9 | 3 | 9 / 28 / 17 | 0 / 6 / 3 |
| C10 | 6 | 5 / 14 / 11 | 0 / 0 / 1 |
| C11 | 3 | 9 / 24 / 21 | 0 / 0 / 9 |
| C12 | 6 | 5 / 12 / 13 | 0 / 0 / 1 |
| C13 | 12 | 3 / 6 / 7 | 0 / 0 / 1 |
| C14 | 9 | 3 / 8 / 7 | 0 / 0 / 0 |
| C15 | 5 | 7 / 16 / 9 | 2 / 2 / 0 |
| C16 | 2 | 21 / 51 / 30 | 15 / 30 / 15 |
| C17 | 2 | 15 / 37 / 26 | 3 / 2 / 7 |
| C18 | 4 | 11 / 23 / 14 | 5 / 4 / 3 |
| C19 | 4 | 9 / 21 / 14 | 1 / 0 / 3 |
| C20 | 8 | 5 / 9 / 8 | 1 / 0 / 1 |
| C21 | 6 | 11 / 23 / 12 | 3 / 6 / 0 |
| C22 | 6 | 7 / 19 / 12 | 0 / 0 / 3 |
| C23 | 6 | 5 / 15 / 10 | 0 / 2 / 1 |
| C24 | 12 | 5 / 9 / 6 | 1 / 0 / 0 |
| C25 | 10 | 5 / 11 / 6 | 0 / 0 / 0 |

- fixed_27 は K3015 の直線数 (q=2) と一致; fixed_72 は K3026 の sixers_fixed;
  fixed_45 は `tritangent_fixed_counts.json` の saved 値と全一致 (25/25)。
- 完全な cycle type (27/72/45) と orbit_counts・cyclotomic exponents は
  `output/scheme_zeta_functions.json` の rows にある。
- 45-plane の rational point 数 (q=2): C11 は 9, C3 は 13 など; 27-line の
  rational line 数 (q=2): K3015 の g=1 ヒストと一致。

### 3. 有理点数と拡張 (K3063 と合わせて)

各 class C・n=1..order(C)・3 scheme について
「cycle から計算した Σ_{m|n} m c_m」=「π_S(g^n) (character 値、固定点数)」を
検証: 132 個の (C,n) 組 × 3 scheme = **396 チェック、不一致 0**。
固定数 (n=1) は保存値とも一致。

## 検証

- ゲート `SCHZETA/*` 4 個 (全 807 ゲート 0 失敗)、テスト `SchemeZetaTests` (4 テスト;
  全 484 テスト OK)。
- **opencode deepseek-v4.1-flash-free 独立再計算** (`output/opencode_scheme_ds_answer.md`):
  sixer/tritangent 集合を独自に再構成し W(E6) 51840 元の作用を再計算; 25 類の
  cycle type・分離能 (20/25/24)・衝突・char 分解 (π45=1+χ20+χ24)・396 checks 0 mismatch・
  参考 JSON との **489 field 比較で 0 discrepancy**。char 表と class label は
  既存出力を使用 (その行直交性は class size で再確認)。
- **opencode muse-ember-1.1-free の文献・批判レビュー** (`output/opencode_scheme_muse_answer.md`):
  - 有限スキーム zeta の定義・用語は標準 (Wan, Poonen); 「27 直線の和集合の zeta」ではなく
    **パラメータスキームの zeta** であることを明記。平坦化/「orbit-counting」の語は不適。
  - **符号 (−1)^{#orbits} の誤りを指摘** → 修正済み (上記; 25×3 の恒等式検証)。
  - sixers ≅ E6 roots, double sixes ≅ ±root pairs の既知同定を文献で確認
    (Brouwer Schläfli graph page; Manivel math/0507118); 本プロジェクトの cycle type 計算も一致。
  - **72-sixer cycle type による完全分離は先行研究なし (muse の検索範囲)**; 本プロジェクトの
    新計算と位置づけ。π45=1+χ20+χ24 は ATLAS index 45 (W(F4)) として既知 (K3063)。
  - 固定 q の present 制限 table (上記 1b) を追加。

## 限界

- 有限スキームの zeta 関数は「Frobenius orbit の生成関数」であり、曲面本体の
  Hasse–Weil zeta (K3054) と同じ「zeta」の語を使うが、対象は有限集合。
  本項目では有限エタール F_q-スキームの標準 zeta として定義した。
  **27 直線の和集合 (27 本の P¹) の zeta ではない**点に注意 (muse)。
- 分離能の主張は 25 類の有限計算; W(E6) の class が同じなら scheme cycle type は
  同じ (class 関数)。逆は 72-sixer でのみ成立 (有限計算)。
- 固定数・cycle type は W(E6) の作用の計算 (e6.py の再列挙) に依存; 独立再計算は
  別コードで行う (subagent)。
- 分離能の主張は 25 類の有限計算であり、固定 q では present 制限 (上記 1b) がある。
- 幾何学的な「27 直線の zeta」と「曲面の zeta」の関係は、cycle type が π を
  与えるという意味に留まる (H² の zeta とは別物)。
