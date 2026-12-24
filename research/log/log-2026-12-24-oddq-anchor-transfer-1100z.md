# log 2026-12-24 oddq-anchor-transfer-1100z (fastlane)

## step 1: 前セッション成果の再確認と誤りの訂正

- 1030z セッション（compaction 済み）のρ-transfer 符号法則を最初
  (−1)^{m+1}（chN なし）で実装したところ、**q ≡ 3 mod 4（q=7,11）で
  100% 失敗**、q ≡ 1 mod 4（q=5,13）で 0 失敗。導出をやり直すと
  chN = χ(−1) 因子が抜けていた（v̂ の定義 chN と ext フリップの
  χ(det Y₁) = −χ(det Y₂) を組み合わせる際に chN² = 1 の落とし）。
  修正後 C4 全件 0 失敗。**前セッションの「sign = (−1)^{m+1}」の
  記録は chN 因子を欠く**（q≡1 mod 4 では区別がつかない）。
- 前セッションの「vhat-unified bad」（C=0 行の secant 4 bad）は
  kit 錨 Z₁ = Nu の A スケーリング欠落。Y-アンカー
  （C=0: Y₁ = A·Nu, Y₂ = A·(λ²Nu−4Nv)）で全行 bad=0。
- y₀ 値公式 y₀ = −(Cβ+2Aα)/2α² の直接検証は**失敗**（21/28）。
  原因: モデル点はカノニカル正規化で μ² 倍され、値レベルでは
  一致しない（χ レベルは不変、0800z VIETA の注意どおり）。
  チェックコードの初回は line_list の点インデックスを体要素と
  誤用するバグもあり、修正後に χ(y₀^{model}) = δ は全接線点で成立。
- C4b の旧主張「tangent ê = (d−τ_a) mod ncls」は偽（ê が代表クラスに
  なる場合がある）。「ê は pair τ_a の類」に弱めた主張に変更し全件成立。

## step 2: verify_anchor_transfer.py の作成と 7 素数検証

- claims C1（統一半ビット）・C2/C2b（アンカースワップ）・C3（T1c）・
  C4/C4b（ρ-transfer 導出式）・C5（T3 rank-1）・C6（eps-xor）・
  C8（T3-UW）・C7（ディスク法則+γ_q）を一括検証。
- q ∈ {5,7,11,13,17,19,23} 全主張 **0 失敗**
  （C4 transfer 435 エントリ、q=23 は GF(23⁴) 構築込み約8分）。

## step 3: 新発見

1. **parallel 変種（σ = id）**: q=17 の行 13↔17 で
   Y₁^{ρa} ∝ τ_K·Y₁^a（crossed でなく parallel）。q=23 でも
   行 6↔16。σ は行の平方根 s の符号選択で反転するが、積
   κ₁κ₂ = (Y₁^{ρa}Y₂^{ρa})/(η Y₁^aY₂^a) は不変で
   **χ(κ₁κ₂) = −1 は両変種・全行で成立**。
   σ なしの旧定式化は q=17 で必ず失敗する（q≤13 検証では非検出）。
2. **γ_q = −χ(−2)**: ディスク法則の行非依存定数が7素数全てで
   −χ(−2) と一致（5,7,13,23: +1 / 11,17,19: −1）。
3. **C8/T3-UW**: T3(a,P)T3(a,sP) = w_a w_{ρa} = χ(−1) が全件成立。
   T3-RANK1 + μ∘s = χ(−1)μ ⟹ UW（K3179）が初等帰結。
   TRANSFER により証明負担は「単一行チャートの組合せ論」に帰着。
4. **TANG-CHAR 証明**（C≠0）: VIETA 退化極限 y₀ = ∓s/α から
   δ = χ(−1)χ(det(非消滅錨)) が1段落ちで証明できる（notes §1）。

## step 4: 出版

- experiment: research/experiments/oddq-anchor-transfer-1100z-20261224/
  （verifier・outputs・notes・README・MANIFEST×2）
- knowledge: K3181（ANCHOR-TRANSFER バンドル）
- claims: research/claims/2026-12-24-1100z-oddq-anchor-transfer.md

## step 5: ξ(P) の閉形式（addendum、sandbox リセット後）

- サンドボックスリセットでローカル作業ディレクトリ喪失。出版済み
  outputs/anchor_transfer.json を使って ξ 表の構造を調査。
- **ξ(P) = [(P+h) mod ncls < (d−P−h) mod ncls]** が7素数51ペア
  全てで一致（js の負の % 符号に一度ハマった後、mod 正規化で確認）。
- 導出: T1c を (ρa, sP) にも適用すると c_{sP}(a) = ext_P(ρa)+h。
  ε₂ の場合分けで ε₁(a,sP) は [(d−P−h)<(P+h)] またはその逆になるが、
  ε₂ との XOR は両ケースとも [(P+h)<(d−P−h)] に帰着（QED、
  notes §6.1）。ξ(P) の意味: ペア P の代表類の s-像がペア sP の
  代表類であるかどうか。
- アドエンダム: scripts/check_xi_closed_form.py（outputs の ξ 表と
  閉形式の照合、geometry 再構築不要）、K3181 の EPS-XOR を
  derived に昇格。

## step 6: probe_t3proof.py の欠落発見とvendoring（addendum 2、1130z セッション）

- 新セッションで verifier を再実行しようとしたところ、依存
  probe_t3proof.py が main 上のどこにも存在しないことが判明
  （1030z セッションは出版前に終了しており、MANIFEST-dependencies の
  案内先 neginv-0830z kit にも含まれていない）。つまり 1100z キットは
  新規 checkout からは実行不可能な状態だった。
- chi/sqrt_fq を再構築し、sqrt の根規約を出版済み outputs の
  kappa/sig 表と突き合わせて特定: **q≡3 mod 4 は x^((q+1)/4)、
  q≡1 mod 4 は min-root（Tonelli-Shanks 後 min(r, q−r)）**。
  この規約で q ∈ {5,7,11,13,17,19} の全記録（kappa・sig・xi・u・
  gamma_q・rho・tau_of 込み）が出版済み JSON と byte-exact 一致。
- scripts/probe_t3proof.py をキットに vendoring、MANIFEST 両方と
  README を更新。q=23 の再現は別途実行中。

## 残課題（次回）

1. ANCHOR-SWAP の証明（ρ の幾何的正体、parallel 出現条件の特徴づけ）
2. T1c・ディスク法則 χ レベルの証明（γ_q = −χ(−2) の導出、w(c)² の特定）
3. C=0 行 tangent（c₀）半ビットの代数証明
4. チャート rank-1 恒等式の代数証明（u 因子込み、ρ 除去後の残り）
5. ξ(P) の閉形式、λ(a) の明示式
6. 検証の q=29,31 への拡張（時間が許す場合）
