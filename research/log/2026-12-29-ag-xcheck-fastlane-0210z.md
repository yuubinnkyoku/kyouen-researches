# 2026-12-29 高速レーン (0210z): K3717 xcheck 完了 (cm7-ageneral) + K3716 完了報

## 成果 1: K3716 (単トークンスライス族 S_c マスター定理) xcheck 完了

キット: `research/experiments/cm7-slicesgeneral-xcheck-0202z-20261229/`
(コミット 01a99a06 + aaba7a5a、fetch-back 17/17 byte-exact)。
X1 byte-exact 2/2、X2 293,508 セル BAD=0 (c≤80, m≤300, z≤400)、
X3 ALL PASS (2 ゾーン・シグネチャクラス系: 11,800 クラス、充足 2,167、
証人 8,118、飽和 2,167==2,167、R=0 基底 820)。
詳細はキット NOTES-xcheck.md および前ログ
2026-12-29-sg-xcheck-fastlane-0202z.md 参照。

## 成果 2: K3717 (全 1 族スライス A_t マスター定理) xcheck 完了

キット: `research/experiments/cm7-ageneral-xcheck-0210z-20261229/`
(19 ファイル、MANIFEST-sha256 同梱、自己完結再現確認済み:
x2/x3 ともキット内 PYTHONPATH で byte-exact 再実行、
their-verbatim の sha256sum -c ALL OK)。

対象: `research/experiments/cm7-ageneral-2230z-20261228/` (コミット
1a673bd7)。K3716 (S 側) の A 側対応物で、スライス系 xcheck 4 本目
(cm1/mt/sg に続き)。S 側との対比で A 側の非交互・mod 4 構造
(alive ⟺ t≡3 の半直線 + 普遍 k=1 FIT + t 偶 k=t−1 単独行) を検証。

- **X1**: 彼らの 3 スクリプト (probe_a_series / probe_a_general /
  prove_a_general) を byte-exact 再現 (37591c51 / c64ccd3a /
  4d2d7494、彼ら MANIFEST と一致)。99 恒等式 + 代表点 62 +
  closure 28,508 + cross 28,908 + far 2,023 すべて再現。
- **X2**: 独立分類器 vs engine、彼らの窓 (t≤20, k≤t+15, z≤2t+59,
  28,908) の 13 倍超の 6 窓 **385,835 セル BAD=0**
  (t≤80, k≤100, z≤400)、naive 差分 22,668 DIFF=0。
  ただし k>100 は verbatim engine の lru_cache メモリ制約で
  実行不能 (k=300 で OOM、NOTES §2 に記録)。
- **X3**: 独立証明: R 強帰納 + 8 ゾーン×シグネチャクラス系
  (E0/P01/F1/SC/FT/PE/PO/FA、tcls = t exact 0..13 + 遠方 mod 4、
  k 座標は t 偶/krel・t 奇/kh の二重アンカー)。
  **56,780 クラス、充足 4,748、証人 36,112、決定性・方程式
  BAD=0、窓 769,166 セル全件 BAD=0、飽和 W1∪W2==SAT
  (4,748==4,748)、R=0 基底 961。X3 ALL PASS**。

### K3717 X3 の設計発見 (S 側との差分、将来の再利用価値)

1. **r1 フラグ不要** (S 側では必要だった): 子値は claim オラクル値
   で R 非依存、R=0 子は claim=0=engine 終端 (P3e) に一致するため
   R=1 親と R≥2 親の子値が自動一致。機械的確認済み。
2. **z0 フラグは SC・FA に必須、FT・F1 には不要**: z がクラス座標
   でないゾーンでは B 手不在が opts 集合を変える。FT は z が座標、
   F1 は z=0 ⟹ R=0。
3. **遠方クラスの証人は最小 t 評価が必要**: 制約は mod 4 クラス内
   で t について単調 → 全空でないクラスは最小 t≤61 で証人を持つ
   (最悪 exact×exact t≥49、遠方×遠方 t≥57)。tcands (12 候補) と
   飽和窓 W2 (t≤61) を合わせると飽和が厳密に成立。
4. F1 の zr≤−2 は R=zr+1<0 でドメイン外、UNSAT として機械的除外。

## エピステミック状態

- 新規 K item なし (K3716/K3717 の xcheck)。verdicts 不消費、
  11×11 空盤 UNKNOWN 不変、adoption-pending scratch、
  WIN/LOSS 判定は chain-owner 専権、check.py/build.py 未実行。
- 両キットとも xcheck 完了扱い: cm1 (K3688)・mt (K3687)・cm2 系
  (K3689)・cm3 (K3693)・sg (K3716)・ag (K3717) で、境界スライス
  両側 (S 側 c 一様・A 側 t 一様) のマスター定理がすべて第三者
  検証済みになった。

## 次回候補

- K3716/K3717 の系 (境界交互法則の全称化、alive/dead 完全記述) を
  使った 4×m q=8・3×m q=5/q=4 固定幅への接続は長期レーンと共有。
- 高速レーンの次の xcheck 候補は未調査 (cm7 系で残るのは
  probe_a_series 対象の A 系列個別定理が K3717 に包括されている
  ため xcheck 価値低)。次回は未解決事項リストを再確認して
  s_n・K_n 未確定値の直接計算か一般化 (r 人・d 次元) を優先。
