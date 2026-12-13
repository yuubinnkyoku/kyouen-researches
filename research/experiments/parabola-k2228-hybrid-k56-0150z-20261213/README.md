# parabola-k2228-hybrid-k56-0150z-20261213

2026-12-13 0150z 長期レーン（第3継続）による **(56, 13,887) の hybrid kill**
（K2228）キット。K2227 §6 の次回課題「k=56 への hybrid 適用」の実行。
K2226 moment 生存12盤のうち最小のものが崩壊し、素朴鳩の巣境界の閉鎖は
k≤56 に拡大、先験的連鎖は n≥13,887 で s≥57 まで16列延伸された。

## 1. 結果

- **S候補**: |S| ≤ 6n/(k(k−3)) = 28 のうち Σt² 整数は **S = ±16 のみ**
  （Σt² = 1,247,311,816・D = 2,864・k=56 は K2226 走査の生存12盤の一つ）。
- **q=2 可行**: c = [28,28]（出版JS S≥0規約で1件・±S規約で2件）。
- **q=3 kill**: 全1,653分布（C(58,2)・枝刈りなし全数列挙）のうち
  moment 合同を通るものも正確勘定等式に違反し**可行 0**。
- **2実装交叉**: 出版 joint-DP JS `modpigeon_b1.mjs`（親キット
  `parabola-budget0-moment-0200z-20261213` のpin 445b1ab4 を改変なし使用）
  と本キットの自己完結 `k56_check.py`（K2227 本文のみから実装）が完全一致。
- **連鎖延伸16列**（k=41..56 の各 n_b(k) で s = k+1・無段差・被覆機械検証
  ALL PASS）: n≥5,350 s≥42 … n≥13,887 s≥57（全値は K2228 §2 の表）。
  k=41,45,49,53 は K2223 budget-0 紙証明・k=42..55 は K2226 moment 整数性
  （0150z が S候補空集合を独立再確認・`output/indep_k56_fullenum.log` 参照）。

## 2. 再現

```sh
# published joint-DP JS (pinned, unmodified, from the parent kit)
node scripts/modpigeon_b1.mjs 56 16      # -> KILLED at q=3
# independent pruning-free full enumeration (self-contained)
python3 scripts/k56_check.py             # -> q=3: 0 feasible -> KILLED
```

## 3. ファイル

- `scripts/k56_check.py` — 自己完結型独立実装（他キット無依存・
  K2227 本文のみから・枝刈りなし全数列挙）
- `output/modpigeon_b1_k56.log` — 出版JS走査ログ
- `output/indep_k56_fullenum.log` — 独立全数列挙ログ（q=2/3/4 + k=42..55
  の S候補空集合による整数性kill再確認を含む）
- `MANIFEST-sha256` — ピン

## 4. エピステミクス

- kill判定は K2227 の2補題（紙証明・K2227 自体は4実装検証済み）+
  q=3 有限完全列挙（2実装交叉）で無条件。**本項の第三者検証は未実施**
  （次回候補）。
- 次の未処理 moment 生存盤: k=143 (n=238,666)。
- 11×11 空盤の勝敗に影響しない（放物線盤の計数下界）。
  **11×11 は UNKNOWN のまま**。
- 実行環境: Node v22.23.5・Python 3.12.14・単一コンテナ（cgroup 実質1コア）。
  check.py / build.py は repo checkout なしのため未実行（慣例開示）。
