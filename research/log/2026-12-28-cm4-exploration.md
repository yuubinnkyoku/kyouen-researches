# 2026-12-28 cm4-exploration (高速レーン, 2035z セッション続き)

## 概要

K3693 (c=j−3 master theorem) 出版直後に K3693 の次課題「c=j−4 で崩壊が
さらに進むか」に着手。**答えは否**: c=j−4 の fit 領域は z* が m について
+1 で増加 (非崩壊)。c=j−s ラインの m 係数は s の偶奇で +1/−1 を交互に
繰り返すことが観察された (c=j−3 の崩壊は奇数ラインの特異性で進行ではない)。
探索観察を **K3694 (kind: observation, status: open)** として出版。
2 レジーム fit 則 (j=3 で −2/2j から −2/j に遷移、341 行で成立)、
33 異常行の 5 型分類 (D13/S1/D02/T024/D24、フィラーすべて 0、
**T024 は全族初の三重スパイク**)、境界スライス A6 (c=k−6)・S5 (c=−5)
の値テーブル決定、fit-other 6 行 (小 m 補正の必要性) を記録。

## 手順

1. probe_cm4.py: b=1..3 の c=j−4 全 z≥0 表 → fit/PURE/ANOMALY 分類。
2. probe_cm4b.py: 2 レジーム fit 則の広域テスト (b∈[1,4], m≤18, j≤12,
   z≤30): 341 FIT + 465 PURE + 6 FIT_OTHER + 33 ANOM。
3. probe_cm4c.py: 33 異常行の完全カタログ (スパイク集合・フィラー・
   接尾辞) → 5 型分類。
4. probe_slices4.py: 境界スライス A6・S5 の値テーブル
   (S5 は m≥6 で sandwich(z; m, m%2)、m=5 は三重スパイク)。

## 新規結果

- **K3694 (open, observation)**: c=j−4 ラインの探索観察一式。
  - 観察 A: m-slope 偶奇交互 (s=0,2,4: +1 / s=1,3: −1)。
  - 観察 B: 2 レジーム fit 則 (j≤3: m−(b+1)−2⌊j/2⌋ / j≥3: m−2j+(3−b))。
  - 観察 C: 異常 5 型・三重スパイク T024 (m−b=5, j=0, 全 b)。
  - 観察 D: fit-other 6 行 (小 m 補正が必要)。
  - 観察 E: スライス A6/S5 の値テーブル (両方とも自己閉鎖の様相、
    cm3 と同じ方法で証明可能な見込み)。

## 次課題

1. c=j−4 master theorem (NOTES-cm4exp.md §6 の道筋: 小 m 補正 →
   異常 5 型の発生条件 → A6/S5 スライス証明 → prove_cm4.py
   カバーグリッド帰納 → 遠方一様補題)。
2. (m,b,c,1^j) 3 部分版・GU Σ′ スライス拡張・bound−8 census は
   引き続き保留 (K3693 log と同じリスト)。

## エピステミック定型文

本ログの c=j−4 内容はすべて有限グリッド上の経験的観察であり未証明。
11×11 は範囲外。verdicts は消費しない、全 row は adoption-pending scratch、
WIN/LOSS 判定は chain-owner 専権、check.py / build.py は未実行 (PC 到達不可、
scheduled task)。
