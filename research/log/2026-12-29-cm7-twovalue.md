# 2026-12-29 cm7 two-value family T_s (高速レーン 2230z セッション続き)

## やったこと

K3718/K3719 出版の直後、b=1 行の正体を追い、**2 値族 T_s への
再パラメータ化**を発見した。

1. probe_two_value.py: T_s の右部行法則 (s 奇、m≥s−1) と
   パリティ二分法 (s 偶 → m≥s+2 全 PURE) を probe・検証
   (s=5,7,9,11 / 6,8,10、全 BAD=0)。fast 移行 j_f=s が普遍で
   A_{s+1} oracle の死と一致することを確認。
2. 縮退チェックから**奇数行 collapse** を発見: s 奇のとき
   odd m∈[1,s] の行がすべて m=1 行 (= A_{s+1}、K3717 で証明済み)
   と完全同一 (s=5..15、14,065 セル BAD=0)。
3. collapse を一般化した **sharp 吸収補題**
   H(ρ+m−1,(m,1^j),z)=H(ρ,1^{j+1},z) (odd m、ρ≡z (mod 2)、
   ρ≤2j+z+1−m) を定式化・検証 (26,671 tests 無違反、j=0 基底
   含む)。一般 ρ では偽 (窓の外 1,211 反例) であり窓が sharp。
4. 帰納の骨格を確認: P の C 子・z 子は補題自身で Q の 2 子と
   正確に一致 → 補題は **auxiliary** (Q LOSS ⇒ A 子 WIN) に
   帰着。auxiliary は検証済み (BAD=0) だが、A 子 (偶数行) は
   1 族と一致しない (6 候補で最高 2,763/3,885) ため証明には
   偶数行の完全法則化が必要。
5. 偶数行の近似縮退を観察: E/F クラスは T_s(s−3)==T_s(s+1)
   完全同一、misfire クラスは m vs m+4 が j=1 のみ相違
   (s=9,11,13)。

## 結果

K3720 として出版 (NOTES-twovalue.md、probe_two_value.py、
verify_two_value.py、outputs、engine.py)。

## 次回

- auxiliary の証明: 偶数行 (misfire / E-F クラス、m=2 特殊行)
  の完全法則化が唯一の残りピース。これができれば吸収補題が
  R 帰納で証明され、odd 行全体 (K3718/K3719 の b=1 行) が確定。
- s 偶の左部 (m≤s+1) の法則化 (A_{s+1} alive 半直線の影響)。

## 追試 (同セッション続き)

K3720 出版後、法則を大きい未触測の s で純ホールドアウト検証
(holdout_two_value.py): s=13,15 右部法則 / s=12,14 二分法 /
s=17 collapse / s=15,17 偶数行縮退。全 BAD=0、縮退の相違列
(misfire j=1 / E-F j=2) も予測どおり。NOTES・K item に反映。

## 偶数行完全法則 (同セッション続き2)

K3720 の偶数行近似縮退を完全法則化した (K3721):
- ペア (m, m+4) の相違列はちょうど j*=(s−3−m)/2 (s=9..17 全検証)。
- 例外列の値は m 非依存の ECHO(s−1−j+[j 奇], 0)。
- verify_even_rows.py: s=9..17 in-sample + s=19,21 純ホールドアウト
  で計 1,008 セル BAD=0。
- これにより T_s (s 奇) の全行が経験法則として完結
  (odd collapse + 偶数 waterfall + FIT)。
- auxiliary (吸収補題の帰納に必要) の A 子は T_{s'} 偶数行そのもの
  なので、auxiliary は証明済み oracle 行とのパターン照合に帰着。
  残るは相互帰納の相手側 (even-s T の左部行) の法則化。

## auxiliary 法則レベル確立 (同セッション続き3、K3722)

K3721 出版後、auxiliary を engine グリッドでなく法則レベルで
確立した (verify_auxiliary.py):
- K3717 (証明済み) × K3721 × s' 一様パターン代数で auxiliary を
  導出。formula-vs-formula 77,844 セル、formula-vs-engine 計
  155,588 セル、すべて BAD=0。
- j=0 基底は両側証明済み法則のみ (K3716×K3717) で閉じる
  (2,106 セル)。
- 帰納骨格の窓 claims は ρ≥1 で 77,194 点全成立。
- 残る gap は ρ=0 境界族 T_s(m,j,s−2j−1)=0 (j=0 は証明済み、
  j≥1 は engine 825 テスト BAD=0) のみ。
- これにより吸収補題 ⟹ 奇数行 collapse が K3721 条件付きで
  定理化される見通し。K3722 (kind: theorem, status: conditional)
  として出版。

## 左帯法則と境界族閉鎖 (同セッション続き4、K3726)

K3722 の残り gap (ρ=0 境界族) を閉じた (verify_leftband.py)。
なお K3723-K3725 は別レーンが使用済みのため本項は K3726。

- 左帯奇数法則: T_s 左帯 (ρ<0) の odd 行は 2[ρ奇]。s=3..29 で
  7,280 セル engine 検証 BAD=0、純ホールドアウト s=31,33 でも
  4,960 セル BAD=0。チェーンシミュレーション (帰納ステップを
  子の法則値からの親再構成で全点機械検証) も全一致。
- 偶数行 A 子の claims (C1)/(C2) (ρ偶→≠0、ρ奇→≠2) は K3721 公式の
  s 一様ケース解析から導出 + engine 直接検証 (12,920 セル BAD=0)。
  あわせて K3721 公式が左帯 (ρ<0, R≥1) まで拡張されることを
  formula-vs-engine で確認 (12,240 セル BAD=0)。
- ρ=0 境界族 T_s(m,j,s−2j−1)=0: engine 1,632 セル BAD=0 + チェーン
  再構成全一致。吸収補題の ρ=0 case はこの族そのもの → K3722 の
  gap 閉鎖。
- これにより吸収補題 ⟹ 奇数行 collapse は K3721 のみを条件とする
  条件付き定理化 (K3726、kind: theorem, status: conditional)。
  残る唯一の柱は K3721 自身の証明 (相互帰納の相手側:
  even-s T の左部行の法則化)。

## 統一 2 法則 map と合同 R 帰納、K3721 corrigendum (同セッション続き5、K3727)

K3721 と吸収補題の相互循環を単一の R 帰納で閉じた (verify_joint.py)。

- **K3721 corrigendum**: 例外列族の下限は ∩[0,∞)。E/F クラス
  e≤s−3 の j=0 も例外列で値 ECHO(s−1,0)。旧公式の j=0 外挿
  FIT(s+1,0) は両帯で誤り (808 セル不一致、手数えと一致)。
  j≥1 は一切不変。合同検証の初期バグとして発見 (896 bad が
  すべて j=0 に集中、recon は engine 一致で law のみ誤り)。
- **統一 2 法則 map**: 偶数行 → 補正版 waterfall (両帯・j≥0・
  e≤s+1、top 行は oracle でなく waterfall E/F クラス)、
  奇数行 m≤s → ρ≥0 で oracle 行 A_{s+1}(j+1,z) に collapse
  (j=0 は K3716 基底行と恒等)、左帯 → LB(ρ)。
- **合同 R 帰納**: 子はすべて R−1 で同一 map 内。m=1, j=0 の
  取り除き子は空局面 (H(R,(),z)=0 を機械確認)。
  検証: 174,148 点 (s=3..29 core + 31,33 holdout) で
  (V) law-vs-engine BAD=0、(I) 帰納ステップ全点 BAD=0。
- これにより K3722/K3726 の「K3721 条件付き」は解消
  (pinned engine model 内)。K3727 (kind: theorem, status: proved、
  但し全称の根拠は s 一様分岐 + 全グリッド点機械検証であることを
  本文で明示) として出版。K3721 に corrigendum、K3722/K3726 に
  解消追記。

## even-s 左部偶数行の完全 map (同セッション続き6、K3728)

K3727 出版後、次課題 (b) の前半として even-s T_s 左部の偶数行を
完全法則化した。

- naive EVENROW (全 j で m 非依存 ECHO(s−1−2⌊j/2⌋, j%2)) は偽:
  45,570 セル中 228 不一致 (大 j に集中、m=2 は 225 dev)。
  map_evenrow_fails.py の失敗地図から onset j₀(m)=s/2+1+2⌊m/4⌋、
  ペア {4q,4q+2} の失敗列完全一致、s≡0(4) で j≥s の回復、
  top 行の mod 4 二分を抽出。
- ペアリング T_s(4q,j,z)=T_s(4q+2,j,z): 33,745 セル BAD=0
  (s=6..18 core + 20,22 holdout)。帯+回復+top (s≡0(4)) は
  54,533 セル BAD=0。
- classify_window.py で異常窓の中身を特定: s≡2(4) は
  FIT_{j%2}(s/2−2q) (回復なし)、s≡0(4) は PURE(j%2) で
  j≥s に EVENROW 回復。
- 統一法則 verify_evenmap.py: **107,558 セル BAD=0**
  (s=4..18 core + 20,22,24 純ホールドアウト、j≤s+4、z≤s+46、
  R≥1)。z≤300 拡張スポットチェック (PURE 窓・FIT 窓・top 行) も
  全一致。
- K3728 (kind: empirical-law, status: holdout-verified) として
  出版。K3727 に relation 追記。残るは even-s 奇数行
  (K3717 t 奇 oracle collapse + 異常行 atlas) の法則化で、
  これができれば even-s 側も合同 R 帰納で閉じる。

## even-s 奇数行の collapse 帯 (同セッション続き7、K3729)

K3728 出版後、even-s 奇数行を真の t 奇 oracle (K3717、
ρ=2j+z+1−s) と比較する逸脱地図を作成した。

- 逸脱地図 (map_oddrows_evens.py): 奇数行 m∈[3,s+1] の逸脱は
  ちょうど j ≥ j₀(m) = (s+1−m)/2 で発生 (m+2j が s+1 に達する
  点)。j < j₀ では完全 collapse。
- 帯法則 (verify_oddrows_band.py): 20,920 セル (s=6..18 core +
  20,22,24 純ホールドアウト、z≤s+46、R≥1) BAD=0。
- sharpness (verify_band_sharp.py): s=6..24 の全奇数行が j=j₀
  で実際に逸脱 (境界は保守的でない)。
- パリティ障害: 鋭い吸収補題の ρ≡z (2) が s 偶では常に不成立
  (ρ≡z+1)。s 奇の全 j collapse (K3727) の機構が使えず、j₀ から
  窓が開く。帯内 collapse の機構は未解決。
- 窓の atlas (probe_oddrows_z / probe_oddrows_vals): 逸脱 z 集合は
  すべて初期区間。値は PURE(1)/ECHO(s−j,1)/ECHO(s−1−j,0)/
  FIT@(s−j)/FIT1(s+1−j) 族 (m mod 4 × j パリティ × s mod 4 依存)。
  完全 law map は次課題。A 子が偶数行 (K3728) なので、窓は
  C 鎖 + 合同 R 帰納で閉じる見通し。
- K3729 (kind: empirical-law, status: holdout-verified) として出版。

## K3728/K3729 拡張検証 (同セッション続き8)

- extend_checks.py: (1) 奇数行帯 z≤300: 35,890 BAD=0、
  (2) 偶数行 map j≤s+10: 42,070 BAD=0、(3) 偶数行窓 z≤300×j≤s+10:
  116,788 BAD=0。計 194,748 セルすべて BAD=0。
- K3728/K3729 items に追記し、MANIFEST に extend_checks を追加。
