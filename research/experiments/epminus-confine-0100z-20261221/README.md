# epminus-confine — ep− 条件付きの2余弦不等式再定式化 (PHASE-EXACT)・LEFT-GATE・死後符号構造

Session: 0100z 2026-12-21 (fast lane s11)。K2749 未解決 (b)「死後の内部根不在の
全称化」への新しい角度: ep− の両窓端値を単一余弦の形に落とし、条件付き判定を
r についての2つの明示的余弦不等式（r 非依存の閾値 T_lo, T_hi vs cos(2ru−π/4),
cos(rw−π/4)）に再定式化した（PHASE-EXACT・全称 PROVED・census 489544 eval 不一致 0）。

## 成果

1. **恒等式 (A)/(B)** [PROVED・機械 1.11e-15/1.06e-15]: 両窓端の h/√2 が
   「cos(位相) − cos(基準) − 2 sin·sin(j 項)」の形に落ちる（K2749 追補⑤積形式の
   積和公式による変形）。
2. **PHASE-EXACT** [PROVED]: conditional ⟺ cos(2ru−π/4) < T_lo ∧ cos(rw−π/4) > T_hi。
   F_j の ep− 条件付きの全体が2つの閾値（√2/2+O(j/k) 近傍・T_lo > T_hi）で決まる。
3. **LEFT-GATE 補題** [PROVED・全称・1行]: T_hi − cos((j+1)w−π/4) = 2√2 sin(jw/2)
   sin((j+2)w/2) > 0 (j ≥ 1) ⟹ r ≤ j+1 の全メンバーで h_hi < 0（s ≤ 1 は決して
   ep− 条件付きにならない・j=0 の退化 flicker（h_hi ≡ 0）もちょうど再現）。
4. **大 k 符号構造法則** [COMPUTED]: h_lo<0 ⟺ r ≤ j+1 ∨ c ≤ j+1・
   h_hi>0 ⟺ r ≥ j+2 ∧ c ≥ j+3 が j=0..6・k ∈ {10⁴,10⁵,10⁶} と
   **k ∈ (k_death(j), 1000]・j=0..12 の全 k** で完全成立 ⟹ 条件付きゼロ。
   (b) の有限検証を j=3,5・k≤300 から j=0..12・k≤1000 に拡張。
5. **閉じ込め census** [COMPUTED・j=0..30, k≤600]: 条件付きは左 s ≤ 2j+5
   （鋭い曲線 ~1.2j+3）・右 c ≤ 3j+5（鋭い曲線 c_max = 2j+3+⌊(j−1)/5⌋ が
   j=1..30 で正確一致）。非コアの最後は s=3 の死（k_death(j,3) 漸近 ±1.5・j=2..21）。
   j=26..28 では s=3 の ep− interval 開始が > 600 に遅れ（k_off(j,3) の増大を
   初観測）、範囲内の最後の非コアは s=4。sliver 幅はメンバー単位で → 1/2
   （「右腕は c=j+3 ちょうど」の機構の第一原理導出）。

## ファイル

- confine.js: 検証スクリプト（mode [0]〜[6]・決定的・2 回実行 byte 一致）
- PROOF.md: (A)/(B)・PHASE-EXACT・LEFT-GATE の手証明とエピステミック状態
- outputs/confine-results.txt: 最終実行の出力（16 OK・違反 0）

実行: `node confine.js`（結果は outputs/ に書き出し・stdout は空）。

## エピステミック状態

PROVED: (A)/(B)・PHASE-EXACT・LEFT-GATE（全称・初等変形のみ）。
COMPUTED: 符号構造法則・閉じ込め曲線・K2=k_death(j,3) 一致・T_lo>T_hi census。
K2749 の k_death(j,s) 漸近式は [ASYMPTOTIC] のまま（本 kit は有限確認を拡張）。
11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）。
