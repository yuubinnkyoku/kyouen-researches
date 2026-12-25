# lerch-sign-1315z-20261225

K3261-lerch-sign の検証キット。Lerch 1905 の符号公式 sgn(m_a on Z/N) の自己完結証明の有限アンカー、E_N := {a ∈ U(N) : sgn = +1} の完全決定（K3260 open #2 の解決）、K3260 COR-ALTN の全称化（N 奇 >= 3 で R-軌道数 = 1（非平方）/ 2（平方））、A_N 内 full cycle 群の下界 COR-ALTN-LB、leak 家族への E_N 参照値。

## 構成

- `scripts/lerch_sign_verify.py` — 検証器（stdlib のみ・決定的・約 5.3 秒・8 checks）。
- `outputs/lerch_sign_verify.json` — 機械可読結果。
- `outputs/lerch_sign_verify.log` — 人間可読ログ（末尾行 ALL PASS）。

## 内容

1. three_routes: N = 2..240 全 17,543 単数で直接サイクル分解・場合分け閉形式・CRT 積の 3 ルート一致。
2. quotient_parity: LEM-QP（商パリティ補題）・LEM-PP（sgn = (a/p)^e）を 19 素数・p^e <= 512・2,194 ケース。
3. twopower: LEM-2P（2 冪・511 ケース）。
4. translation_sign: N <= 80 全 (a,b) 3,239 ケース（N 奇で並進は偶）。
5. e_index: N <= 240 で E_N 完全決定（238 ケース）。
6. altn_structure: N = 3,5,7 の A_N 全列挙、N = 9 の軽量ルート（#full = 40320・2 軌道 × 3360・|N_{A_9}(⟨c⟩)| = 54）、奇 N <= 121 の偶アフィン計数。
7. conj_completeness: LEM-AFF の N <= 7 全列挙。
8. k3260_regression: K3260 出版値（E_5/E_7/E_9・A_5/A_7/A_9・trade-off 表・ALTN-LB ratios）との回帰。

## 実行

```bash
python3 scripts/lerch_sign_verify.py
```

stdout が log としてそのまま保存される（elapsed は log から除外済み・別 cwd 再実行で byte-identical）。
