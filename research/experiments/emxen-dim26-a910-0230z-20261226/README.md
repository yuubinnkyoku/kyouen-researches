# emxen-dim26-a910 (2026-12-26 0230z) — A910-LEM（w=9,10 判定）と dim 26 境界掃引

## 目的

K3319 open_questions の 2 件を解決する:

1. **A78-LEM の w = 9, 10 拡張**（A910-LEM）: 3-和×4-和・4-和×4-和の
   突合せだった A78-LEM を 4-和×5-和・5-和×5-和に拡張し、
   重量 9・10 語の個数をハッシュ路で全称判定する。
2. **dim 26 境界掃引**: gcd > 1 ∧ dim = 26 は (7, 21)（N = 147）の
   1 ケースのみ（dim_of 準拠）。全候補を掃引して
   「gcd > 1 ∧ dim ≤ 26 ⟹ 非 cyclic」の有限陈述を 62/62 で完結させる。

## 主成果 1: A910-LEM（全称・初等・証明つき）

g | x^N+1（g = 1 を含む）について p_i := x^i mod g とおく
（⟨g⟩ = {c : deg c < N, g | c}・重量 w 語 ⟺ p-和 0 の w 点部分集合・
K3268/K3269/K3319 と同一の設定）。このとき:

> **A_9 = #{(4-集合 T, 5-集合 U): T ∩ U = ∅, Σ_T p = Σ_U p} / 126**
> **A_10 = #{(互いに素な 5-集合対 {T, U}): Σ_T p = Σ_U p} / 126**
> （{T, U} は順序なし）

証明（A78-LEM と同一の全単射論法）: 零和 9 点集合 S の各 4 点部分集合
T ⊂ S（C(9,4) = 126 個）は補 5 点集合 U = S∖T を対応させ、
char 2 で Σ_S = 0 ⟺ Σ_T = Σ_U。逆に互いに素な (T, U)（|T|=4, |U|=5）で
4-和 = 5-和なら T ∪ U（9 点）は零和。全単射 × 126。
10 点集合は C(10,5)/2 = 126 個の順序なし 5 点分割を持ち、
零和 ⟺ 各分割の両側 5-和が等しい。**A_2 = 0 を仮定しない**
（A56/A78-LEM と同様・disjointness を明示的に課す・共有元を持つ組は
和の等式を満たしうるが 9/10 点集合を定めないので除外）。
計算量 O(N^5)（5-和ハッシュ・N = 36 で C(36,5) = 376,992 が実行可能圏）。
割り切れ assert（cnt % 126 == 0）自体が補題の機械検証。

**検証（a910 battery）**: K3319 と同じ 673 符号バッテリー
（N ∈ {10,...,36}・dim ≤ 18・A_2 > 0 の 95 符号を含む）で
ハッシュ路 A_9/A_10 が全語列挙と完全一致（mismatch 0）。
A_5..A_8 も同一ループで回帰一致（a56_hash/a78_hash の再検証を兼ねる）。
A_9 > 0 は 125 符号（max 48,620）・A_10 > 0 は 403 符号（max 92,252）。

## 主成果 2: FAC-147（computed・有限完全）

x^147+1（147 = 3·7² 奇 → squarefree・mult 1）を scratch から導出:
**10 既約因子・degs [1, 2, 3, 3, 6, 6, 21, 21, 42, 42]**
（φ(1)=1, φ(3)/2=1, φ(7)/3=2, φ(21)/6=2, φ(49)/21=2, φ(147)/42=2。
ord2 準拠・is_irred 全因子・積検証つき）。
二重構造: 21 | 147 より x^21+1 の 6 因子（degs [1,2,3,3,6,6]）は
x^147+1 の因子集合の部分集合（scratch 分解で照合・残り 4 因子は
degs [21,21,42,42]）。

候補数（deg g = 147 − 26 = 121）は指数列挙 × 母関数係数の二重路で
**4**（手計算と一致: 除外因子族の総度数 26 は {21, 3, 2} のみで
2（deg-21 の選択）× 2（deg-3 の選択）× 1（deg-2）= 4 通り）。

## 主成果 3: SWEEP-721（computed・有限完全）→ (7,21) 非 cyclic

(7, 21)・N = 147・dim = 26（7 奇 → ident なし・wc_basis_gen で
明示基底 26 本）。W_C = wform_hist(7,21): **min 14**・A_2..A_10 = 0
（閉形式 × packed 全語 2^26 列挙で一致・form_packed ✓）。

- プリフィルタ A2 → A34 → A56: **全 4 候補生存**
  （A_2 = A_3 = A_4 = A_5 = A_6 = 0 で W_C と一致）。
  a78/a910（O(N^4)/O(N^5)）は N = 147 で C(147,4) = 19.4M・
  C(147,5) = 534M が本環境のメモリ制約（3.2GB）を超えるため適用外
  （バッテリー規模 N ≤ 36 の道具・全語列挙が全係数比較で決着する）。
- 生存者 4 本を全語 2^26 列挙（packed bulk-popcount 路）+
  Gray 参照路クロスチェック（4/4 で gray == packed）:
  **全候補 W 不一致（matches = 0）→ (7,21) 非 cyclic**。
- 4 候補とも min_w = 12・A_3..A_10 = 0・**first_diff_w = 12**
  （A_12 > 0 vs W_C の A_12 = 0）。W_C の min が 14 と大きく
  低重量不変量が全部 0 の deep mimic 帯で、A910 までのどの
  プリフィルタも殺せない（(10,18)/(12,15) と同型・PRUNE-YIELD の
  「W_C min 大 → 全語列挙必須」予測と整合）。
- 候補 g_hex（deg 121）:
  0x236d3a76db6da76df08db6db656d95f・
  0x232b6cadb6db7c236d3b6db6d3a76df・
  0x3edb972db6db72db10fb6db6d4db531・
  0x3ea6da9b6db6c43edb96db6db972db1。

## 主成果 4: COVERAGE-DIM26（有限全称・機械検証）

3 ≤ m ≤ n・gcd > 1・dim ≤ 26 は **62 ケース**
（dim ≤ 25 の 61 + dim 26 の (7,21) のみ・dim_of 準拠の機械列挙で確認）。
本キットで **62/62 掃引 →「gcd > 1 ∧ dim ≤ 26 ⟹ 非 cyclic」の有限陈述が
完結**（K3319 の 61/61 から 1 ケース追加）。
全称版は THM-GCD-NONCYC（K3276）が既に証明済みで、本結果は
CYC-OBS（重量枚挙子・Aut-free）独立ルートによる計算確認。

## 検証体制

単一ファイル検証器 scripts/emxen_dim26_a910_verify.py
（stdlib のみ・決定的・K3319 kit 全関数の逐語移植 + a910_hash +
候補単位 checkpoint・resume-safe）が 4 checks ALL PASS:

- **fac147**: x^147+1 の scratch 因子分解（積検証・is_irred・
  x^21+1 部分集合構造）+ 候補数二重路（enum × 母関数 = 4・手計算一致）。
- **a910_battery**: 673 符号で A_9/A_10 ハッシュ路 == 全語列挙
  （mismatch 0）+ A_5..A_8 回帰。checked=673・a2pos=95 を assert。
- **sweep721**: 4 候補・a2/a34/a56 プリフィルタ + 生存者 4 本の
  全語 2^26 列挙（Gray クロスチェック込み）・matches = 0。
- **coverage**: 62 ケース・掃引 62/62。

決定性: 別 cwd で全 stage を再実行し checks 部分が byte-identical
（out-det witness・経過時間フィールドは除外比較）。
回帰: 検証器は K3319 kit の全関数を逐語移植（fac_xNp1・dim_of・
wform_hist・wc_basis_gen・packed_hist・gray_hist_ref・candidates・
gf_count・cand_basis・a2_positive・powers_mod・a34_hash・a56_hash・
a78_hash・ckpt helpers）し、バッテリー 673/95・プリフィルタ境界は
K3319 出版値と同一コードで再現。

## エピステミック状態

- A910-LEM は全称・初等（上記の証明・検証器 docstring に同一内容）。
  673 符号の一致は有限検証であって証明の代わりではない
  （証明は紙の上で完結）。
- (7,21) の「非 cyclic」判定は CYC-OBS の有限完全適用（計算結果）。
  全称定理 THM-GCD-NONCYC（K3276）は別ルートで証明済みであり、
  本結果はその独立確認（相互検証）。
- 11×11 空盤の勝敗 UNKNOWN は不変・verdicts は不消費。
- 本キットは repo checkout なし（github_app 経由の反映のため
  check.py / build.py は未実施・慣例開示）。

## ファイル

- `scripts/emxen_dim26_a910_verify.py` — 検証器（stdlib のみ・決定的）。
  `python3 emxen_dim26_a910_verify.py all <outdir>`。
- `outputs/out-a910_battery-coverage-fac147-sweep721.json` — 4 checks の
  正規最終成果（ALL PASS）。
- `outputs/out-a910_battery-coverage-fac147-sweep721.log` — 同ログ。
- `outputs/run-all.log` — 生実行ログ（バックグラウンド実行）。
- `outputs/MANIFEST-sha256` — outputs 内ファイルの sha256。

## 実行記録

- a910 battery: 673 符号 120.1s（N=36 で C(36,5)=376,992 の
  5-和ハッシュが支配的・シングルスレッド・Python 3.12）。
- sweep721: プリフィルタ 2.1s + 生存者 4 本の全語 2^26 列挙
  （packed + Gray）・合計約 5 分。
- 決定性 witness: 別 cwd 全再実行で checks byte-identical。
- 教訓: a78/a910 プリフィルタの N ≥ 147 への適用は
  C(N,4)/C(N,5) のメモリ爆発で不可（初回実行で a78 段を
  巻き込んだ版を kill・プリフィルタを a2/a34/a56 に修正して再実行。
  バッテリー ckpt により再実行は 2 分で完了・resume-safe を実証）。

## 関連

- K3319（A78-LEM・dim 25 境界 61/61・本キットが解決する open_questions の正本）
- K3269 / K3268 / K3266（A56/A34/A2-LEM の補題系譜・バッテリーの正本）
- K3276（THM-GCD-NONCYC 全称証明・本掃引は CYC-OBS 独立ルート確認）
- K3225（境界の有限陈述の系譜・min(m,n)=2 の cyclic 側）
