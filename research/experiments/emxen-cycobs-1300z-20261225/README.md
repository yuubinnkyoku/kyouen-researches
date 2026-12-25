# emxen-cycobs-1300z-20261225 — E_m×E_n 積符号の cyclic 同値判定: 重量枚挙子妨害 CYC-OBS・次元妨害 DIM-OBS による Aut-free 掃引

- session: 2026-12-25 1300z fastlane（同一実行内第3キット）
- kit: research/experiments/emxen-cycobs-1300z-20261225/
- 新規 K item: K3261-emxen-cycobs
- 更新対象 K item: K3256-emxen46-supergrid（(4,6) cyclic 判定 open → 解決）・
  K3254-emxen-gcd-cyclic（残 gcd>1 ケース → 15 ケース解決・手法追加）
- 前提: K3221（E_m×E_n 基本設定）・K3222/K3225（gcd=1 は CRT 対角シフトで
  cyclic・E_2×E_n は全 n で cyclic）・K3223/K3254（(3,3),(4,4),(3,6) は
  Aut 完全列挙で非 cyclic）・K3256（G_6 ⊆ Aut(E_4×E_6) に 24-cycle なし・
  full Aut は open）

## 背景

K3254 は非 cyclic 判定を「Aut の完全列挙で full N-cycle がないこと」で
行い、「E_4×E_4 の AGL(4,2) 列挙手法は N=16 が実用上限・E_4×E_6 は
N=24 で完了法が重い」と記録した。K3256 は G_6（4,423,680 元）まで列挙
して 24-cycle なしを示したが full Aut は未同定のまま残した。
本キットは **Aut を一切列挙しない** 2 つの妨害手法でこの壁を迂回する。

## 原理（すべて初等・紙の全称論法）

1. **LEM-CYCEQ（全称）**: Aut(C) が full N-cycle を含む ⟺ C がある
   点置換で cyclic 符号と同値。
   （⟸: cyclic 符号 D の shift を π で搬送すると πσπ⁻¹ ∈ Aut(C) は
   full N-cycle。⟹: σ ∈ Aut(C) が full cycle なら σ-軌道順の座標で
   C は ⟨σ⟩-不変、すなわち cyclic。）
   K3223 以来の判定原理（「Aut に full N-cycle なし ⟹ いかなる置換でも
   cyclic にならない」）の両向きを取った同値形。
2. **CYC-OBS（全称手法）**: C ≅ cyclic なら W_C = W_D（重量枚挙子は
   点置換不変）。長さ N・dim k の cyclic 符号は生成多項式
   g | x^N+1・deg g = N−k と 1 対 1対応する（F₂[x]/(x^N+1) のイデアルは
   約数 g で一意決定・異なる g は異なる符号を生成）。
   ⟹ **約数 g を全部列挙し、どの候補の重量枚挙子も W_C と一致しなけ
   れば C は非 cyclic**（Aut の情報を一切使わない）。
3. **DIM-OBS（全称手法）**: deg g = N−k なる約数が x^N+1 に存在しなけ
   れば候補がそもそも存在せず、ただちに非 cyclic。

候補列挙の完備性は機械検証する: (a) 各既約因子の既約性
（x^(2^d) ≡ x mod f・gcd(f, x^(2^(d/p)) − x) = 1）・(b) 全因子
（重複度込み）の積 = x^N+1・(c) 指数ベクトル総当たりで約数を列挙・
(d) 各候補がちょうど 2^k 語を生成し (e) 候補間で語集合が相異なること。

## 結果（computed・有限完全・決定的）

**正の制御（cyclic 既知・witness つき・パイプライン検証）**:

| (m,n) | σ | 検査 | 候補 | W 一致 |
|---|---|---|---|---|
| (2,4) | wreath 8-cycle | σ ∈ Aut・relabel 符号 = ⟨(x+1)^5⟩ | 1 | 1 |
| (3,4) | CRT 12-cycle | σ ∈ Aut・relabel 符号 = 一致候補 | 2 | ちょうど 1 |
| (5,4) | CRT 20-cycle | σ ∈ Aut・relabel 符号 = 一致候補 | 1 | 1 |

relabel witness: σ-軌道順に座標を取り直した語集合が、一致候補の
cyclic 符号の語集合と**集合として等しい**ことを直接確認
（⟸ 方向の構成的全証明アンカー）。

**負（m,n ≥ 3・gcd > 1 → 15 ケースすべて非 cyclic）**:

| (m,n) | gcd | N | dim | 妨害 | 候補数 |
|---|---|---|---|---|---|
| (3,3) | 3 | 9 | 4 | DIM-OBS | 0 |
| (3,9) | 3 | 27 | 10 | DIM-OBS | 0 |
| (5,10) | 5 | 50 | 13 | DIM-OBS | 0 |
| (9,9) | 9 | 81 | 16 | DIM-OBS | 0 |
| (4,4)* | 4 | 16 | 5 | CYC-OBS | 1 |
| (3,6)* | 6 | 18 | 7 | CYC-OBS | 1 |
| (4,6) | 2 | 24 | 7 | CYC-OBS | 4 |
| (4,8) | 4 | 32 | 9 | CYC-OBS | 1 |
| (6,6) | 6 | 36 | 9 | CYC-OBS | 4 |
| (3,12) | 3 | 36 | 13 | CYC-OBS | 3 |
| (6,8) | 2 | 48 | 11 | CYC-OBS | 6 |
| (4,12) | 4 | 48 | 13 | CYC-OBS | 7 |
| (4,10) | 2 | 40 | 11 | CYC-OBS | 2 |
| (6,9) | 3 | 54 | 13 | CYC-OBS | 1 |
| (8,8) | 8 | 64 | 13 | CYC-OBS | 1 |

（* は K3223/K3254 の Aut 列挙による既知判定の独立 Aut-free 再証明。
(4,6) は K3256 の resume open「full Aut での cyclic 判定」の解決で、
G-NO24（G_6 の 24-cycle なし）を full Aut に強化する。）

各ケースの W_C は語列挙と閉形式
wt = m·|v| + n·|u| − 2|u||v|（u ∈ E_m・v ∈ E_n・m,n 偶なら 2 対 1）
の二重計算で一致確認。回帰アンカー: (3,3) {0:1,4:9,6:6}・
(4,4) {0:1,8:30,16:1}（K3254 E44-RM）・(3,6) {0:1,6:18,...}
（最小語 18）・(4,6) {0:1,8:15,12:96,16:15,24:1}（K3256・最小語 15）
すべて記録値と一致。

## 検証（computed・有限完全・決定的）

単一ファイル検証器 scripts/emxen_cycobs_verify.py
（stdlib のみ・決定的・約 0.25 秒・別 cwd 再実行で log byte-identical・
JSON は meta.elapsed_sec 以外 byte-identical）が **3 checks ALL PASS**:
fac_verify（16 個の N の因子分解機械検証）・cycobs_sweep
（18 ケース: 正 3・負 15・期待候補数・dim 健全性・候補相異性・
アンカー重量分布）・pos_witnesses（σ の full cycle 性・Aut 所属・
relabel 集合の shift 不変性・一致候補との集合一致）。

## エピステミック状態

- LEM-CYCEQ は全称証明（初等・紙）。CYC-OBS/DIM-OBS は全称手法（紙）で、
  各ケースへの適用は有限完全（因子分解の機械検証 + 候補総当たり）。
- 15 個の「非 cyclic」判定はいずれも証明済み（ヒューリスティックでは
  ない）。ただし「m,n ≥ 3 ∧ gcd > 1 ⟹ 非 cyclic」の**全称予想は未証明**
  （15 ケースはその強い計算証拠）。残る未掃引: (3,15)（Φ_45 の 2 つの
  12 次既約因子の EDF が必要）・(5,15)（Φ_75 同様）など。
- 正の witness は構成的（σ を明示）で、CYC-OBS パイプラインの妥当性を
  「cyclic 既知のケースで一致候補がちょうど 1 個現れる」ことで検証。
- |Aut(E_4×E_6)| の完全同定は引き続き open（本キットは不要だった）。
- 11×11 空盤の勝敗 UNKNOWN は不変・verdicts は不消費。
