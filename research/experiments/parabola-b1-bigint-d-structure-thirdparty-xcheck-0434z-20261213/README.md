# 0410z fastlane キット3種の第三者検証（0434z 長期レーン・XCHECK-0434Z）

2026-12-13 長期レーン 0434z セッション（scheduled task・パソコン到達不可）。
0410z 高速レーンが出版した `parabola-b1-bigint-1e8-0410z-20261213`（K2235）・
`parabola-d-structure-0410z-20261213`（K2233）の数値主張を、**出版キットの
コードを一切使わない**独立実装で再現した。対象は K2233（Theorem A/B/C・
QR kill 力）と K2235（b1 掃引の較正窓・新窓・survivor 115,965,452）。
K2234（budget-2 モーメント）は本検証の範囲外。

## 1. 検証の構成（45 check・全 PASS）

| パート | 対象 | 方法（系統） | 結果 |
|---|---|---|---|
| Part 1 (21) | n_b アンカー3点・survivor 115,965,452 の D 因数分解・Theorem C QR・CRT 根・Q 全桁・Theorem B (k≤3×10⁵)・Theorem A (k≤2000) | Tonelli-Shanks・Miller-Rabin・CRT・総当たり | 21/21 PASS |
| Part 2 (16) | QR 単独 kill 5106/2392 (k≤10⁴)・brute-force S 掃引による生存12盤の (S,Q) 全桁・pin-rule parity・j-scan による survivor S 根 | Legendre 記号・全 S 走査・S²=c+jD′ 完全平方判定 | 16/16 PASS |
| V-H (3) | 新窓 [94906268,10⁸] の全 5,093,733 b1 盤 | j-scan（出版と構造同一だが独立実装） | 51 progress 行・FINAL kills=3,820,300・生存0 完全一致 |
| V-I (5) | 較正窓 [4,10⁷] の全 7,499,998 b1 盤 | 同上 | 18 SURVIVE 行（S 候補・Σt² 全桁）・100 progress 行・FINAL kills=7,499,980 完全一致 |

主な再現結果:

- **n_b(k) = (C(k,3)+k−1)//2** を出版アンカー3点
  (94,906,268 / 115,965,452 / 10⁸) から一意特定。出版掃引の
  (C(k,3)+k−2)//2 は b1 盤（k≢1 mod 4）では常に一致することも確認
  （C(k,3)+k−2 は k≢1 mod 4 で偶数のため）。
- **QR 単独 kill 5106・QR-pass 2392**（k≤10⁴・7498 b1 盤）が完全一致。
  既知生存12盤はすべて QR-pass 内・QR kill ⊆ moment kill。
- **生存12盤 (k≤10⁴)** の S 候補と Q=Σt² が cal.log と全桁一致。
- **較正窓 (4,10⁷]**: 18 SURVIVE 行（S 候補・Σt² 全桁）・100 progress 行・
  FINAL（kill 7,499,980・生存18）完全一致。
- **新窓 [94906268,10⁸]**: 51 progress 行・FINAL（kill 3,820,300・生存0）
  完全一致。よって「b1 境界盤は 4≤k≤10⁸ で k=4 を除き完全閉鎖」の
  掃引部分は第4系統（出版 JS・0330z 篩い・0410z BigInt に続き）の独立確認。
- **survivor k=115,965,452**: S=±10,614,118・Q 全53桁が CRT 根列挙
  （Part 1）と j-scan（Part 2 V-B2）の2系統で一致。

## 2. 検証側で発見・修正したバグ（開示）

1. **Tonelli-Shanks の c2←b² 更新漏れ**（Part 1）: 0250z レーンが先に
   開示したのと同一バグ。runaway guard と r²≡cc assert を追加して修正。
   claim 前の内部不変式検査で検出。
2. **pin rule の parity 条件の見落とし**（Part 2）: 初回パスで D | N+2A·S²
   のみを判定したところ k=232 が「偽の13番目の生存盤」として現れた。
   出版 `b1sweep.py` の kill rule を確認すると **parity 条件 Q ≡ S (mod 2)**
   （t²≡t (mod 2) より Σt²≡Σt=S は自明な必要条件）が含まれており、
   k=232 の唯一の合同式解 S=40 は Q が奇数で parity 不成立 → 出版の kill
   は正当。`scripts/analyze_k232.py` がこの解析を記録する。出版データへの
   誤りはなし（検証側の偽アラーム）。
3. 比較スクリプトの list vs set 比較バグ（V-I）: 目視一致の SURVIVE 行を
   FAIL 判定する単純ミス。set 比較に修正。

## 3. エピステミクス

- 本検証は K2233/K2235 の**数値主張の再現**であり、K2226/K2227 の紙証明
  補題そのもの・chain_assembly_1e8（台帳・単調性・アンカー表）・K2234
  （budget-2）は独立再検証していない。ただし最終アンカー値
  n_b(10⁸)=83,333,330,833,333,399,999,999 は Part 1 で再現済み。
- survivor 115,965,452 は moment 必要条件の生存で**存在主張ではない・
  未kill（hybrid open）**。(10⁸,10⁹] 窓は in-progress。
- **11×11 空盤は UNKNOWN のまま**。本検証は放物線盤の計数下界の確認で
  勝敗を決めない。check.py/build.py 未実行（repo checkout なし・慣例開示）。
- K番号は仮番号。

## 4. ファイル

```
README.md                          本書
scripts/xcheck_part1.py             Part 1（21 check）
scripts/xcheck_part2.py             Part 2（16 check・parity 含む）
scripts/xcheck_newwindow.py         V-H: 新窓再現+new.log比較（3 check）
scripts/xcheck_calwindow.py         V-I: 較正窓再現+cal.log比較（5 check）
scripts/analyze_k232.py             k=232 偽アラーム解析（開示用）
output/xcheck_part1_output.txt      21/21 PASS
output/xcheck_part2_output.txt     16/16 PASS
output/xcheck_newwindow_output.txt  3/3 PASS（51行+FINAL 一致）
output/xcheck_calwindow_output.txt 5/5 PASS（18 SURVIVE 全桁一致）
pubdata/cal.log                     出版 cal.log の verbatim コピー（比較用）
pubdata/new.log                     出版 new.log の verbatim コピー（比較用）
MANIFEST-sha256                     sha256 一覧（自己を除外）
```

再実行例: `python3 scripts/xcheck_part1.py` /
`python3 scripts/xcheck_part2.py` /
`python3 scripts/xcheck_newwindow.py`（~35s）/
`python3 scripts/xcheck_calwindow.py`（~60s）。
