# emxen-awlem (2026-12-26 0230z) — AW-LEM（一般形）と w=11,12 拡張・t-ルート独立性

## 目的

K3323 open_questions の「A910-LEM の w ≥ 11 拡張」を解決し、さらに
補題系譜 A2 → A34 → A56 → A78 → A910（K3266..K3323）を
**単一の一般形 AW-LEM に統一**する:

1. **AW-LEM（全称・初等・証明つき・一般形）**:
   任意の w ≥ 2 と 1 ≤ t < w に対して
   A_w = #{(T,U): T∩U=∅, |T|=t, |U|=w−t, Σ_T p = Σ_U p} / C(w,t)
   （順序つき対・g = 1 を含む・A_2 = 0 不要）。
   既存の A2/A34/A56/A78/A910-LEM は t = 1..5 のインスタンス。
2. **新インスタンスの機械検証**: A_11（t=5）・A_12（t=6）を
   673 符号バッテリーで全語列挙と完全一致。
3. **t-ルート独立性の機械検証**: A_8 は t=3 と t=4 の 2 ルート・
   A_10 は t=4 と t=5 の 2 ルートが同一の A_w を与える
   （一般形の「どの t を選んでも同じ」の直接確認）。

## 主成果 1: AW-LEM（全称・初等・証明つき）

g | x^N+1（g = 1 を含む）について p_i := x^i mod g とおく
（⟨g⟩ = {c : deg c < N, g | c}・重量 w 語 ⟺ p-和 0 の w 点部分集合・
K3268/K3269/K3319/K3323 と同一の設定）。このとき:

> **A_w = #{(T, U): T ∩ U = ∅, |T| = t, |U| = w − t, Σ_T p = Σ_U p} / C(w,t)**
> （任意の w ≥ 2・1 ≤ t < w・(T,U) は順序つき）

証明（K3323 と同一の全単射論法の一般化）:
(T, U) ⟼ (S = T∪U, T) は全単射。
順方向: T∩U = ∅・Σ_T = Σ_U ⟹ |S| = t + (w−t) = w・
Σ_S = Σ_T + Σ_U = 0（char 2）で S は零和 w 点集合。
逆方向: 零和 w 点集合 S の t 点部分集合 T に U = S∖T を対応させると
Σ_U = Σ_S − Σ_T = Σ_T（char 2・Σ_S = 0）。
零和 w 点集合 S は C(w,t) 個の t 点部分集合を持つので
対数 = A_w × C(w,t)。∎

系（既存補題の回収）: A_2 = t=1（/C(2,1)=2・K3266 の約数ルートと
整合）・A_3/A_4 = t=1/t=2（K3268）・A_5/A_6 = t=2/t=3（K3269）・
A_7/A_8 = t=3/t=4（K3319）・A_9/A_10 = t=4/t=5（K3323）。
t = w/2 のとき順序つき対数 = 2 × 順序なし対数なので
K3323 の「A_10 = 順序なし 5-集合対 / 126」と本一般形の
「A_10 = 順序つき / 252」は同一。
**A_2 = 0 を仮定しない**（disjointness を明示的に課す・
共有元を持つ組は和の等式を満たしうるが w 点零和集合を定めない）。
割り切れ assert（cnt % C(w,t) == 0）自体が補題の機械検証。

## 主成果 2: 実装 2 路（双方とも「順序つき互いに素対」を忠実に数える）

- **bucket 路（deg g ≥ 9）**: 3..6-和ハッシュ表 + バケット内/クロス
  disjointness 走査（K3323 a910_hash の直接拡張・O(N^6)・
  C(36,6) = 1,947,792 が実行可能圏）。
- **dp 路（deg g ≤ 8）**: x mod g の位数 r による値類分解
  （類 j: 値 v_j・重複度 m = N/r）と値類 DP
  （状態 (a,b,diff)・遷移重み C(m,ca)·C(m−ca,cb) で disjointness を
  重みで厳密に課す・状態数 ≤ 49·2^deg g）。
  小 deg 符号は bucket 路のバケット占有率が爆発するため DP 路で
  処理（g = 1・x+1 等の極小 deg も値類 DP で閉形式処理）。
- **6 ≤ deg g ≤ 8 では両路を二重計算して一致確認**（route dual）。
  DP 路の検証はこの二重計算と全語列挙合致で担保。

## 主成果 3: AW-LEM battery（computed・有限完全）

K3319/K3323 と同じ 673 符号バッテリー
（N ∈ {10,...,36}・dim ≤ 18・A_2 > 0 の 95 符号を含む）で
6 ルートすべてが全語列挙（Gray 参照路）と完全一致:

- a8_t3 = (3,5)-対/C(8,3)=56・a8_t4 = (4,4)-対/C(8,4)=70
- a10_t4 = (4,6)-対/C(10,4)=210・a10_t5 = (5,5)-対/C(10,5)=252
- a11_t5 = (5,6)-対/C(11,5)=462
- a12_t6 = (6,6)-対/C(12,6)=924

**結果（awlem battery・ALL PASS）**: checked = 673・mismatch 0。
ルート内訳 bucket 557（deg g ≥ 9）・dp 55（deg g ≤ 5）・
dp+dual 61（6 ≤ deg g ≤ 8 で bucket 路との二重計算合致）。
**A_11 > 0 は 110 符号（max 44,310）・A_12 > 0 は 557 符号
（max 88,796）**。t-ルート独立性は **a8_t3 == a8_t4 が 673/673・
a10_t4 == a10_t5 が 673/673**（全符号で 2 ルート一致）。
割り切れ assert（cnt % C(w,t) == 0）は全 673 符号・6 ルートで成立。

## 検証体制

単一ファイル検証器 scripts/emxen_awlem_verify.py
（stdlib のみ・決定的・K3323 kit の F_2[x]・バッテリー・列挙関数を
逐語移植 + bucket/dp 2 路 + 候補単位 checkpoint・resume-safe）。

- **awlem_battery**: 673 符号・6 ルート × 全語列挙（Gray 参照路）
  合致（mismatch 0・割り切れ assert 全符号）。

決定性:
- 別 cwd で ckpt をコピーして再実行し **checks 部分が byte-identical**
  （det witness・outputs/out-det-witness.log）。
- **ckpt なしの部分再計算**（outputs/out-spot-recompute.log）:
  10 レコードを fresh 再計算し本実行の ckpt レコードと完全一致
  （重い bucket 符号 N=30/35/36・dp 符号 d=0/4・二重計算符号
  d=7/8 を各代表含む）。

## エピステミック状態

- AW-LEM は全称・初等（上記の証明・検証器 docstring に同一内容）。
  673 符号の一致は有限検証であって証明の代わりではない。
- bucket/dp 2 路は同じ数学的対象の独立実装（片方は値類構造を
  明示的に利用）で、二重計算合致は実装検証であって AW-LEM の
  証明の一部ではない。
- O(N^6) の 6-和ハッシュは N ≥ 147 では C(147,6) ≈ 1.7e12 で
  適用外（大 N 掃引は全語列挙が決着・K3323 と同一の境界認識）。
- 11×11 空盤の勝敗 UNKNOWN は不変・verdicts は不消費。
- 本キットは repo checkout なし（github_app 経由の反映のため
  check.py / build.py は未実施・慣例開示）。

## ファイル

- `scripts/emxen_awlem_verify.py` — 検証器（stdlib のみ・決定的）。
  `python3 emxen_awlem_verify.py all <outdir>`。
- `outputs/out-awlem_battery.json` — 正規最終成果（ALL PASS）。
- `outputs/out-awlem_battery.log` — 同ログ。
- `outputs/run-all.log` — 生実行ログ（バックグラウンド実行）。
- `outputs/out-det-witness.log` — 別 cwd ckpt-resume 再実行の
  決定性 witness（checks byte-identical）。
- `outputs/out-spot-recompute.log` — ckpt なし部分再計算の
  spot check（10 レコード全一致）。
- `outputs/MANIFEST-sha256` — outputs 内ファイルの sha256。

## 実行記録

- awlem battery: 673 符号 1814.7s（N=36 の 6-和ハッシュ
  C(36,6)=1,947,792 が支配的・シングルスレッド・純 Python・
  dim27 掃引と並走実行のため実時間はこれより長い）。
- 単体検証: g=1 N=12（零イデアル）で A_8=C(12,8)・A_10=C(12,10)・
  A_11=C(12,11)・A_12=1 を再現・g=x+1（全 p_i=1）で A_11=0 を再現。
- 環境リセット事故: 本セッション途中（0330Z 近辺）に実行環境が
  リセットされ /home/user/work 配下（初回の emxen-dim27・emxen-awlem
  両キットと実行中の ckpt・ログ）が喪失。K3323 kit は GitHub main
  出版済みのため取得して再構築し、両検証器を再執筆・初回実行の
  fac27 結果（31/1/4/18/55・手計算訂正 2 件）と再構築版が完全一致
  することで再構築の正当性を確認のうえ再実行した。
  （教訓: /home/user/work はリセットで消える。成果は完了後
  ただちに main へ反映すること。）

## 関連

- K3323（A910-LEM・本キットが解決する open_questions の正本）
- K3319 / K3269 / K3268 / K3266（A78/A56/A34/A2-LEM の補題系譜・
  AW-LEM のインスタンス）
- K3327（dim 27 境界掃引・同セッションの別キット）
