# Claim: minTTのσレジーム定理 — 0853z 2026-12-23 パート2

Status: CLOSED (complete; proof note, verifiers, outputs and docs published)

高速レーン 0853zセッション後半。パート1で[CONJECTURE]としたσ対称minTTを
[PROVED]に格上げし、σ∈(1/4,1/2]レジームの全構造を決定した。
K item: K3042（push直前にrepoスコープsearch_codeで空番確認済み）。

## 主張

1. **[PROVED] σレジーム定理（クリーンドメイン t≥11・k≥230・
   n*=round(s)∈[0,6]・σ=dist(s,ℤ)∈(0,1/2)）**: スイープ辞書内の
   2最小|x|は3レジームで完全決定される:
   - σ∈(0,1/4): r1=half−n* (a_x=2σφ)・r2=k−2n* (a_x=4σφ)・
     **minTT = 2N^k sin(4σφ)**
   - σ∈(1/4,1/3): r1=half−n*・r2=k−2n*−sign(δ) (a_x=2(1−2σ)φ)・
     **minTT = 2N^k sin(2(1−2σ)φ)**
   - σ∈(1/3,1/2): r1=k−2n*−sign(δ)・r2=half−n* (a_x=2σφ)・
     **minTT = 2N^k sin(2σφ)**
   （σ=1/4・1/3は同点、minTT公式は連続）。**minTTはsの対称鏡像
   σ=dist(s,ℤ)のみに依存**。0652z Lemma B（n∈[0,6], s*∈(0,1/4)）は
   レジーム1の特殊ケース（n*=n, δ=s*）。s<0レイ（σ=|s|）と
   s*≥3/4レイ（σ=1−s*）もレジーム1に包括。
2. **[PROVED] 証明方法**: (a) x座標の正しい折り返し角
   a_x(r)=dist(2rφ,πℤ)=φ·min_m|2r−mρ|（|x|=N^k sin a_x・
   |h|=N^k cos a_x が常に成立、ρφ=π/2厳密）、(b) キーフォールド5値
   （すべて辞書内）、(c) 4ブロックbound、(d) 係数ランキング
   （c=a_x/φ値で純代数比較）。ヒューリスティックなし、
   有限の場合分けのみ。
3. **[PROVED→帰結] 0652zレジューム(b)クローズ**: σ∈(1/4,1/2]で
   第二最小|x|は σ=1/4 で k−2n* から k−2n*−sign(δ) へ移動し、
   σ=1/3 で r1/r2が入れ替わる。パート1の21 FAILレコードは
   すべてレジーム2/3に属し、区分公式でbit-exactに説明される
   （FAILは理論のレジーム変化であったことが確定）。
4. **[COMPUTED] 検証**: 60桁精密s*で区分公式604/604 PASS
   （レジーム1: 583件rf floorまで、max dev 2.052e-13。レジーム2/3:
   21件bit-exact）。tt_pair予測604/604完全一致。σ>1/4 21件は
   独立bigint二進累乗で21/21（2最小rung・minTT bit-exact・
   k−2n*のtop-2除外）。クリーンドメイン584/604件、残り20件
   （小k族16x5/38x12）は計算検証で被覆。
5. **[ERRATUM note]（書き上げレベル・結論不変）**: 0652z Lemma Bの
   「|x(r)|=N^k sin(a(r)) by (I2)/(I3)」の(I3) a(r) は 2rφ が奇数π/2倍数
   近傍のrungで不成立（|x|=N^k cos(a(r)) になる）。正しくは
   a_x=dist(2rφ,πℤ)。0652zの列挙boundはa_x型なのでLemma Bの結論は
   不変（604/604再検証済み）。

## エビデンス

- 証明: research/experiments/ktpi-bprime-n2-verification-0853z-20261223/
  notes/sigma-regime-proof.md（定理・証明・検証・エピステミック状態）。
- 検証器: scripts/sigma_regime_verify.py（604/604・tt_pair 604/604）、
  scripts/regime_direct_check.py（21/21直接bigint）。出力は outputs/
  sigma-regime-verify.txt・outputs/regime-direct-check.txt。
  依存データは0421z/0520zキット既刊slim（再出版なし）。
- MANIFEST-sha256.txt（キット全23ファイル）で固定。

## エピステミック注記

- 定理は明示的クリーンドメインで[PROVED]。クリーンドメイン外の
  20レコード（小k族）は[COMPUTED]で被覆（公式は604/604で成立）。
- K3039/K3041の[PROVED]群・[COMPUTED]結果は不変・不消費。
  b_n=√2/8全称は引き続き[CONJECTURE]（本定理は触れず）。
- 11×11空盤UNKNOWN不変・verdicts不消費・adoption-pending scratch不変。
  定理はper-ray O(1)構造で11×11枝刈り3窓構造に変更なし。
