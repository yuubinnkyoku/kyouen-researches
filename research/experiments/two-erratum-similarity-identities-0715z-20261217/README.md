# TWO 簡約の恒等式群と 0530z 証明記述の erratum（0715z・2026-12-17）

高速レーン s11 セッション 0715z の成果パッケージ。主成果は 3 つ:

1. **erratum**: 出版済み 0530z キット（doubling-dichotomy-proof-0530z-20261217）
   README の TWO 証明中の 1 行が**偽**（機械反例つき）。ただし TWO の結論
   自体は正しく、修正された初等的議論で導ける。K2563 の主定理は無傷。
2. **恒等式群**: TWO 簡約対 (C, C₁) を巡る恒等式 I1・I2（A/B・点ごと分解）・
   修正 TWO の正確な形を手証明し、2 実装（Python 直接走査構成・Node 剰余類
   分割構成）で機械検証。出版 TWO 行の同値系も確定。
3. **witness センサスと −3 系の明示化**: 49 witness 全 392 類で
   slack ≥ 4・L2 原始性の自己完結検証・倍加像 ncut5(D) の独立再計算。
   出版 0530z 出力の ncut5D_min（q0 = 53..99 では first(2q0) 未公刊）が
   **first(2q0) の上界として読める**ことを明示化:
   **first(2q0) ≤ first(q0) − 3 が奇数 q0 = 3..99 全部で有限確定**
   （2q0 = 106..198 の 24 分母は新規上界）。

0730z セッション（K2567・K2568・K2569・K2563 への slack corpus erratum）
との重複は「K2567/K2568 との関係」セクションで明示する。

## 記法

0530z キットに従う。類 C（分母 q0・原始剰余類・円 ∩ Z²）、
ncut5 = 5 点部分集合の min(max(W, H)) + 1、
ndiag(Q) = max(range_Q(x−y), range_Q(x+y))・ndiagMin はその 5 点最小、
S(x, y) = ((x−y)/2, (x+y)/2)、slack(C) = 2·ncut5(C) − 4 − ndiagMin(C)。

## erratum — TWO 証明の該当行

出版 0530z README「主定理」証明鎖ステップ 1（TWO）の s = 2k+1 ケース:

> この写像の下で x = x₁−y₁+t_x, y = x₁+y₁+t_y なので
> ncut5(C) = ndiagMin(C₁) + 1 であり、任意の 5 点部分集合で
> max(range x₁, range y₁) ≤ ndiag/2 から
> **ncut5(C₁) ≤ ndiagMin(C₁)/2 + 1 = (ncut5(C)+1)/2 ≤ ncut5(C)**。

誤っているのは点ごとの主張「max(range x₁, range y₁) ≤ ndiag/2」と、
そこから出る不等式 **ncut5(C₁) ≤ ndiagMin(C₁)/2 + 1**（以後「出版 TWO 行」）。

**機械反例**（q0 = 3・M = 650 = 2·5²·13・v2 = 1・w0 = (1,1)）:

| 量 | 値 |
|---|---|
| ncut5(C) | 17 |
| ndiagMin(C₁) | 16 |
| ncut5(C₁) | **12** |
| 出版 TWO 行の右辺 | ndiagMin(C₁)/2+1 = **9** |
| 修正版の右辺 | ndiagMin(C₁) = 16 |

12 > 9 なので出版 TWO 行は偽。フル走査（q0 = 3..33 奇数・M ≡ 2 mod 4・
M ≤ 1e6・56,044 ペア）で出版 TWO 行に違反しないペアは **0/56,044**、
witness バッテリーでも **0/1,716**。出版 TWO 行は「たまに偽」ではなく
走査域では常に偽（同値系は下記）。

**修正された議論**（結論は不変・むしろ強い）: 任意の有限点集合に対し
x = (u+v)/2・y = (v−u)/2（u = x−y・v = x+y）なので
range(x) ≤ (range_u + range_v)/2 ≤ max(range_u, range_v) = ndiag。
y も同様。よって**任意の 5 点部分集合で
max(range x, range y) ≤ ndiag（/2 なし）**。最小化して
ncut5(C₁) ≤ ndiagMin(C₁) = ncut5(C) − 1 < ncut5(C)。
これが TWO の結論（最適 witness は奇数 M としてよい）を与える。
機械検証: A（下記）が全ペアで厳密成立、ncut5(C₁) ≤ ncut5(C) も
56,044/56,044 + 1,716/1,716 で成立（−1 の強い形は A への代入で従う）。

**影響評価**:
- TWO の結論・K2563 の主定理 first(2q0) ≤ first(q0)−1 は無傷
  （上の修正議論は初等的で L4 すら不要）。
- K2563 item の aliases 行
  「ncut5(C) = ndiagMin(C1)+1 >= ncut5(C1)」は**正しい**（A と修正 TWO）。
  誤りは 0530z キット README の証明記述のみ。
- 副次的な記述の不正確さ: s = 2k+1 ケースの「M = 2M'（M' 奇数）」は
  k = 0（v2 = 1）のみを直接扱う。v2 ≥ 3 では先に 2^k 倍のスケーリング
  （s = 2k ケースと同じアフィン全単射）で v2 = 1 に帰着させる必要が
  ある（結論は不変・trivial fix）。

## 恒等式群（手証明 + 2 実装機械検証）

v2(M) = 1（M = 2M'・M' 奇数）の類 C（分母 q0・q0 奇数）と
その TWO 簡約 C₁（分母 q0・円 M'・剰余 σ = (1+i)⁻¹ρ）について:

- **I2（点ごと分解）**: C = (1+i)C₁ + t が**点集合として厳密に**成立
  （t ∈ Z²・|C| = |C₁|・全単射 reps(2M') ↔ reps(M')・z = (1+i)w）。
- **I2-A**: ncut5(C) = ndiagMin(C₁) + 1。
  （C 側の軸 span = C₁ 側の (u, v) span: x = x₁−y₁+t_x, y = x₁+y₁+t_y。）
- **I2-B**: ndiagMin(C) = 2·(ncut5(C₁) − 1)。
  （C 側の u = −2y₁+const・v = 2x₁+const なので ndiag は軸 span の 2 倍。）
- **修正 TWO の正確な恒等式**: S(C) = rot90(C₁) + S(t)（点ごと）なので
  **ncut5(C₁) = ndiagMin(C)/2 + 1 が等号で成立**（rot90・平行移動は
  ncut5 保存、L3 を C に適用）。B と合わせて整合:
  ndiagMin(C)/2+1 = (2(ncut5(C₁)−1))/2+1 = ncut5(C₁)。✓

任意の有限点集合 X（|X| ≥ 5・半整数座標も scale 付きで可）について:

- **I1（L3 の双対）**: ndiagMin(S(X)) = ncut5(X) − 1。
  （S(X) の対角座標は u' = x'+y' = x・v' = x'−y' = −y なので
  S(X) の ndiag = X の軸 span の max。最小化で等号。）
- **I3 = 出版 L3**: ncut5(S(X)) = ndiagMin(X)/2 + 1（K2563 で証明済み。
  本キットで再導出・双対検証）。

**出版 TWO 行の同値系**（機械検証: 56,044 + 1,716 ペアすべてで
3 条件の真偽一致）: 出版 TWO 行
ncut5(C₁) ≤ ndiagMin(C₁)/2+1 は、B を代入すると

- ⟺ ndiagMin(C) ≤ ndiagMin(C₁)
- ⟺ ndiagMin(C) = ncut5(C) − 1（A より ndiagMin(C₁) = ncut5(C)−1）

走査域では ndiagMin(C) > ndiagMin(C₁) が常に成立し、すべて違反。

**slack 公式**: 倍加類 D = S(C) に対し
slack(D) = ncut5(C) − 5 − slack(C)。
これは 0730z の K2568 恒等式 slack(C) = 2(ncut5(C)−ncut5(S(C))−1) と
同値（独立導出・開示。L3 の代入のみで相互に変換可能）。

## witness センサスと −3 系の明示化

49 witness（奇数 q0 = 3..99・出版 first 表と witness M）の全 392 類
（|C| ≥ 5）について census_witness_slack.js が検証したこと:

1. **L1**: 類内で x−y の偶奇は一様（全類）。
2. **L2（自己完結）**: 倍加像 D₂ = 2S(z)（z は移動前の格子代表点）は
   分母 2q0 の**単一の剰余類に落ち**（mod q0 一様性 + L1 パリティの
   CRT）、かつ**原始**（gcd(residue, 2q0) = 1・392/392）。
   注意: 剰余は移動前の z から計算する必要がある（pts は w0 平行移動
   済みで、S は平行移動と可換でない）。
3. **I1・I3・slack 公式**: 392/392 で厳密成立。
4. **slack ≥ 4（強化補題の有限支持）**: 392/392 で slack ≥ 4。
   最小は 4（q0 = 3・M = 325 の 4 最適類のみ）・他はすべて ≥ 10。
   ※ 0730z の K2567（probe_witness_slack.js）が同一結果を独立に出版
   済み（本キットは独立再現・一致確認）。
5. **最適類 276 個すべてで ncut5(D) ≤ first(q0) − 3**。

**−3 系（有限・明示化）**: 最適類 C と L2・I3 から
first(2q0) ≤ ncut5(D) = ndiagMin(C)/2+1。
q0 ≤ 50 では出版 first(2q0) と整合（min ncut5(D) ≥ first(2q0) が
49 witness すべてで成立・q0 ∈ {3,5,7,11,17,…} で等号達成は 0530z
観測と同一）。**q0 = 53..99（2q0 = 106..198・first(2q0) 未公刊）では
first(2q0) ≤ min ncut5(D) が新規上界**となる（値は出版 0530z 出力の
ncut5D_min と完全一致 — 本キットは独立構成 + L2 原始性チェック付き
の再導出）。例: first(106) ≤ 88（first(53) = 107）・
first(198) ≤ 202（first(99) = 305）。すべて first(q0) − 3 を大きく
下回る。帰結: **first(2q0) ≤ first(q0) − 3 は奇数 q0 = 3..99 全部で
有限機械検証済み**（全称証明は別問題: K2567 が類レベル −8 補題を
反証済みで、残る経路は「最適類 ⟹ slack ≥ 4」の全称証明）。

## 機械検証の構成

- **Python 主検証器 verify_identities.py**: 円の bbox 直接走査で類を
  構成（中心 w0/q0・格子点全列挙）+ 枝刈り DFS で span 探索。
  ≤ 16 点では combinations 全列挙とのデュアルアルゴリズム一致チェック
  を内蔵。49 witness 1,716 ペアで I2-A/B・点ごと分解・修正 TWO・
  同値系を検証。出版 TWO 行は 1,716/1,716 違反。アンカー一致
  （M = 325: ncut5 = 12・ndiagMin = 16・出版 ncut5D_min 49/49 一致）。
- **Node 独立実装 verify_identities.js**: 剰余類分割構成（reps を
  mod q0 で分割）+ ウィンドウ枝刈り DFS。フル走査
  q0 = 3..33 奇数・M ≡ 2 mod 4・M ≤ 1e6・**56,044 ペア**で
  恒等式違反 0・出版 TWO 行全ペア違反。oddScan 1,124 類は
  出版小走査類数と一致。
- **交叉比較 compare_outputs.py**: Python ↔ Node 出力の完全一致
  （witnesses 49 deep-equal・CE 650 一致・制限スキャン 1,436 一致・
  出版アンカー一致）。
- **変異テスト 4/4 KILL**: A のオフバイワン・t 改変（点集合不一致）・
  出版 TWO 行を assert（違反で fail）・I1 の −1 除去。
- **決定性**: Python 3 回 sha256 358b23e3…・Node 3 回 896191fa…・
  census 3 回 byte-identical（84bc15dd… → 最終版 bfdb5b82…）。

### own-bugs（開示）

1. Python 主検証器の半整数スケール表現で range 計算が scale=2 のまま
   （range を 2 倍に見做す）バグ。scale 引数を導入して修正。
2. Node 実装の JS 負剰余バグ: (rho[1]−rho[0])·i2 % q0 が負になる
   （sigmaOf）。mod 正規化で修正し、制限スキャン 877 → 1,436 ペアに
   復帰（Python と一致）。
3. census_witness_slack.js の L2 剰余チェックの初期実装が移動後の
   pts から剰余を計算（S は平行移動と可換でないため誤剰余。
   q0 = 3・M = 325 で非原始と誤検出）→ 移動前の reps から計算して
   修正。

## 再現手順

```sh
cd scripts
python3 verify_identities.py     # 主検証器（~2分）
node verify_identities.js       # 独立実装・フル走査（~3分）
python3 compare_outputs.py      # 交叉比較
node census_witness_slack.js   # witness slack センサス（<1秒）
```

入力データは data/（出版 first 表・witness 表・minq 表・ext summary・
81..100 表・出版 0530z 検証出力のコピー outputs-verify-ref.json）。

## K2567/K2568/K2569 との関係（重複の開示）

本セッションは 0730z セッションと並走した。時刻順に 0730z が先に
出版したもの:

- **K2567**: witness 392 類の slack ≥ 4（最小 4 は q0 = 3・M = 325 のみ・
  他 ≥ 10）— 本キットのセンサス結果 4. と同一（独立実装で一致）。
  類レベル −8/−6/diag-gap/偶数拡張の反例は K2567 が先出版。
- **K2568**: slack 恒等式 slack(C) = 2(ncut5(C)−ncut5(S(C))−1) —
  本キットの slack 公式と同値（独立導出）。本キットは erratum・
  I1/I2・同値系・L2 自己完結・−3 系の明示化が独自部分。
- **K2569**: 対称性強制予想 — 本キットの範囲外。
- **K2563 への 0730z erratum**（slack 最小値の corpus 取り違え）は
  本キットの erratum（TWO 証明行）とは別の誤り。両方とも
  K2563 の主定理には影響しない。

## エピステミック状態

- 恒等式 I1・I2-A/B・点ごと分解・修正 TWO・点ごと不等式
  max(range_x, range_y) ≤ ndiag は**全称・初等証明**（手証明。
  機械検証は有限の整合確認）。
- 出版 TWO 行の反例は**有限機械反例**で反証完了（全称命題の否定は
  反例 1 つで厳密）。
- witness センサス・−3 系（q0 ≤ 99）は**有限機械検証**であって
  全称定理ではない。first(2q0) ≤ first(q0)−3 の全称版は未解決
  （経路は「最適類 ⟹ slack ≥ 4」の全称証明に絞られている）。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は
  未実施（repo checkout なし・慣例開示）。
