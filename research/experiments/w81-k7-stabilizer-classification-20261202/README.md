# w81: PGL(2,q) の k=7 安定化群分類と軌道数閉形式（2026-12-02）

## 概要

G = PGL(2,q) の P¹(F_q)（N = q+1 点）への作用に対し、7 点部分集合 S ⊂ P¹ の安定化群 Stab_G(S) の同型型を完全分類し、軌道数 N₇(q) の閉形式を与える。w72（k=5）・w73-80（k=6）シリーズの k=7 版。定理は全称証明付き（proof.md）、q ≤ 100000 の全素数幂（9696 体）で数値一致を四重に検証。

## 主結果（全称定理）

**型は T1, C2, C3, C6, S3, D5, D14, F42 のみ。** 軌道数閉形式:

- N_D14 = [7|q²−1 ∧ char≠7]（常に 1 軌道）
- N_D5 = [5|q−1]（1 軌道）
- N_C6 = [6|q−1] − [char 7]（char 7 では 6+1 集合が全て F42 に吸収、q=49 witness で厳密確認）
- N_C3 = [3|q−1]·(q−4−3[6|q−1])/6
- N_S3 = [char 3]·(q−3)/6（char 3 の unipotent 型。char≠3 の S3 は不可: split σ の 2 fp と τ の交換の構造的矛盾）
- N_F42 = [char 7]（AGL(1,7) 型、1 軌道、q=7 で stab=42 厳密確認）
- N_C2: 奇 q = 2C((q−1)/2,3)/(q−1) − ([6|q−1]−[char7])/3 − [5|q−1] − [7|q²−1,≠7] − [char3](q−3)/6 − [char7]/3; char 2 = 2C(q/2,3)/q − [5|q−1] − [7|q²−1]
- N_T1 = N₇ − Σ

排除された型: C4, C8, V4, A4, S4, F20, PSL(2,7), D12, S3(char≠3), C5/C7 純巡回（必ず D5/D14 へ拡大）。Stab の元の位数は {1,2,3,5,6,7} に限られる（補題1: S 上パターンは 2+2+2+1, 3+3+1, 5+2, 6+1, 7 のみ）。

## 検証（4 レベル、全部署は outputs/）

| レベル | 手法 | 範囲 | 結果 |
|---|---|---|---|
| B1 全数 census | C(N,7) 全 subset orbit BFS + Burnside ナップサック + stabilizer 全件型判定 | q = 7..32 の 14 体 | 14/14 PASS |
| B2 witness | 各型構成 witness の stabilizer 全要素走査 | q = 37,41,43,47,49,64,81 | 20/20 PASS |
| A 要素列挙 | 要素ごと Burnside vs 閉形式 | q = 7..128 の 40 素数幂 | 40/40 PASS |
| A extended | 共役類 Burnside vs 閉形式 | 全素数幂 7 ≤ q ≤ 100000（9696 体） | 0 fail, cross-check 40/40 MATCH |

## ファイル

- `proof.md`: 補題1（サイクルパターン制約）、定理1（型分類の全称証明: fp 論法、torus 2-torsion 一意性、Sylow-7 一意性、normalizer lifting、char7 での AGL(1,7) 構造）、定理2（閉形式導出）。
- `census.js`: GF(p^m) + PGL(2,q) 構築、k=7 orbit BFS、Burnside。usage: `node census.js <p> <m>`（w80 仕様に従い (p,m) で渡す）。
- `type.js`: 非自明軌道の stabilizer 型判定。usage: `node type.js <p> <m> <out_qX.json>`。
- `levelA.js`: 要素列挙 LEVEL A。usage: `node levelA.js <q_lo> <q_hi>`。
- `levelA2.py`: 共役類 Burnside LEVEL A extended（純 Python 整数演算、sieve で素数幂列挙）。usage: `python3 levelA2.py <q_max>`。
- `witness.js`: LEVEL B witness 検証。
- `outputs/`: w81_census.json（B1 14体の census+typed 統合）、levelA_*.json 3 分割、witness.log、la_ext.log（A extended サマリ）。

## バグ履歴（開発中に発見・修正、再発防止のために記録）

1. `divides` のビットシフト実装バグ（シフト演算子優先順位）→ 通常の % に修正。
2. `polymulRaw` の符号バグ（mod p の負剰余）→ 修正。
3. `primOf` のスコープ漏れ（関数外参照）→ 修正。
4. w80 の (p,m) 引数仕様: 素数幂 q を渡すのではなく (p, m) を渡す（K1553 のバグ教訓を反映）。
5. witness の D5@64 は 5 ∤ 63 で存在不可能のため witness リストから削除（閉形式側は 0 で正しい）。

## 11×11 接続

本成果は PGL(2,q) 組合せ論で、11×11 の巨大探索（別レーン）には直接使わないが、cross-ratio 保存群として q 点版・r 人版の安定化群計算に接続可能。本出版物には 11×11 の verdict 消費・k-chain 測定は含まない（UNKNOWN のまま）。

## 制限事項

- check.py / build.py はこの sandbox に repo 全体が無いため未実行（慣例的開示）。
- LEVEL A extended は q ≤ 100000 の有限検証で、全称性は proof.md の構造論証明による。

